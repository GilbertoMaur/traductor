import json,html,re,hashlib,os,base64
D=json.load(open('data.json'));C=D['cats'];R=D['rows'];e=html.escape
CSS='''
:root{--bg:#f4f5f2;--card:#fff;--ink:#17231f;--mut:#5d6b66;--line:#dfe4e0;--acc:#0b6b58;--accs:#e0efeb;--de:#7a5a00;--at:#b3261e;--ch:#8a1c4a;--en:#1f4fa3}
@media(prefers-color-scheme:dark){:root{--bg:#101614;--card:#1a2320;--ink:#eef3f0;--mut:#9fb0a9;--line:#2c3834;--acc:#6fd0b8;--accs:#1e3a33;--de:#e6bd4a;--at:#ff8f86;--ch:#f39ac0;--en:#93b8ff}}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.4 -apple-system,system-ui,sans-serif;padding:env(safe-area-inset-top) env(safe-area-inset-right) calc(env(safe-area-inset-bottom) + 24px) env(safe-area-inset-left)}
main,header{max-width:640px;margin:0 auto;padding:0 16px}
h1{font-size:26px;margin:18px 0 2px;letter-spacing:-.02em}
.sub{color:var(--mut);margin:0 0 12px;font-size:15px}
.r{position:absolute;opacity:0;pointer-events:none}
.bar{position:sticky;top:0;z-index:5;background:var(--bg);padding:8px 0;max-width:640px;margin:0 auto}
.tabs{display:flex;gap:6px;padding:0 16px}
.tabs label{flex:1 1 auto;text-align:center;padding:11px 4px;border-radius:10px;background:var(--card);border:1px solid var(--line);font-size:14px;font-weight:600}
#q{display:none;width:calc(100% - 32px);margin:0 16px 8px;font:inherit;font-size:18px;padding:13px 14px;border-radius:12px;border:1.5px solid var(--acc);background:var(--card);color:var(--ink);-webkit-appearance:none}
.js #q{display:block}
#t0:checked~.bar label[for=t0],#t1:checked~.bar label[for=t1],#t2:checked~.bar label[for=t2],#t3:checked~.bar label[for=t3],#t4:checked~.bar label[for=t4]{background:var(--acc);color:var(--bg);border-color:var(--acc)}
#t1:checked~main .l:not(.de),#t2:checked~main .l:not(.at),#t3:checked~main .l:not(.ch),#t4:checked~main .l:not(.en){display:none}
details.c{background:var(--card);border:1px solid var(--line);border-radius:14px;margin:10px 0;overflow:hidden}
summary{padding:15px 16px;font-weight:650;font-size:18px;cursor:pointer;list-style:none;display:flex;gap:10px;align-items:center}
summary::-webkit-details-marker{display:none}
summary small{margin-left:auto;color:var(--mut);font-weight:400}
.e{padding:12px 16px;border-top:1px solid var(--line);background:var(--card)}
.js .e{cursor:pointer}
.es{font-weight:650;margin-bottom:4px}
.l{display:flex;gap:10px;margin-top:5px;align-items:baseline}
.l b{flex:0 0 26px;font-size:12px;font-weight:700}
.de b{color:var(--de)}.at b{color:var(--at)}.ch b{color:var(--ch)}.en b{color:var(--en)}
.l i{display:block;font-style:normal;color:var(--mut);font-size:15px}
#res .e:first-child{border-top:0}
#res{background:var(--card);border-radius:14px;overflow:hidden}
.msg{padding:16px;color:var(--mut)}
#big{display:none;position:fixed;inset:0;z-index:20;background:var(--bg);overflow:auto;padding:calc(env(safe-area-inset-top) + 16px) 20px calc(env(safe-area-inset-bottom) + 24px)}
#big.on{display:block}
#big .t{font-size:30px;font-weight:700;line-height:1.2;margin:2px 0}
#big section{border-top:1px solid var(--line);padding:14px 0}
#big p{margin:0;color:var(--mut)}
button{font:inherit;font-weight:600;color:var(--acc);background:var(--accs);border:0;border-radius:10px;padding:11px 16px;margin:8px 8px 0 0;min-height:44px}
.help{color:var(--mut);font-size:15px}.help summary{font-size:16px;color:var(--ink)}.help div{padding:0 16px 14px}
#st{font-size:14px;border-radius:10px;padding:9px 12px;margin:0 0 10px;background:var(--accs);display:none}
[hidden]{display:none!important}
'''
L=[('de','DE','pd'),('at','AT','pa'),('ch','CH','pc'),('en','EN','pe')]
def ent(i,x):
    return f'<div class="e" data-i="{i}"><div class="es">{e(x["es"])}</div>'+''.join(f'<div class="l {k}"><b>{t}</b><span>{e(x[k])}<i>{e(x[p])}</i></span></div>' for k,t,p in L)+'</div>'
