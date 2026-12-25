import random,math,sys
from data import T
from extra import E
A4=[];KEY=[]
def shuf(l,s):
    r=random.Random(s); x=l[:]
    while True:
        r.shuffle(x)
        if x!=l or len(l)<2: return x
def mask(w):
    o='';k=0
    for ch in w:
        if ch.isalpha():
            o+= ch if k%2==0 else '_'
            k+=1
        else: o+=ch; k=0 if ch==' ' else k
    return ''.join('<i class=bl></i>' if c=='_' else ('<span class=gap></span>' if c==' ' else c) for c in o)
def clock(h,m):
    a=math.radians(m*6);b=math.radians((h%12)*30+m/2)
    nums=''.join(f'<text x="{40+27*math.sin(math.radians(i*30)):.1f}" y="{43-27*math.cos(math.radians(i*30)):.1f}">{i}</text>' for i in range(1,13))
    return f'<svg class=clock viewBox="0 0 80 80"><circle cx=40 cy=40 r=36 />{nums}<line x1=40 y1=40 x2="{40+20*math.sin(a):.1f}" y2="{40-20*math.cos(a):.1f}" stroke-width=2 /><line x1=40 y1=40 x2="{40+13*math.sin(b):.1f}" y2="{40-13*math.cos(b):.1f}" stroke-width=4 /></svg>'
pg=[1]
def page(body,c="#1f6fb2",foot="",cls=""):
    A4.append(f'<section class="pg {cls}" style="--c:{c}"><div class=in>{body}</div><footer><span>{foot}</span><b>{pg[0]}</b></footer></section>'); pg[0]+=1
def ex(l,t,h=""): return f'<h3><span>{l}</span>{t}</h3>'+(f'<p class=hint>{h}</p>' if h else '')
L="abcdefghij"
def mc(items):
    return '<ol class=mc>'+''.join(f'<li>{q.replace("___","<u class=g></u>")} <em>{" / ".join(o)}</em></li>' for q,o,a in items)+'</ol>'
