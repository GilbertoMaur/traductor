(function(){
var P=__DATA__,B=__BUILD__,V='__VER__',FILES=__FILES__;
var d=document,$=function(i){return d.getElementById(i)},DC='traductor-datos-'+V;
function el(t,c,s){var x=d.createElement(t);if(c)x.className=c;if(s!=null)x.textContent=s;return x}
function n(s){return s.toLowerCase().replace(/ß/g,'ss').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim()}
function ls(k,v){try{if(v===undefined)return JSON.parse(localStorage.getItem(k)||'[]');localStorage.setItem(k,JSON.stringify(v))}catch(e){return[]}}
/* ---- descarga ---- */
var ios=/iPhone|iPad|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1),
 app=navigator.standalone===true||matchMedia('(display-mode: standalone)').matches;
var st=$('st'),bar=$('pb');
function status(m,p){st.hidden=!m;st.firstChild.textContent=m||'';bar.parentNode.hidden=p==null;if(p!=null)bar.style.width=Math.round(p*100)+'%'}
var url=function(f){return new URL(f,location.href).href};
async function has(f){return !!(await (await caches.open(DC)).match(url(f)))}
var got={},tot=FILES.reduce(function(a,f){return a+f[1]},0),ready={};
function prog(){var g=0;for(var k in got)g+=got[k];status('Descargando el traductor: '+Math.round(g/1e6)+' de '+Math.round(tot/1e6)+' MB. No cierres la app.',g/tot)}
async function get(f){
 if(await has(f[0])){got[f[0]]=f[1];prog();return}
 for(var k=0;;k++){try{
  var r=await fetch(url(f[0]),{cache:'no-store'});if(!r.ok)throw Error(r.status);
  var rd=r.body.getReader(),ch=[],c=0;for(;;){var x=await rd.read();if(x.done)break;ch.push(x.value);c+=x.value.length;got[f[0]]=c;prog()}
  if(c!==f[1])throw Error('tamaño');
  await (await caches.open(DC)).put(url(f[0]),new Response(new Blob(ch),{headers:{'content-type':'application/octet-stream'}}));return
 }catch(e){got[f[0]]=0;if(e&&e.name==='QuotaExceededError')throw Error('No hay espacio suficiente en el iPhone.');if(k>=3)throw Error('Se cortó la conexión.');await new Promise(function(s){setTimeout(s,1500*(k+1))})}}
}
async function inOrder(list,m){var i=0;async function w(){while(i<list.length)await get(list[i++])}await Promise.all(Array.from({length:m},w))}
async function setup(){
 try{
  if('serviceWorker'in navigator){await navigator.serviceWorker.register('sw.js');await navigator.serviceWorker.ready}
  if(navigator.storage&&navigator.storage.persist)navigator.storage.persist().catch(function(){});
  var miss=false;for(var f of FILES)if(!await has(f[0]))miss=true;
  if(miss){$('dl').hidden=true;await inOrder(FILES,3)}
  status('Preparando…');await loadDicts();await solo(function(){return engine('es')});
  ready.ok=true;status('✓ Listo: funciona sin internet');setTimeout(function(){status('')},6000);run();
 }catch(e){console.warn(e);status((e.message||'Algo falló')+' Toca «Descargar» para seguir donde se quedó.');$('dl').hidden=false}
}
/* ---- motor ---- */
var W,seq=0,wait={},eng={},uses=0,lock=Promise.resolve();
var PAIRS={es:['es-en','en-de'],de:['de-en','en-es'],en:['en-es']};
function call(name){var a=[].slice.call(arguments,1);return new Promise(function(ok,no){
 var id=++seq,to=setTimeout(function(){delete wait[id];no(Error('El motor no responde.'))},25000);
 wait[id]=[function(v){clearTimeout(to);ok(v)},function(e){clearTimeout(to);no(e)}];W.postMessage({id:id,name:name,args:a})})}
function kill(){if(W)W.terminate();W=null;eng={};uses=0;var w=wait;wait={};for(var k in w)w[k][1](Error('El motor se reinició.'))}
async function start(){if(W)return;var w=W=new Worker('engine/worker.js?v=2');
 w.onmessage=function(m){var x=m.data,p=wait[x.id];delete wait[x.id];if(!p)return;x.error?p[1](Error(x.error.message)):p[0](x.result)};
 w.onerror=function(e){console.warn('worker',e.message);if(W===w)kill()};await call('initialize',{})}
// Al cambiar de idioma se arranca un motor limpio: así no se acumula memoria.
async function engine(src){var need=PAIRS[src];
 if(uses>120||Object.keys(eng).some(function(k){return need.indexOf(k)<0}))kill();
 await start();
 for(var p of need)if(!eng[p]){var b=p.split('-');await call('loadFromCache',DC,{from:b[0],to:b[1]},url('models/'+p));eng[p]=1}}
// Una sola tarea a la vez; si falla o sale vacía, reinicia y reintenta.
function solo(f){var r=lock.then(f,f);lock=r.catch(function(){});return r}
async function mtx(src,p,txt){var a=p.split('-');
 for(var k=0;;k++){try{await engine(src);uses++;
   var o=(await call('translate',{models:[{from:a[0],to:a[1]}],texts:[{text:txt,html:false}]}))[0].target.text;
   if(o.trim()||!/[a-zñáéíóúäöüß0-9]/i.test(txt))return o;throw Error('La traducción salió vacía.')
  }catch(e){console.warn('reintento',e.message);kill();if(k>=2)throw e}}}
var Dd,De;
async function dict(f){var r=await (await caches.open(DC)).match(url(f)),t=await new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).text(),m=new Map();t.split('\n').forEach(function(l){var i=l.indexOf('\t');m.set(l.slice(0,i),l.slice(i+1))});return m}
async function loadDicts(){if(!Dd){Sp.load(await (async function(){var r=await fetch('palabras-es.gz');return new Response(r.body.pipeThrough(new DecompressionStream('gzip')))  .text()})().catch(function(e){console.warn('corrector',e.message);return''}));Dd=await dict('models/pron-de.gz');De=await dict('models/pron-en.gz')}}
/* ---- traducir ---- */
var src='es',book={},revb={};
P.forEach(function(r){var base=n(r[0].replace(/\(.*?\)/g,''));if(!/\.\.\./.test(r[0])&&!book[base])book[base]=r;});
P.forEach(function(r){if(!/\.\.\./.test(r[0]))[1,3,5].forEach(function(j){var k=n(r[j]);if(!revb[k])revb[k]=r[0]})});
function row(k,name,t,p){return{k:k,name:name,t:t,p:p}}
function translate(text,from,live){return solo(function(){return live&&!live()?null:translate1(text,from)})}
async function translate1(text,from){
 var mt=function(p,t){return mtx(from,p,t)};
 text=text.trim();if(!text)return[];
 if(from==='es'){
  Sp.last='';var b=book[n(text)]||book[n(Sp.fix(text))];
  if(b)return[row('de','Alemán',b[1],b[2]),row('at','Austria',b[3],b[4]),row('ch','Suiza',b[5],b[6]),row('en','Inglés',b[7],b[8])];
  var lines=text.split(/\n+/).filter(function(x){return x.trim()}),E=[],D=[];
  var fixed=[];for(var l of lines){var f0=Sp.fix(l);fixed.push(f0);var c=Conv.clean(f0),e=Conv.postEn((await mt('es-en',c)).trim(),c),g=(await mt('en-de',e)).trim();
   if(!/[.?!…]\s*$/.test(l)&&/\.$/.test(g)&&/\.$/.test(c)){g=g.replace(/\.$/,'');e=e.replace(/\.$/,'')}
   E.push(e);D.push(Conv.formal(Conv.post(g,c),f0).replace(/Freut sich, Sie/g,'Freut mich, Sie').replace(/(Anschluss(?:zug)?\b[^.?!,]*) verloren/g,'$1 verpasst'))}
  Sp.last=fixed.join(' ')!==lines.join(' ')?fixed.join('\n'):'';
  var de=D.join('\n'),en=E.join('\n'),at=D.map(Conv.at).join('\n'),ch=D.map(Conv.swiss).join('\n');
  return[row('de','Alemán',de,Conv.pron(de,Dd,Conv.gde)),row('at','Austria',at,Conv.pron(at,Dd,Conv.gde)),row('ch','Suiza (aproximado)',ch,SW.pron(ch)),row('en','Inglés',en,Conv.pron(en,De,function(x){return x}))];
 }
 if(from==='en')return[row('es','Español',(await mt('en-es',text)).trim(),'')];
 var rb=revb[n(text)];if(rb&&text.split(' ').length<4)return[row('es','Español',rb,'')];
 var t=/[.?!…]$/.test(text)||text.split(' ').length<3?text:text+(/^(wo|wann|wie|was|wer|warum|haben|können|möchten|sind|ist|brauchen|wollen|kann|darf)\b/i.test(text)?'?':'.');
 return[row('es','Español',(await mt('en-es',await mt('de-en',t))).trim(),'')];
}
/* ---- voz ---- */
var sy=window.speechSynthesis;
function voice(l){if(!sy)return null;var v=sy.getVoices().filter(function(v){return v.lang.replace('_','-').toLowerCase().indexOf(l)===0});return v.filter(function(x){return x.localService})[0]||v[0]||null}
if(sy){sy.getVoices()}
function say(t,l){var u=new SpeechSynthesisUtterance(t.replace(/\.\.\./g,' ')),v=voice(l);if(v)u.voice=v;u.lang=v?v.lang:{de:'de-DE',en:'en-US',es:'es-MX'}[l];u.rate=.9;sy.cancel();sy.speak(u)}
/* ---- pintar ---- */
function btn(t,f,c){var b=el('button',c||'',t);b.type='button';b.addEventListener('click',function(e){e.stopPropagation();f(b)});return b}
function cards(box,rows){box.textContent='';rows.forEach(function(r){var c=el('section','card '+r.k);c.lang=r.k==='es'?'es':r.k==='en'?'en':'de';c.appendChild(el('b','',r.name));var t=el('div','t',r.t);c.appendChild(t);if(r.p)c.appendChild(el('p','p',r.p));
  var a=el('div','a');if(sy&&r.k!=='ch')a.appendChild(btn('Escuchar',function(){say(r.t,r.k==='en'?'en':r.k==='es'?'es':'de')}));
  a.appendChild(btn('Copiar',function(b){navigator.clipboard.writeText(r.t).then(function(){b.textContent='Copiado';setTimeout(function(){b.textContent='Copiar'},1200)})}));
  a.appendChild(btn('Mostrar',function(){big(r)}));
  if(r.k==='de'&&ready.ok)a.appendChild(btn('Comprobar',async function(b){b.disabled=true;b.textContent='Comprobando…';var m;try{m='En alemán dice: «'+(await translate(r.t,'de'))[0].t+'»'}catch(e){m='No pude comprobarlo.'}b.remove();c.appendChild(el('p','p',m))}));c.appendChild(a);box.appendChild(c)})}
