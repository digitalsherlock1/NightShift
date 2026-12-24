import random
def expand(data):
    extra=[x.split('|') for x in read('extras').splitlines()]
    ui=[x[0] for x in extra]
    data['groups']=[ui[0]]
    trans={**json.loads(read('more.json')),**json.loads(read('sceneText.json'))}
    for k,dd in enumerate(data['dict']):
        dd.update({a:v[k] for a,v in trans.items()})
        dd.update({a[0]:a[1+k] for a in extra})
    rows=read('new').splitlines()
    logs=read('scenes').splitlines()
    for g,url in enumerate(read('urls').splitlines()):
        title,org,news,avoid=rows[g*5][1:].split('|')
        data['groups'].append(title)
        cases=[l.split('|') for l in rows[g*5+1:g*5+5]]
        for j,c in enumerate(cases):
            n=g*4+j
            rand=random.Random(n+991)
            room,*events,end=logs[n].split('|')
            def opts(k):
                return [c[k]]+[a[k] for a in rand.sample([a for a in cases if a!=c],2)]
            level=[0,0,1,2][j]
            time=[rand.randrange(75,930),rand.randrange(100,1010),1420+rand.randrange(8)][level]
            ids=rand.sample(range(1000,10000),3)
            lock=rand.randrange(3)
            cards=[]
            for i,event in enumerate(events):
                ist=(level==1 and i==0) or (level==2 and i==1)
                time+=rand.randrange(2,7) if i!=2 or level!=2 else 23
                t=time+330*ist
                stamp=(f'0{1+t//1440}/03 ' if level==2 else '')+f'{t//60%24:02d}:{t%60:02d} '+('IST' if ist else 'UTC')
                cards.append(f'#{ids[i]} · {stamp} · {event}')
            assert len(cards)==3
            data['stories'].append([[c[0],c[1],news],
                 [room,c[1],ui[3],*opts(2),c[3]],
                 [ui[4],ui[7+level],'Order the events from first to last.',*cards,ui[10]],
                 [ui[5],c[3],'What does the evidence support?',*opts(4),c[4]],
                 [ui[6],c[4],'How would you respond?',*opts(5),end],
                 [c[5],ui[14],avoid]])
            data['locks'].append([ui[11+lock],str(ids[lock]),'02 · #'+str(ids[lock])[:1]+'___'])
            data['sources'].append([org,url])
    assert len(data['stories'])==len(data['sources'])==len(data['locks'])==106