def cat(ci):
    n=[(i,x) for i,x in enumerate(R) if x['c']==ci]
    return f'<details class="c"><summary><span>{C[ci][0]}</span>{e(C[ci][1])}<small>{len(n)}</small></summary>'+''.join(ent(i,x) for i,x in n)+'</details>'
HELP='''<details class="c help"><summary><span>ℹ️</span>Cómo leer la pronunciación</summary><div>
<p>La segunda línea está escrita para leerse como en español. Es aproximada.</p>
<p><b>j</b> como en «jamón», <b>sh</b> como en «show», <b>ts</b> como en «pizza», <b>v</b> con los dientes sobre el labio, <b>y</b> como en «ya». <b>ü</b>: di «i» con los labios en «u». <b>ö</b>: di «e» con los labios en «o». En suizo, <b>gúe</b> se lee gu-e.</p>
<p><b>AT</b> es lo que se dice en Austria; si allí se usa lo mismo que en Alemania, verás el mismo texto. <b>CH</b> es suizo alemán de la zona de Zúrich. No tiene ortografía oficial y cambia según el cantón. En Suiza se escribe en alemán estándar y todos lo entienden.</p>
<p>Emergencias: <b>112</b> funciona en los tres países. Ambulancia: 112 en Alemania, 144 en Austria y Suiza. Policía: 110 en Alemania, 133 en Austria, 117 en Suiza.</p></div></details>'''
JS=r'''
(function(){
var R=__DATA__,d=document,$=function(i){return d.getElementById(i)};
d.documentElement.classList.add('js');
function n(s){return s.toLowerCase().replace(/ß/g,'ss').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim()}
var stop={};'el la los las un una unos unas de del al a en y o que es por para me mi se lo su con le te yo favor donde esta hay quiero quisiera necesito tiene puedo como un'.split(' ').forEach(function(w){stop[w]=1});
function stem(w){return w.length>4?w.replace(/(es|s|a|o)$/,''):w}
var X=R.map(function(r){return{e:n(r[0]),k:n(r[9]),a:n([r[1],r[3],r[5],r[7]].join(' '))}});
var DF={};function idf(t){if(DF[t]==null){var c=0;X.forEach(function(x){if((' '+x.e+' '+x.k).indexOf(' '+t)>=0)c++});DF[t]=c?Math.max(1,Math.log(R.length/c)):3}return DF[t]}
function search(q){
 q=n(q);var ws=q.split(' '),use=ws.filter(function(w){return !stop[w]});if(!use.length)use=ws;
 var out=[];
 X.forEach(function(x,i){
  var s=0,hit=0,ew=x.e.split(' '),kw=x.k.split(' '),aw=x.a.split(' ');
  if(x.e===q)s+=100;else if(x.e.indexOf(q)===0)s+=40;else if((' '+x.e).indexOf(' '+q)>=0)s+=25;
  if((' '+x.a+' ').indexOf(' '+q+' ')>=0)s+=12;
  use.forEach(function(w){var t=stem(w),b=0;
   ew.forEach(function(v){if(v===w)b=Math.max(b,10);else if(v.indexOf(t)===0&&(t.length>2||w===t&&use.length===1))b=Math.max(b,7)});
   kw.forEach(function(v){if(v===w)b=Math.max(b,9);else if(v&&t.length>2&&v.indexOf(t)===0)b=Math.max(b,6)});
   aw.forEach(function(v){if(v===w)b=Math.max(b,5);else if(w.length>2&&v.indexOf(w)===0)b=Math.max(b,3)});
   if(b){hit++;s+=b*idf(t)/2}});
  if(hit){s+=hit*15/use.length-ew.length*.3;out.push([i,s,hit])}
 });
 var full=out.filter(function(o){return o[2]===use.length}),u=full.length?full:out;
 u.sort(function(a,b){return b[1]-a[1]});return{list:u.slice(0,40),part:!full.length};
}
var T=[['de','DE',1],['at','AT',3],['ch','CH',5],['en','EN',7]],N=['Alemania','Austria','Suiza','Inglés'];
function el(t,c,s){var x=d.createElement(t);if(c)x.className=c;if(s!=null)x.textContent=s;return x}
function ent(i){var r=R[i],v=el('div','e');v.setAttribute('data-i',i);v.appendChild(el('div','es',r[0]));
 T.forEach(function(t){var l=el('div','l '+t[0]);l.appendChild(el('b','',t[1]));var s=el('span','',r[t[2]]);s.appendChild(el('i','',r[t[2]+1]));l.appendChild(s);v.appendChild(l)});return v}
var q=$('q'),res=$('res'),cats=$('cats');
function run(){var s=q.value.trim();res.textContent='';
 if(!n(s)){res.hidden=true;cats.hidden=false;return}
 res.hidden=false;cats.hidden=true;var o=search(s);
 if(!o.list.length){res.appendChild(el('div','msg','No tengo «'+s+'». Prueba con otra palabra más corta o usa la app Traducir del iPhone con los idiomas descargados.'));return}
 if(o.part)res.appendChild(el('div','msg','No tengo esa frase exacta. Lo más parecido:'));
 o.list.forEach(function(x){res.appendChild(ent(x[0]))})}
q.addEventListener('input',run);
var sy=window.speechSynthesis;
function voice(lang){if(!sy)return null;var v=sy.getVoices().filter(function(v){return v.lang.replace('_','-').toLowerCase().indexOf(lang)===0&&v.localService!==false});return v[0]||null}
if(sy)sy.getVoices();
function say(t,lang){var u=new SpeechSynthesisUtterance(t.replace(/\.\.\./g,' ').replace(/\(.*?\)/g,'')),v=voice(lang);if(v)u.voice=v;u.lang=v?v.lang:(lang==='de'?'de-DE':'en-US');u.rate=.85;sy.cancel();sy.speak(u)}
var big=$('big');
function open(i){var r=R[i];big.textContent='';var c=el('button','','‹ Volver');c.addEventListener('click',close);big.appendChild(c);
 big.appendChild(el('h1','',r[0]));
 T.forEach(function(t,j){var s=el('section',t[0]);s.appendChild(el('b','',N[j]));s.appendChild(el('div','t',r[t[2]]));s.appendChild(el('p','',r[t[2]+1]));
  if(t[0]!=='ch'&&sy){var lang=t[0]==='en'?'en':'de';if(voice(lang)){var b=el('button','','Escuchar');b.addEventListener('click',function(){say(r[t[2]],lang)});s.appendChild(b)}}
  big.appendChild(s)});
 big.classList.add('on');big.scrollTop=0;d.body.style.overflow='hidden'}
function close(){big.classList.remove('on');d.body.style.overflow='';if(sy)sy.cancel()}
d.addEventListener('click',function(ev){var t=ev.target;while(t&&t!==d){if(t.classList&&t.classList.contains('e')){open(+t.getAttribute('data-i'));return}t=t.parentNode}});
if(__PWA__&&'serviceWorker'in navigator&&location.protocol==='https:'||__PWA__&&location.hostname==='localhost'){
 var st=$('st');function show(m){st.style.display='block';st.textContent=m}
 show('Guardando para usar sin internet…');
 navigator.serviceWorker.register('sw.js').then(function(){return navigator.serviceWorker.ready}).then(function(){show('✓ Lista: ya funciona sin internet')}).catch(function(){show('No se pudo guardar. Abre esta página en Safari con internet y recárgala.')});
}
})();
'''
data=json.dumps([[x['es'],x['de'],x['pd'],x['at'],x['pa'],x['ch'],x['pc'],x['en'],x['pe'],x['k']] for x in R],ensure_ascii=False,separators=(',',':'))
def page(pwa):
    head='<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png">' if pwa else ''
    js=JS.replace('__DATA__',data).replace('__PWA__','true' if pwa else 'false')
    return f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Traductor DE · AT · CH</title><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Traductor"><meta name="format-detection" content="telephone=no"><meta name="theme-color" content="#0b6b58">{head}<style>{CSS}</style></head><body>