# ---- cover
page('''<div class=cov><p class=k>5. Sınıf · Türkiye Yüzyılı Maarif Modeli</p><h1>SELİMİNGO</h1><p class=sub>İngilizce destek defteri, ders kitabına paralel</p>
<div class=tl>'''+''.join(f'<div style="--c:{t["c"]}"><b>{t["n"]}</b><span>{t["en"]}<small>{t["tr"]}</small></span><i>kitap s. {t["p"]}</i></div>' for t in T)+'''</div>
<p class=nm>Adım: ____________________________ &nbsp; Sınıfım: ____________</p></div>''',cls="cover")
# ---- how to
days=[("1. gün","Kelimeler","Tabloyu sesli oku. Etkinlik 1 ve 2’yi yap.","s+5"),("2. gün","Kalıplar","Renkli kutuları oku. Etkinlik 3’ü yap.","s+7"),("3. gün","Cümle","Etkinlik 4 ve 5’i yap.","s+7"),("4. gün","Okuma","Metni iki kez oku. Etkinlik 6’yı yap.","s+9"),("5. gün","Yazma ve konuşma","Etkinlik 7, 8 ve 9’u yap.","s+10")]
page('<h2>Bu defter nasıl kullanılır?</h2><p>Her tema 4 sayfa. Günde <b>15-20 dakika</b> yeter. Bir temayı 5 güne böl. Okulda hangi temadaysan oradan çalış.</p><table class=t><tr><th>Gün<th>Konu<th>Ne yapacağım?<th>Kitapta karşılığı</tr>'
+''.join(f'<tr><td>{a}<td><b>{b}</b><td>{c}<td>{d}</tr>' for (a,b,c,_),d in zip(days,["Time to Learn New Words","Time to Keep in Mind","Time to Keep in Mind","Time to Explore","Time to Note Down"]))
+'</table><p>Her etkinlikte ders kitabının sayfa numarası yazıyor. Önce buradakini yap, sonra kitaptaki etkinliği dene. Kitaptaki sana daha kolay gelecek. Temayı bitirince arkadaki <b>ek kelimeler</b> sayfasına geç.</p><h2>Üç altın kural</h2><ol class=big><li><b>Sesli oku.</b> Okunuşlar yaklaşıktır. Doğru sesi ders kitabının ses kaydından (Track) dinle ve tekrar et.</li><li><b>Önce kendin dene,</b> sonra arkadaki cevaplara bak. Yanlışını silme, yanına doğrusunu yaz.</li><li><b>Unutmak normal.</b> Bilemediğin kelimeyi işaretle, ertesi gün yeniden sor.</li></ol>'
+'<h2>İlerleme tablom</h2><p class=hint>Bitirdiğin günü boya. Son sütuna Etkinlik 9’daki puanını yaz.</p><table class="t pr"><tr><th>Tema<th>1. gün<th>2. gün<th>3. gün<th>4. gün<th>5. gün<th>Puanım</tr>'+''.join(f'<tr><td>{t["n"]}. {t["en"]}'+'<td>☐'*5+'<td>&nbsp;&nbsp;&nbsp;/ 6</tr>' for t in T)+'</table>')
# ---- basics
page('<h2>Başlamadan önce: temel taşlar</h2><p>Bu tablo yıl boyunca işine yarayacak. Takıldıkça buraya dön.</p><table class=t><tr><th>Kim?<th>Türkçe<th>-im, -sin…<th>Sahip olmak<th>Kimin?<th>Kimi, kime?</tr>'
+''.join('<tr>'+''.join(f'<td>{x}' for x in r)+'</tr>' for r in [("<b>I</b>","ben","am","have got","my","me"),("<b>you</b>","sen / siz","are","have got","your","you"),("<b>he</b>","o (erkek)","is","has got","his","him"),("<b>she</b>","o (kız)","is","has got","her","her"),("<b>it</b>","o (eşya, hayvan)","is","has got","its","it"),("<b>we</b>","biz","are","have got","our","us"),("<b>they</b>","onlar","are","have got","their","them")])
+'</table><h2>Soru kelimeleri</h2><table class="t q"><tr>'+''.join(f'<td><b>{a}</b><br><i>{b}</i><br>{c}' for a,b,c in [("What?","vat","ne?"),("Who?","huu","kim?"),("Where?","veır","nerede?"),("When?","ven","ne zaman?"),("How many?","hav meni","kaç tane?"),("What time?","vat taym","saat kaç(ta)?")])
+'</tr></table><h2>Sayılar</h2><p class=num>'+' · '.join(f'<b>{a}</b> {b}' for a,b in [(1,"one"),(2,"two"),(3,"three"),(4,"four"),(5,"five"),(6,"six"),(7,"seven"),(8,"eight"),(9,"nine"),(10,"ten"),(11,"eleven"),(12,"twelve"),(20,"twenty"),(30,"thirty"),(40,"forty"),(50,"fifty"),(60,"sixty"),(70,"seventy"),(80,"eighty"),(90,"ninety"),(100,"one hundred")])
+'</p><p>Birleştir: 20 + 5 = twenty-five · 60 + 8 = sixty-eight</p><h2>Günler</h2><p class=num><b>Monday</b> pazartesi · <b>Tuesday</b> salı · <b>Wednesday</b> çarşamba · <b>Thursday</b> perşembe · <b>Friday</b> cuma · <b>Saturday</b> cumartesi · <b>Sunday</b> pazar</p>',foot="Ders kitabı: Revision 1-2, s. 15-26")
q0=[("I ___ eleven years old.",["am","is","are"],"am"),("She ___ my teacher.",["am","is","are"],"is"),("They ___ from Ankara.",["am","is","are"],"are"),("He ___ a blue bag.",["have got","has got"],"has got"),("I ___ two brothers.",["have got","has got"],"have got"),("This is Ayşe. ___ hair is long.",["His","Her"],"Her")]
qw=[("___ is your name?","What"),("___ is your best friend? – Mert.","Who"),("___ is my bag? – On the chair.","Where"),("___ pencils have you got? – Five.","How many")]
nn=[("thirty-four","34"),("fifty-two","52"),("seventy-eight","78"),("ninety-one","91")]
page('<h2>Neredeyim? Kısa ölçme</h2><p>Tabloya bakmadan dene. Not için değil, nereden başlayacağını görmek için.</p>'+ex("A","Doğru olanı boşluğa yaz")+mc(q0)+ex("B","Soru kelimesini yaz","What · Who · Where · How many")+'<ol class=mc>'+''.join(f'<li>{q.replace("___","<u class=g></u>")}</li>' for q,a in qw)+'</ol>'+ex("C","Sayıyı rakamla yaz")+'<ol class="mc two">'+''.join(f'<li>{a} = <u class=g></u></li>' for a,b in nn)+'</ol>'
+'<div class=note><b>Sonucum: ____ / 14</b><br>0-7 doğru: Önce bir önceki sayfayı sesli oku, bu sayfayı iki gün sonra tekrar yap.<br>8-11 doğru: Yanlışlarına bak, 1. temaya geç.<br>12-14 doğru: Harika, doğrudan başla!</div>',foot="Ders kitabı: Revision 1-2, s. 15-26")
KEY.append(("Kısa ölçme","#444",[("A",[a for _,_,a in q0]),("B",[a for _,a in qw]),("C",[b for _,b in nn])]))
prev=None
for t in T:
    n,c,p=t["n"],t["c"],t["p"]; W={w[0]:w for w in t["words"]}
    f=f'Tema {n} · {t["en"]}'
    # p1
    page(f'<div class=th><b>{n}</b><div><h1>{t["en"]}</h1><p>{t["tr"]}</p></div><i>Ders kitabı<br>s. {p}-{p+13}</i></div><div class=goal><b>Bu temanın sonunda</b><ul>'+''.join(f'<li>{g}</li>' for g in t["goal"])+f'</ul></div><h2>Kelimeler <small>kitap s. {p+5} · Track {n}.3</small></h2><p class=hint>Sesli oku. Sonra Türkçe sütununu elinle kapat ve anlamını söyle. Bildiklerini ✓ ile işaretle.</p><table class="t w"><tr><th><th>İngilizce<th>Okunuşu<th>Türkçe<th>✓</tr>'
    +''.join(f'<tr><td class=e>{e}<td><b>{a}</b><td><i>{b}</i><td>{d}<td>☐</tr>' for a,b,d,e in t["words"])+f'</table><div class=note><b>Temanın sözü:</b> {t["soc"][0]} <span>= {t["soc"][1]}</span></div>',c,f)
    # p2
    A=t["A"]; S=shuf(A,n*7)
    k1=[L[S.index(a)] for a in A]
    m='<div class=match><ol>'+''.join(f'<li><b>{a}</b><u class=s></u></li>' for a in A)+'</ol><ul>'+''.join(f'<li><b>{L[i]}</b> {W[a][2]}</li>' for i,a in enumerate(S))+'</ul></div>'
    b='<div class=pics>'+''.join(f'<div><span>{W[x][3]}</span><p>{mask(x)}</p></div>' for x in t["B"])+'</div>'
    bx='<div class=boxes>'+''.join(f'<div><h4>{h}</h4>'+''.join(f'<p>{l}</p>' for l in ls)+f'<small>{tip}</small></div>' for h,ls,tip in t["box"])+'</div>'
    page(ex(1,"Eşleştir: doğru harfi yaz")+m+ex(2,"Resme bak, eksik harfleri tamamla")+b+f'<h2>Kalıplar <small>kitap s. {p+7}</small></h2>'+bx,c,f)
    # p3
    D=t["D"]
    def toks(s): return shuf(s.rstrip('.?').split(),n*31+len(s))
    d='<ol class=ord>'+''.join(f'<li><em>{" – ".join(toks(s))}</em><div class=ln><b>{s[-1]}</b></div></li>' for s in D)+'</ol>'
    e=(f'<p class=wb>{" · ".join(t["Ebox"])}</p>' if t["Ebox"] else '')
    if n==2: e+='<div class=clocks>'+''.join(f'<div>{clock(*h)}<div class=ln></div></div>' for h,_ in t["E"])+'</div>'
    elif t["Ebox"]: e+='<ol class=ord>'+''.join(f'<li><span class=pr>{q}</span><div class=ln></div></li>' for q,_ in t["E"])+'</ol>'
    else: e+='<ol class=mc>'+''.join(f'<li>{q}</li>' for q,_ in t["E"])+'</ol>'
    page(ex(3,"Doğru olanı seç, boşluğa yaz")+mc(t["C"])+ex(4,"Kelimeleri sırala, cümleyi yaz","İpucu: Düz cümle genelde kişiyle başlar. Soruda soru kelimesi ya da yardımcı fiil başa gelir.")+d+ex(5,t["Eh"])+e,c,f+f' · kitap s. {p+7}')
    # p4
    rv=[w for w in (prev or t)["words"]]; r=random.Random(n+100); rv=r.sample(rv,6)
    tf='<table class="t tf"><tr><th><th>T<th>F<th>Yanlışsa doğrusu</tr>'+''.join(f'<tr><td>{i+1}. {q}<td>☐<td>☐<td></tr>' for i,(q,_,_) in enumerate(t["tf"]))+'</table>'
    page(ex(6,f'Oku: {t["rt"]}',f'kitap s. {p+9} · Önce bir kez hızlı oku. İkinci okumada bildiğin kelimelerin altını çiz.')+f'<div class=read>{t["read"]}</div><p class=gl>{t["gl"]}</p>'+'<p class=hint>Doğruysa T, yanlışsa F kutusunu işaretle.</p>'+tf
    +ex(7,f'Kendini yaz',f'kitap s. {p+10} · Boşlukları kendine göre doldur, sonra hepsini deftere yaz.')+'<div class=wr>'+''.join(f'<p>{x}</p>' for x in t["w"])+'</div>'
    +ex(8,"Konuş: bir arkadaşınla ya da ailenle","Soruyu sor, cevabı kendine göre tamamla. Sonra yer değiştirin.")+'<table class="t talk">'+''.join(f'<tr><td>🗨️ {a}<td>💬 {b}</tr>' for a,b in t["s"])+'</table>'
    +ex(9,"Unutma: "+(f'{prev["n"]}. temadan' if prev else "bu temadan")+" 6 kelime","İngilizcesini yaz. Her doğru 1 puan.")+'<ol class="mc three">'+''.join(f'<li>{w[2]}<u class=g></u></li>' for w in rv)+'</ol>',c,f,"dense")
    KEY.append((f'{n}. {t["en"]}',c,[("1",k1),("2",t["B"]),("3",[a for _,_,a in t["C"]]),("4",D),("5",[a for _,a in t["E"]]),("6",[v+(f' ({x})' if x else '') for _,v,x in t["tf"]]),("7 örnek",[t["model"]]),("9",[w[0] for w in rv])]))
    prev=t
    for q,o,a in t["C"]: assert a in o and "___" in q,q
    for a in t["A"]+t["B"]: assert a in W,a
    assert len(W)==16 and len(t["C"])==8