function big(r){var b=$('big');b.textContent='';b.appendChild(btn('‹ Volver',function(){b.classList.remove('on')}));b.appendChild(el('div','h',r.t));if(r.p)b.appendChild(el('p','p',r.p));b.classList.add('on')}
var q=$('q'),out=$('out'),tm,tick=0,last='';
async function run(){
 var t=q.value.trim(),me=++tick;$('x').hidden=!q.value;$('rec').hidden=!!t;
 if(!t){out.textContent='';return}
 if(!ready.ok&&!(src==='es'&&book[n(t)])){out.textContent='';out.appendChild(el('p','msg','El traductor aún no está descargado. Mientras tanto puedes usar la pestaña Frases.'));return}
 out.classList.add('wait');
 try{var r=await translate(t,src,function(){return me===tick});if(me!==tick||!r)return;cards(out,r);if(src==='es'&&Sp.last)out.insertBefore(el('p','msg','Entendí: '+Sp.last),out.firstChild);last=t}
 catch(e){if(me!==tick)return;out.textContent='';out.appendChild(el('p','msg','No pude traducir eso. Cierra la app y vuelve a abrirla. ('+e.message+')'))}
 finally{if(me===tick)out.classList.remove('wait')}
}
function save(){if(!last)return;var h=ls('hist').filter(function(x){return x[0]!==last});h.unshift([last,src]);ls('hist',h.slice(0,40));recents()}
function recents(){var b=$('rec'),h=ls('hist');b.textContent='';if(!h.length)return;b.appendChild(el('h2','','Recientes'));h.forEach(function(x){b.appendChild(btn(x[0],function(){setSrc(x[1]);q.value=x[0];size();run()},'item'))});b.appendChild(btn('Borrar recientes',function(){ls('hist',[]);recents()}))}
function size(){q.style.height='auto';q.style.height=Math.min(q.scrollHeight+2,260)+'px'}
q.addEventListener('input',function(){size();clearTimeout(tm);$('x').hidden=!q.value;tm=setTimeout(run,450)});q.addEventListener('blur',save);
$('x').addEventListener('click',function(){save();q.value='';size();run();q.focus()});
function setSrc(s){src=s;[].forEach.call(d.querySelectorAll('#dir button'),function(b){b.setAttribute('aria-pressed',b.dataset.s===s)});q.lang=s;q.placeholder={es:'Escribe o dicta en español',de:'Escribe o dicta en alemán',en:'Escribe o dicta en inglés'}[s]}
[].forEach.call(d.querySelectorAll('#dir button'),function(b){b.addEventListener('click',function(){save();setSrc(b.dataset.s);run()})});
$('dl').addEventListener('click',setup);
/* ---- pestañas ---- */
[].forEach.call(d.querySelectorAll('nav button'),function(b){b.addEventListener('click',function(){[].forEach.call(d.querySelectorAll('nav button'),function(c){c.setAttribute('aria-pressed',c===b);$(c.dataset.v).hidden=c!==b});scrollTo(0,0)})});
/* ---- armar ---- */
var bs=null,parts=[],btm;
function text(){if(!bs)return'';var s=bs.t+(parts.length?' '+parts.join(' '):'');s=s.replace(/ a el /g,' al ').replace(/ de el /g,' del ').replace(/ ,/g,',');return bs.q?'¿'+s+'?':s+'.'}
function chips(box,list,f,on){list.forEach(function(x){var b=btn(x,function(){f(x)},'chip');if(on&&on(x))b.setAttribute('aria-pressed','true');box.appendChild(b)})}
function build(){
 var s1=$('b1'),s2=$('b2');s1.textContent='';s2.textContent='';
 B.start.forEach(function(s){var lab=(s.q?'¿':'')+s.t+(s.q?' …?':' …'),b=btn(lab,function(){bs=bs===s?null:s;parts=[];build();if(bs)$('bt').scrollIntoView({block:'start'})},'chip');b.setAttribute('aria-pressed',String(bs===s));if(!bs||bs===s)s1.appendChild(b)});
 $('bt').textContent=bs?text():'Elige cómo empieza tu frase';$('bu').hidden=!bs;
 if(bs){bs.g.concat(['Detalles']).forEach(function(g){s2.appendChild(el('h2','',g));var c=el('div','chips');chips(c,B.groups[g],function(x){var i=parts.indexOf(x);if(i>=0)parts.splice(i,1);else{if(g!=='Detalles'){parts=parts.filter(function(y){return B.groups.Detalles.indexOf(y)>=0});parts.unshift(x)}else parts.push(x)}build()},function(x){return parts.indexOf(x)>=0});s2.appendChild(c)})}
 clearTimeout(btm);btm=setTimeout(async function(){var o=$('bo');if(!bs||!parts.length&&!bs.solo){o.textContent='';return}if(!ready.ok){o.textContent='El traductor aún no está descargado.';return}var t=text();try{var r=await translate(t,'es');if(t===text())cards(o,r)}catch(e){o.textContent='No pude traducir eso.'}},250);
}
$('bu').addEventListener('click',function(){if(parts.length)parts=[];else bs=null;build()});build();
/* ---- frases ---- */
__SEARCH__
var fq=$('fq'),fr=$('fr'),cats=$('cats');
function fent(i){var r=P[i],v=el('div','e');v.dataset.i=i;v.appendChild(el('div','es',r[0]));[['de','DE',1],['at','AT',3],['ch','CH',5],['en','EN',7]].forEach(function(t){var l=el('div','l '+t[0]);l.appendChild(el('b','',t[1]));var s=el('span','',r[t[2]]);s.appendChild(el('i','',r[t[2]+1]));l.appendChild(s);v.appendChild(l)});return v}
fq.addEventListener('input',function(){fr.textContent='';var s=fq.value.trim();cats.hidden=!!n(s);if(!n(s))return;var o=search(s);if(!o.list.length)fr.appendChild(el('p','msg','No está en la lista. Escríbelo en Traducir.'));o.list.forEach(function(x){fr.appendChild(fent(x[0]))})});
[].forEach.call(d.querySelectorAll('details.c[data-c]'),function(t){t.addEventListener('toggle',function(){if(t.open&&!t.dataset.f){t.dataset.f=1;P.forEach(function(r,i){if(r[10]===+t.dataset.c)t.appendChild(fent(i))})}})});
d.addEventListener('click',function(ev){var t=ev.target.closest&&ev.target.closest('.e');if(!t)return;var r=P[+t.dataset.i],b=$('big');b.textContent='';b.appendChild(btn('‹ Volver',function(){b.classList.remove('on')}));b.appendChild(el('h1','',r[0]));var o=el('div');b.appendChild(o);cards(o,[row('de','Alemán',r[1],r[2]),row('at','Austria',r[3],r[4]),row('ch','Suiza',r[5],r[6]),row('en','Inglés',r[7],r[8])]);b.classList.add('on')});
setSrc('es');recents();
window.__t={Sp:Sp,stop:kill,translate:translate,ready:ready,setup:setup};
(async function(){
 if(typeof DecompressionStream==='undefined'||typeof WebAssembly==='undefined'){status('Tu iPhone necesita iOS 16.4 o posterior para el traductor. Las frases guardadas sí funcionan.');return}
 var all=true;for(var f of FILES)if(!await has(f[0])){all=false;break}
 if(all||app||!ios)return setup();
 $('inst').hidden=false;$('dl').hidden=false;$('dl').textContent='Usarlo aquí en Safari';
 if('serviceWorker'in navigator)navigator.serviceWorker.register('sw.js');
})().catch(function(e){status('No se pudo iniciar: '+e.message);$('dl').hidden=false});
})();