<header><h1>Traductor</h1><p class="sub">Español a alemán, austriaco, suizo e inglés. {len(R)} frases y palabras.</p><div id="st"></div></header>
'''+''.join(f'<input class="r" type="radio" name="t" id="t{i}"{" checked" if i==0 else ""}>' for i in range(5))+'''
<div class="bar"><input id="q" type="search" placeholder="Busca: baño, cuenta, tren…" aria-label="Buscar" autocomplete="off" autocorrect="off"><div class="tabs"><label for="t0">Todos</label><label for="t1">Alemán</label><label for="t2">Austria</label><label for="t3">Suiza</label><label for="t4">Inglés</label></div></div>
<main><div id="res" hidden></div><div id="cats">'''+''.join(cat(i) for i in range(len(C)))+HELP+f'</div></main><div id="big"></div><script>{js}</script></body></html>'
O='/mnt/project-files/traductor/';os.makedirs(O+'web',exist_ok=True)
open(O+'Traductor.html','w',encoding='utf8').write(page(False))
p=page(True);open(O+'web/index.html','w',encoding='utf8').write(p)
open(O+'web/.nojekyll','w').write('')
json.dump(dict(name='Traductor DE AT CH',short_name='Traductor',lang='es',start_url='./',scope='./',display='standalone',background_color='#f4f5f2',theme_color='#0b6b58',icons=[dict(src=f'icon-{s}.png',sizes=f'{s}x{s}',type='image/png') for s in(192,512)]),open(O+'web/manifest.webmanifest','w'))
v=hashlib.sha1(p.encode()).hexdigest()[:8]
open(O+'web/sw.js','w').write(f'''const C='traductor-{v}',F=['./','index.html','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('traductor-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{{if(e.request.method!=='GET')return;e.respondWith(caches.match(e.request,{{ignoreSearch:true}}).then(r=>r||fetch(e.request).catch(()=>e.request.mode==='navigate'?caches.match('index.html'):Response.error())))}});
''')
# PDF
PC='''@page{size:110mm 200mm;margin:9mm 8mm 11mm}body{font:10.5pt/1.35 "DejaVu Sans",sans-serif;color:#17231f;margin:0}h1{font-size:22pt;margin:0 0 4pt}h2{font-size:15pt;color:#0b6b58;margin:0 0 6pt;break-before:page}p{margin:0 0 6pt}.i a{display:block;padding:5.2pt 0;border-bottom:.5pt solid #ccd;color:#0b6b58;text-decoration:none;font-weight:bold}.e{break-inside:avoid;border-top:.5pt solid #ccd5d0;padding:5pt 0}.es{font-weight:bold}.l{display:flex;gap:6pt;margin-top:2pt}.l b{flex:0 0 18pt;font-size:8pt;padding-top:1.5pt}.l i{font-style:normal;color:#5d6b66;font-size:9pt}.de b{color:#7a5a00}.at b{color:#b3261e}.ch b{color:#8a1c4a}.en b{color:#1f4fa3}.b{font-size:8.5pt}.b a{color:#0b6b58}'''
def pe(x):return f'<div class="e"><div class="es">{e(x["es"])}</div>'+''.join(f'<div class="l {k}"><b>{t}</b><span>{e(x[k])} <i>[{e(x[q])}]</i></span></div>' for k,t,q in L)+'</div>'
hp=re.search('<div>(.*)</div></details>',HELP,re.S)[1]
open('print.html','w').write(f'<!DOCTYPE html><html lang="es"><meta charset="utf-8"><title>Traductor sin internet</title><style>{PC}</style><h1 id="top">Traductor</h1><p>Español a alemán (DE), austriaco (AT), suizo (CH) e inglés (EN). Toca un tema o usa la lupa para buscar.</p><div class="i">'+''.join(f'<a href="#c{i}">{e(c[1])}</a>' for i,c in enumerate(C))+'<a href="#h">Cómo leer la pronunciación</a></div>'+''.join(f'<h2 id="c{i}">{e(c[1])}</h2><p class="b"><a href="#top">Volver al índice</a></p>'+''.join(pe(x) for x in R if x['c']==i) for i,c in enumerate(C))+f'<h2 id="h">Cómo leer la pronunciación</h2>{hp}</html>')
