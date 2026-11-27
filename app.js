// menu mobilne
(function(){
 var b=document.querySelector('.burger'),m=document.getElementById('menu');
 b.addEventListener('click',function(){var o=m.classList.toggle('otwarte');b.setAttribute('aria-expanded',o)});
 m.addEventListener('click',function(e){if(e.target.closest('a')){m.classList.remove('otwarte');b.setAttribute('aria-expanded','false')}});
})();
// tory produktów: przeciąganie myszą i strzałki
document.querySelectorAll('.tor-wrap').forEach(function(w){
 var t=w.querySelector('.tor'),x0,s0,ruch=false,przes=false,st=w.querySelector('.strzalki');
 t.addEventListener('pointerdown',function(e){if(e.pointerType!=='mouse')return;ruch=true;przes=false;x0=e.clientX;s0=t.scrollLeft});
 window.addEventListener('pointermove',function(e){if(!ruch)return;var d=e.clientX-x0;if(Math.abs(d)>4){przes=true;t.classList.add('ciag')}if(przes)t.scrollLeft=s0-d});
 window.addEventListener('pointerup',function(){if(!ruch)return;ruch=false;t.classList.remove('ciag')});
 function spr(){if(st)st.classList.toggle('ukryj',t.scrollWidth<=t.clientWidth+2)}
 spr();window.addEventListener('resize',spr);
 if(st)st.querySelectorAll('button').forEach(function(btn){btn.addEventListener('click',function(){var f=t.querySelector('.prod');t.scrollBy({left:(f.offsetWidth+20)*+btn.dataset.kier,behavior:'smooth'})})});
});
// aktywna pozycja menu
(function(){
 var linki=[].slice.call(document.querySelectorAll('.menu a')),sek=linki.map(function(a){return document.querySelector(a.getAttribute('href'))});
 if(!('IntersectionObserver' in window))return;
 var io=new IntersectionObserver(function(en){en.forEach(function(e){if(e.isIntersecting){var i=sek.indexOf(e.target);linki.forEach(function(a,j){a.classList.toggle('akt',i===j)})}})},{rootMargin:'-45% 0px -50% 0px'});
 sek.forEach(function(s){if(s)io.observe(s)});
})();
// formularz pokazowy
(function(){
 var f=document.getElementById('formularz');if(!f)return;
 f.addEventListener('submit',function(e){e.preventDefault();f.querySelector('.komunikat').style.display='block'});
})();
