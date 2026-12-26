/* services and journal pages: night mode, phone menu, clock */
(()=>{const $=s=>document.querySelector(s),r=document.documentElement,t=$('.tgl'),m=$('.tgl-m'),b=$('#menuBtn'),n=$('#menu');
const sync=()=>{const k=r.dataset.theme==='night';[t,m].forEach(e=>e&&e.setAttribute('aria-pressed',String(k)));t.setAttribute('aria-label',k?'Day mode':'Night mode');m.lastElementChild.textContent=k?'Day mode':'Night mode'};
const flip=()=>{if(r.dataset.theme==='night')delete r.dataset.theme;else r.dataset.theme='night';try{localStorage.setItem('sk-theme',r.dataset.theme==='night'?'night':'day')}catch(e){}sync()};
t.addEventListener('click',flip);m.addEventListener('click',flip);sync();
const open=o=>{n.hidden=!o;b.setAttribute('aria-expanded',String(o));b.textContent=o?'CLOSE':'MENU';document.body.style.overflow=o?'hidden':''};
b.addEventListener('click',()=>open(n.hidden));document.addEventListener('keydown',e=>{if(e.key==='Escape')open(false)});
const tick=()=>{const d=new Date(Date.now()+(new Date().getTimezoneOffset()+330)*6e4),s=String(d.getHours()).padStart(2,'0')+':'+String(d.getMinutes()).padStart(2,'0');$('#clock').textContent=s;$('#navClock').textContent=s};tick();setInterval(tick,15000);
$('#toTop').addEventListener('click',()=>scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'}))})();
