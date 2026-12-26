import csv,json,zipfile,pathlib
p=pathlib.Path(__file__).resolve().parent
def read(name):
    with (p/name).open(encoding='utf-8-sig') as f:return list(csv.reader(f))[1:]
with zipfile.ZipFile(p/'board.epro2') as z:
    assert not z.testzip()
    text=z.read(next(k for k in z.namelist() if k.endswith('epru'))).decode()
    assert '"docType":"SCH_PAGE"' in text
    board=text.split('"docType":"PCB"')[1].split('"type":"DOCHEAD"')[0]
    refs={};pads=[]
    for line in board.splitlines():
        if '||{' not in line:continue
        h,d=map(json.loads,line[:-1].split('||',1))
        if h['type']=='ATTR' and d.get('key')=='Designator':refs[d['parentId']]=d['value']
        if h['type']=='PAD_NET':
            _,i,pin,*_=json.loads(h['id'])
            pads.append((i,pin,d['padNet']))
rows=read('nets.csv')
assert sorted(rows)==sorted([refs[i],pin,net] for i,pin,net in pads)
assert sorted(refs.values())==sorted(r[0] for r in read('parts.csv'))
nets={r+'.'+pin:n for r,pin,n in rows}
assert len(refs)==8 and len(nets)==len(rows)==25
groups=['J1.1 C1.1 C2.2 U1.1','J1.2 C1.2 C2.1 U1.3 U1.6 J3.2 VR1.3','J3.1 C3.1','C3.2 VR1.1','VR1.2 U1.2','U1.5 J2.1','U1.8 J2.2']
seen=set()
for group in groups:
    values={nets[k] for k in group.split()}
    assert len(values)==1 and '' not in values and not seen.intersection(values),group
    seen.update(values)
assert {k for k,n in nets.items() if not n}=={'U1.4','U1.7','VR1.4','VR1.5'}
print('PASS: 8 parts, 25 pads, 7 distinct nets. REVIEW: U1.4 volume control, C3 value.')
