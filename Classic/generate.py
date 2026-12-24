import json
from pathlib import Path
chapters, cases = [], []
for line in Path("cases.txt").read_text().splitlines():
    fields=line.lstrip('#').split('|')
    if line.startswith('#'):
        assert len(fields)==4
        chapters.append(fields)
    else:
        assert len(fields)==9
        cases.append(fields)
assert len(chapters)==10 and len(cases)==100
assert len({c[0] for c in cases})==100
with open('data.h','w') as f:
    for name,rows in [('chapter',chapters),('cases',cases)]:
        print('static const char* const %s[][%d] = {'%(name,len(rows[0])),file=f)
        for r in rows: print('{'+','.join(map(json.dumps,r))+'},', file=f)
        print('};',file=f)
tips=Path('tips.txt').read_text().splitlines()
assert len(tips)==10
with open('data.h','a') as f:
    print('static const char* const tips[] = {'+','.join(map(json.dumps,tips))+'};',file=f)