for n,c,en in [(0,'#4a4f57','Temeller')]+[(t['n'],t['c'],t['en']) for t in T]:
    page(f'<h2>Ek kelimeler: {str(n)+". " if n else ""}{en} <small>{sum(len(w) for _,w in E[n])} kelime</small></h2><p class=hint>Önce temel kelimeleri öğren. Sonra her gün bir kutuyu çalış. Aynı kelimeler uygulamada sesli.</p><div class=exw>'+''.join(f'<div><h4>{h}</h4>'+''.join(f'<p><b>{a}</b> <i>{b}</i> {d}</p>' for a,b,d,_ in ws)+'</div>' for h,ws in E[n])+'</div>',c,'Ek kelimeler')
def kb(k):
    h,c,rows=k
    return f'<div class=key style="--c:{c}"><h4>{h}</h4>'+''.join(f'<p><b>{("Etk. " if a[0].isdigit() else "Bölüm ")+a}:</b> '+(' · '.join(f'<i>{i+1}</i> {x}' for i,x in enumerate(v)) if len(v)>1 else v[0])+'</p>' for a,v in rows)+'</div>'
for i,ch in enumerate([KEY[:4],KEY[4:7],KEY[7:]]):
    page(('<h2>Cevap anahtarı</h2><p class=hint>Önce kendin dene, sonra bak. 7. etkinlikte kendi cevabın farklı olabilir; verilen yalnızca bir örnektir. 8. etkinliğin tek bir cevabı yoktur.</p>' if i==0 else '<h2>Cevap anahtarı</h2>')+''.join(kb(k) for k in ch),"#444","Cevap anahtarı")
css=open('s.css',encoding='utf8').read()
open('../cikti/defter.html','w',encoding='utf8').write(f'<!DOCTYPE html><html lang=tr><meta charset=utf-8><title>SELİMİNGO - 5. Sınıf İngilizce</title><style>{css}</style><body>{"".join(A4)}<script>if(location.hash==="#olc")document.title=[...document.querySelectorAll(".pg")].map((p,i)=>{{let d=p.querySelector(".in");return d.scrollHeight>d.clientHeight+1?(i+1)+":+"+(d.scrollHeight-d.clientHeight):""}}).filter(Boolean).join(" ")||"FIT"</script></body></html>')
