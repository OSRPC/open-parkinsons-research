"""Read the OSRPC bibliography locally. No network, publication or review decisions."""
from pathlib import Path
import argparse, csv, gzip, hashlib, json, re
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'evidence/living'

def records(path):
    if path.name.endswith('.json.gz'):
        with gzip.open(path, 'rt', encoding='utf-8') as stream:
            yield from json.load(stream)
        return
    with path.open(encoding='utf-8', newline='') as stream:
        yield from csv.DictReader(stream)

def member_ids():
    for part in sorted((DATA/'pubmed').glob('pmids-*.txt')):
        yield from part.read_text().splitlines()

def validate():
    ids = list(member_ids())
    report = json.loads((DATA/'pubmed/search.json').read_text())
    assert len(set(ids)) == len(ids) == report['reported'] == report['unique']
    assert all(x.isdigit() for x in ids)
    assert list(map(int,ids)) == sorted(map(int,ids))
    assert sum(p['total'] for p in report['partitions']) == len(ids)
    sets = json.loads((DATA/'topics/searches.json').read_text())
    unique = set()
    for name, run in sets.items():
        rows = list(records(DATA/'topics'/(name+'.csv')))
        keys = {(r['record_source'],r['record_id']) for r in rows}
        assert len(keys) == len(rows) == run['provider_reported_total'] == run['distinct_source_records'], name
        assert run['termination'] == 'pagination_exhausted' and run['count_matches_reported_total']
        unique.update(keys)
    trials = [r['nct_id'] for p in (DATA/'trials').glob('*.csv') for r in records(p)]
    trial_run = json.loads((DATA/'trials/search.json').read_text())
    assert len(set(trials)) == len(trials) == trial_run['provider_reported_total']
    assert trial_run['termination'] == 'pagination_exhausted'
    assert all(re.fullmatch('NCT[0-9]{8}',x) for x in trials)
    cited = list(records(DATA/'cited.csv'))
    aliases = {prefix+r[col].lower() for r in cited for prefix,col in
               [('doi:','doi'),('pmid:','pmid'),('','pmc')] if r[col]}
    for r in records(DATA/'mentions.csv'):
        if r['identifier'].startswith(('PMID:','DOI:','PMC')):
            assert r['identifier'].lower() in aliases, r
    flags = {r['pmid']:r['action'] for r in records(DATA/'notices.csv')}
    assert flags['40559207'].startswith('RETRACTED')
    assert flags['39919773'].startswith('concern')
    assert flags['42208564']=='check correction'
    extra = [r['pmid'] for p in (DATA/'additional').glob('*.csv') for r in records(p)]
    assert len(extra) == len(set(extra))
    assert all(('MED',i) not in unique for i in extra)
    expanded = DATA/'expanded/manifest.json'
    if expanded.exists():
        expansion=json.loads(expanded.read_text())
        keys=set()
        for part in expansion['parts']:
            path=expanded.parent/part['file']
            assert hashlib.sha256(path.read_bytes()).hexdigest()==part['sha256']
            rows=list(records(path))
            assert len(rows)==part['count']
            for r in rows:
                key=(r['record_source'],r['record_id'])
                assert key not in keys,key
                keys.add(key)
        assert len(keys)==expansion['source_record_count']
        print(json.dumps(dict(expanded_source_records=len(keys), complete_snapshot=expansion['complete_snapshot'], count_mismatches=expansion['count_mismatches'])))
    print(json.dumps(dict(pubmed_ids=len(ids), topics=len(sets), distinct_topic_records=len(unique),
                          registry_records=len(trials), cited=len(cited), additional=len(extra))))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    parser.add_argument('--topic',help='Use a single topic name such as katp')
    parser.add_argument('--find',default='',help='Case-insensitive text, identifier or author')
    parser.add_argument('--uncited',action='store_true',help='Skip rows with mapped repository mentions')
    parser.add_argument('--limit',type=int,default=10)
    parser.add_argument('--offset',type=int,default=0)
    args=parser.parse_args()
    if args.check:
        validate()
        return
    if args.limit<1 or args.offset<0:
        parser.error('Use a positive limit and a non-negative offset')
    topics = sorted((DATA/'topics').glob('*.csv'))
    paths = [DATA/'cited.csv',DATA/'notices.csv'] + topics + sorted((DATA/'additional').glob('*.csv')) + sorted((DATA/'trials').glob('*.csv')) + sorted((DATA/'expanded').glob('part-*.json.gz'))
    if args.topic:
        paths = [p for p in topics if p.stem==args.topic]
        if not paths:
            parser.error('Choose one of '+', '.join(p.stem for p in topics))
    term = args.find.casefold()
    seen = set()
    locations = defaultdict(list)
    for r in records(DATA/'mentions.csv'):
        locations[r['identifier'].lower()].append(r['repository_path']+('#'+r['context'] if r['context'] else ''))
    for p in paths:
        for r in records(p):
            aliases=['pmid:'+r.get('pmid',''),'doi:'+r.get('doi','').lower(),r.get('pmc','').lower(),r.get('nct_id','').lower()]
            if args.uncited and (r.get('context') or any(locations.get(k) for k in aliases)):
                continue
            if term.isdigit() and term != r.get('pmid'):
                continue
            if term not in ' '.join(r.values()).casefold():
                continue
            key = r.get('pmid') or r['url']
            if key in seen:
                continue
            seen.add(key)
            if len(seen)<=args.offset:
                continue
            aliases=['pmid:'+r.get('pmid',''),'doi:'+r.get('doi','').lower(),r.get('pmc','').lower(),r.get('nct_id','').lower()]
            r['paths']=sorted({s for k in aliases for s in locations.get(k,[])})
            r['file']=str(p.relative_to(DATA))
            print(json.dumps(r,ensure_ascii=False))
            if len(seen)>=args.offset+args.limit:
                return
    if not args.topic and not args.uncited and not args.offset and not seen and term.isdigit() and term in member_ids():
        print(json.dumps(dict(pmid=term,action='ID only - retrieve and screen',url=f'https://pubmed.ncbi.nlm.nih.gov/{term}/')))

if __name__=='__main__':
    main()
