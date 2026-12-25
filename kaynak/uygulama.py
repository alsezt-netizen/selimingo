import sys,re,json
from data import T
from tr import X,B
from extra import E
out=[]
def sents(t):
    if t["n"]==6: return [re.sub(r'<.*?>','',x).strip() for x in t["read"].split('<br>')]
    return re.split(r'(?<=[.!?]) (?=[A-Z])',t["read"].replace('P.E. at','P.E.§at')) 
for t in [B]+T:
    n=t["n"];x=X[n];z=lambda a,k:(lambda b:[*zip(a,b)] if len(a)==len(b) else sys.exit(f'{n} {k}: {len(a)} {len(b)}\n{a}\n{b}'))(x[k].split('|'))
    o=dict(n=n,en=t["en"],tr=t["tr"],c=t["c"],p=t["p"],goal=t["goal"],words=t["words"],
     box=[dict(t=b[0],tip=re.sub(r'<.*?>','',b[2]),k=[q.split('|') for q in k.split(';')]) for b,k in zip(t["box"],x["k"])],
     C=[[q,op,a,tr] for (q,op,a),tr in z(t["C"],"C")],D=z(t["D"],"D"))
    assert len(t["box"])==len(x["k"])
    if n:
        o["rt"]=t["rt"];o["read"]=[[a.replace('§',' '),b] for a,b in z(sents(t),"read")]
        o["tf"]=[[q,v=='T',c,tr] for (q,v,c),tr in z(t["tf"],"tf")]
        qa=[y for s in t["s"] for y in s];o["s"]=z(qa,"s")
        o["w"]=[re.sub(r'_+','____',re.sub(r' {2,}',' ',w)).replace(' .','.').replace(' ,',',') for w in t["w"]];o["model"]=[t["model"],x["model"]];o["soc"]=t["soc"];o["gl"]=[g.split(' = ') for g in t["gl"].split(' · ')]
    o['ex']=E[n]
    out.append(o)
seen={}
for o in out:
    for w in o['words']: seen[w[0].lower()]=('temel',o['n'])
dup=[]
for o in out:
    for h,ws in o['ex']:
        for w in ws:
            k=w[0].lower()
            if k in seen: dup.append((w[0],o['n'],h,seen[k]))
            seen[k]=(h,o['n'])
if dup: sys.exit('TEKRAR: '+str(dup))
print('ek',sum(len(ws) for o in out for h,ws in o['ex']),'paket',sum(len(o['ex']) for o in out),'toplam',len(seen))
h=open('app.html',encoding='utf8').read().replace('/*DATA*/',json.dumps(out,ensure_ascii=False,separators=(',',':')).replace('</','<\\/').replace('],["','],\n["'))
sade=h.replace('<!--HEAD-->','').replace('<!--WEB-->','')
D="https://github.com/alsezt-netizen/selimingo/releases/latest/download/"
web=h.replace('<!--HEAD-->','<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-192.png"><meta name="theme-color" content="#1f6fb2">').replace('<!--WEB-->',f'<p><a href="{D}Selimingo.apk" style="color:var(--t)">Android uygulamasını indir</a> · <a href="{D}Selimingo.exe" style="color:var(--t)">Windows programını indir</a></p>').replace('</body>',"<script>if('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register('sw.js')</script></body>")
import os
os.makedirs('../cikti',exist_ok=True)
open('../cikti/Selimingo.html','w',encoding='utf8',newline='\n').write(sade)
open('../docs/index.html','w',encoding='utf8',newline='\n').write(web)
print(len(sade),'karakter')
