"""Small-batch local figure comparison. JSON leads require inspection of the original labels."""

import argparse
import itertools
import json
from pathlib import Path
import cv2 as cv
import numpy as np

cv.setNumThreads(1)
cv.setRNGSeed(1871)
SIFT = cv.SIFT_create(nfeatures=1300, contrastThreshold=0.025)


def features(im):
    keys, desc = SIFT.detectAndCompute(im, None)
    if not keys:
        return None
    return np.float32([k.pt for k in keys]), desc


def variant(im, mirror, negative):
    a = cv.flip(im, 1) if mirror else im
    return 255 - a if negative else a


def prepare(raw):
    factor = min(1.0, 1400 / max(raw.shape))
    im = cv.resize(raw, None, fx=factor, fy=factor, interpolation=cv.INTER_AREA)
    return (
        im,
        factor,
        {
            (m, n): features(variant(im, m, n))
            for m, n in itertools.product([False, True], repeat=2)
        },
    )


def check(source, target, same=False):
    """Align A to B after reflecting/inverting A. Coordinates refer to scaled images."""
    a, _, candidates = source
    b, _, original = target
    ref = original[False, False]
    if ref is None or len(ref[0]) < 8:
        return []
    matcher = cv.FlannBasedMatcher(dict(algorithm=1, trees=4), dict(checks=48))
    matcher.add([ref[1]])
    matcher.train()
    leads = []
    for (mirror, neg), feat in candidates.items():
        if feat is None:
            continue
        coords, desc = feat
        pairs = []
        used = set()
        for row in matcher.knnMatch(desc, k=6 if same else 2):
            if same:
                row = [
                    m
                    for m in row
                    if np.linalg.norm(
                        ref[0][m.trainIdx]
                        - (
                            np.array(
                                [
                                    a.shape[1] - 1 - coords[m.queryIdx, 0],
                                    coords[m.queryIdx, 1],
                                ]
                            )
                            if mirror
                            else coords[m.queryIdx]
                        )
                    )
                    > 32
                ]
            if len(row) < 2 or row[0].distance >= 0.72 * row[1].distance:
                continue
            match = row[0]
            if match.trainIdx not in used:
                pairs.append((match.queryIdx, match.trainIdx))
                used.add(match.trainIdx)
        if len(pairs) < 8:
            continue
        i, j = np.array(pairs).T
        x, y = coords[i], ref[0][j]
        transform, keep = cv.estimateAffinePartial2D(
            x, y, method=cv.RANSAC, ransacReprojThreshold=3.0
        )
        if transform is None or keep.sum() < 8:
            continue
        good = keep.ravel().astype(bool)
        hull = cv.convexHull(y[good])
        if cv.contourArea(hull) < 1200 or cv.contourArea(cv.convexHull(x[good])) < 1200:
            continue
        bx, by, w, h = cv.boundingRect(hull)
        offset = transform.copy()
        offset[:, 2] -= (bx, by)
        patch = cv.warpAffine(variant(a, mirror, neg), offset, (w, h))
        mask = cv.fillConvexPoly(
            np.zeros((h, w), np.uint8), np.int32(hull - [bx, by]), 1
        ).astype(bool)
        u, v = patch[mask], b[by : by + h, bx : bx + w][mask]
        if min(np.std(u), np.std(v)) < 7:
            continue
        rho = float(np.corrcoef(u, v)[0, 1])
        if rho < 0.64:
            continue
        ax = x[good].copy()
        if mirror:
            ax[:, 0] = a.shape[1] - 1 - ax[:, 0]
        leads.append(
            dict(
                mirror=mirror,
                invert=neg,
                inliers=int(keep.sum()),
                correlation=round(rho, 4),
                box_a=cv.boundingRect(ax),
                box_b=(bx, by, w, h),
                transform=transform.tolist(),
            )
        )
    return leads


def calibrate():
    rng = np.random.default_rng(42)

    def field():
        a = rng.integers(0, 256, (380, 420), dtype=np.uint8)
        return cv.GaussianBlur(a, (5, 5), 1)

    a = field()
    b = cv.resize(
        cv.rotate(a[30:270, 50:320], cv.ROTATE_90_CLOCKWISE), None, fx=0.8, fy=0.8
    )
    base = prepare(a)
    for m, n in itertools.product([False, True], repeat=2):
        hits = check(prepare(variant(b, m, n)), base)
        if not any(h["mirror"] == m and h["invert"] == n for h in hits):
            raise RuntimeError("Missed synthetic copy")
    if check(prepare(field()), base):
        raise RuntimeError("Flagged independent synthetic field")
    sheet = np.hstack((a, a))
    panel = prepare(sheet)
    if not check(panel, panel, True):
        raise RuntimeError("Missed side-by-side synthetic copy")
    print(
        "Synthetic checks passed: four crops, one internal copy, one unrelated pair.",
        flush=True,
    )


def screen(folders):
    data = {}
    for folder in folders:
        for record in map(
            json.loads, (folder / "manifest.jsonl").read_text().splitlines()
        ):
            if record["status"] != "downloaded":
                continue
            path = folder / record["file"]
            if path.parent != folder or path.name in data:
                raise ValueError("Invalid or repeated filename")
            raw = cv.imread(str(path), cv.IMREAD_GRAYSCALE)
            if raw is None:
                print("Unreadable", path)
                continue
            data[path.name] = prepare(raw)
    if not data:
        raise ValueError("No readable figures")
    counts = dict(images=len(data), self_checks=0, within=0, between=0, leads=0)
    for a, b in itertools.combinations_with_replacement(sorted(data), 2):
        scope = (
            "self_checks"
            if a == b
            else ("within" if a.split("_")[0] == b.split("_")[0] else "between")
        )
        counts[scope] += 1
        status = "screened"
        if any(
            data[key][2][False, False] is None or len(data[key][2][False, False][0]) < 8
            for key in (a, b)
        ):
            status = "insufficient features"
        hits = check(data[a], data[b], a == b) if status == "screened" else []
        counts["leads"] += len(hits)
        yield dict(
            a=a,
            b=b,
            scope=scope,
            status=status,
            scale_a=data[a][1],
            scale_b=data[b][1],
            leads=hits,
        )
    print(json.dumps(counts), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folders", nargs="*", type=Path)
    parser.add_argument("--out", type=Path, default=Path("pairs.jsonl"))
    args = parser.parse_args()
    calibrate()
    if args.folders:
        with args.out.open("x") as log:
            for pair in screen(args.folders):
                print(json.dumps(pair), file=log, flush=True)
