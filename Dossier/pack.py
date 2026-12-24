import json,base64
from pathlib import Path as P
read=lambda f:P(f).read_text(encoding='utf-8')
data={'sources':[s.split('|') for s in read('sources').splitlines()],'stories':[],'dict':[],'wasm':base64.b64encode(P('story.wasm').read_bytes()).decode(),'bridges':read('bridge').splitlines()}
for l in read('story').splitlines():
 if l.startswith('#'):data['stories'].append([])
 data['stories'][-1].append(l.lstrip('#').split('|'))
assert all([len(s) for s in a]==[3,7,7,7,7,3] for a in data['stories'])
ph=[l.split('|') for l in read('phrases').splitlines()]
assert all(len(r)==5 for r in ph)
data['locks']=list(zip([row[0] for row in ph[-6:]],['M7','PC07','T9','D209','2224','F6'],['03 · SESSION = 0','01 · PC__','01 · 42 MB','03 · R8 / voice.dll','02 · 16:54 + 05:30','02 · Q2 → __']))
for i,c in enumerate(('bn','hi','es','fr')):
 d=json.loads(read(c+'.json'))
 for k,v in json.loads(read('locales/'+c+'.json')).items(): d.setdefault(k,v)
 d.update({r[0]:r[i+1] for r in ph})
 data['dict'].append(d)
exec(read('expand.py'))
expand(data)
data['fragments']=sorted([i for i in data['dict'][0] if i in read('../Classic/cases.txt') and len(i)>5]+['✓ Lead pinned','Room','Case closed','Daily shift','Record','Trainee','Return to investigation','Inspect record →','Next case →','Open lead','Expert','Analyst','Rookie'],key=len,reverse=True)
s=read(next(P('../upload').glob('*html')))
s=s.replace('</style>',read('style')+'</style>').replace('<div class=row><small id=total>', '<div id=snav></div></header><div class=row id=tools><small id=total>').replace('</button></div></header>','</button></div>').replace('OFFLINE SIMULATION &nbsp; / &nbsp; FICTIONAL EVIDENCE &nbsp; / &nbsp; C++ ENGINE','<span id=info></span>')
s=s.replace('app.innerHTML=html;stats();','app.innerHTML=html;stats();local(app);').replace('const roomHead=`','const roomHead=`<div class=notice>${libText.bridges[Math.floor(n/10)*3+r]}</div>')
s=s.replace('stats();begin(Math.max(0,best.findIndex(v=>!v)));','').replace('</script>',read('art')+read('play').replace('DATASET',json.dumps(data,ensure_ascii=False).replace('<','\\u003c'))+'</script>')
s=s.replace("view='classic';nav();resume();","view='classic';nav();if(!C)begin(Math.max(0,best.findIndex(v=>!v)));else resume();")
s=s.replace("function stats(){","function stats(){")
s=s.replace('if(st.r<4&&!st.won){st.hints','if(st.r<4&&!st.won){if(st.r!==1)st.pick=[];st.hints')
P('../NightShift_Stories.html').write_text(s,encoding='utf-8')
