import re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from produkty import KATEGORIE
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(D)
b=open(r'C:/Users/Admin/Downloads/Wylinka/strona/public/znak/badge.html',encoding='utf8').read()
styl=re.findall(r'<style>(.*?)</style>',b,re.S)[1].strip()
link=re.search(r'<a class="wylinka-badge".*?</a>',b,re.S).group(0).replace('przykladowa-firma.pl','testeo.com.pl')
s=open(os.path.join(D,'src.html'),encoding='utf8').read()
skoki=''.join(f'<li><a href="#{k}">{t}</a></li>' for k,t,_,_ in KATEGORIE)
stk=''.join(f'<li><a href="#{k}">{t}</a></li>' for k,t,_,_ in KATEGORIE)
strz='<div class="strzalki"><button data-kier="-1" aria-label="Poprzednie"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M15 5l-7 7 7 7"/></svg></button><button data-kier="1" aria-label="Następne"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M9 5l7 7-7 7"/></svg></button></div>'
kat=''
for k,t,o,prods in KATEGORIE:
    c=''
    for n,nazwa,opis,nowy in prods:
        w,h=Image.open(os.path.join(R,'img',f'p-{n}.webp')).size
        w4,h4=Image.open(os.path.join(R,'img',f'p-{n}-440.webp')).size
        c+=(f'<figure class="prod">{"<span class=nowosc>Nowość</span>" if nowy else ""}<div class="foto"><img src="img/p-{n}-440.webp" srcset="img/p-{n}-440.webp {w4}w, img/p-{n}.webp {w}w" sizes="(max-width:860px) 76vw, 300px" width="{w4}" height="{h4}" loading="lazy" decoding="async" alt="{nazwa} Testeo"></div>'
            f'<figcaption><b>{nazwa}</b><span>{opis}</span></figcaption></figure>')
    kat+=(f'<div class="kat" id="{k}"><div class="kat-tytul"><h3><svg aria-hidden="true"><use href="#krzyz"/></svg>{t}</h3></div><p class="kat-opis">{o}</p>'
          f'<div class="tor-wrap"><div class="tor">{c}</div>{strz}</div></div>')
logo=open(os.path.join(D,'logo_paths.txt')).read()
s=(s.replace('/* BADGESTYLE */',styl).replace('<!--BADGE-->',link).replace('<!--SKOKI-->',skoki)
   .replace('<!--STOPKA-KAT-->',stk).replace('<!--KATEGORIE-->',kat).replace('<!--LOGO-->',logo))
open(os.path.join(R,'index.html'),'w',encoding='utf8',newline='\n').write(s)
print('ok',len(s))
