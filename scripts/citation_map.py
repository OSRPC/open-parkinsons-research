"""Find stable identifiers and where they occur in OSRPC research sources."""
from pathlib import Path
from collections import defaultdict
import csv, json, re
from urllib.parse import unquote
from itertools import chain

def identifiers(text):
    text = unquote(text)
    for doi in re.findall(r'(?i)\b10\.\d{4,9}/[-._;()/:a-z0-9+]+',text):
        doi = doi.rstrip('.,;:')
        while doi.count(')') > doi.count('(') and doi.endswith(')'):
            doi = doi[:-1].rstrip('.,;:')
        doi = re.sub(r'/(full|abstract|pdf|epdf|fulltext|html|suppl|mediaobjects|figures)(/.*)?$', '',doi,flags=re.I)
        doi = re.sub(r'(?:\.full)?\.pdf$', '',doi,flags=re.I)
        if doi.startswith(('10.1101/', '10.64898/')):
            doi = re.sub(r'v[0-9]+$', '', doi)
        yield 'DOI:'+doi.rstrip('/').lower()
    for pmid in re.findall(r'(?i)(?:pubmed\.ncbi\.nlm\.nih\.gov/|/pubmed/|/article/med/|\bPMID[s]?[: #]*)([1-9]\d{3,8})\b',text):
        yield 'PMID:'+pmid
    for other in re.findall(r'(?i)\b(?:PMC\d{5,9}|NCT\d{8}|ISRCTN\d{8}|DRKS\d{8}|ACTRN\d{14}|ChiCTR\d{10}|UMIN\d{9}|\d{4}-\d{6}-\d{2})\b',text):
        yield other.upper().replace('CHICTR','ChiCTR')

def scan():
    refs=defaultdict(set)
    for p in chain(*(Path(folder).rglob('*') for folder in
                     ['research','evidence','wiki','highlights','updates','trials']),[Path('trials.csv')]):
        if p.suffix not in {'.csv','.json','.md'} or 'living' in p.parts or p.name.endswith('.schema.json'):
            continue
        def add(text, anchor=''):
            for key in identifiers(text):
                refs[key].add(str(p)+anchor)
        text=p.read_text(encoding='utf-8')
        if p.suffix=='.json' and p.parent.name=='therapy-debate':
            for msg in json.loads(text)['messages']:
                add(json.dumps(msg), '#'+msg['hypothesis']+'/'+msg['id'])
        elif p.name=='tasks.json':
            for task in json.loads(text)['tasks']:
                add(json.dumps(task), '#'+task['id'])
        else:
            add(text)
            if p.suffix=='.csv':
                for row in csv.DictReader(text.splitlines()):
                    for key in ['pmid','primary_paper_pmid','notice_pmids']:
                        for v in re.findall(r'\b[1-9]\d{3,8}\b',row.get(key) or ''):
                            refs['PMID:'+v].add(str(p))
    return refs

if __name__=='__main__':
    import sys
    writer=csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow(['identifier','repository_path','context'])
    for key,paths in sorted(scan().items()):
        for path in sorted(paths):
            name,_,context=path.partition('#')
            writer.writerow([key,name,context])
