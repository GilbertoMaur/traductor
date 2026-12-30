import json,re,os,html,hashlib,shutil,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from builder import G,S
import builder
D=json.load(open('data.json'));C=D['cats'];R=D['rows'];e=html.escape
src=open('page.py',encoding='utf8').read()
O='/mnt/project-files/traductor/web/' if len(sys.argv)<2 else sys.argv[1]
os.makedirs(O+'models',exist_ok=True);os.makedirs(O+'engine',exist_ok=True)
MT=os.path.expanduser('~/mt/')
F=[]
def put(a,b):
    if not os.path.exists(O+b) or os.path.getsize(O+b)!=os.path.getsize(a):shutil.copyfile(a,O+b)
    F.append([b,os.path.getsize(a)])
for p in('es-en','en-de','de-en','en-es'):
    for k in('model','lexicalShortlist','vocab'):put(f'{MT}m/{p}.{k}.gz',f'models/{p}.{k}.gz')
put('pd.txt.gz','models/pron-de.gz');put('pe.txt.gz','models/pron-en.gz');shutil.copyfile('es.txt.gz',O+'palabras-es.gz')
F.sort(key=lambda x:-x[1])
w=open(MT+'w/translator-worker.js',encoding='utf8').read()
a='WebAssembly.instantiateStreaming(response, {';assert a in w
w=w.replace(a,'WebAssembly.instantiate(bytes, {').replace("const response = await self.fetch(new URL('./bergamot-translator-worker.wasm', self.location));","const bytes = await (await self.fetch(new URL('./bergamot-translator-worker.wasm', self.location))).arrayBuffer();")
w=w.replace('workspace: 128','workspace: 64').replace('beam-size: 1','beam-size: 5').replace('skip-cost: true','skip-cost: false')
w=w.replace("    /**\n     * Frees up memory used by old translation model.",'''    async loadFromCache(cache, pair, base) {
        const c = await caches.open(cache);
        const rd = async k => {
            const r = await c.match(base + '.' + k + '.gz');
            if (!r) throw new Error('Falta un archivo del traductor');
            return new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
        };
        const model = await rd('model'), shortlist = await rd('lexicalShortlist'), vocab = await rd('vocab');
        this.loadTranslationModel(pair, {model, shortlist, vocabs: [vocab]});
    }

    /**
     * Frees up memory used by old translation model.''',1);assert 'loadFromCache' in w
open(O+'engine/worker.js','w').write(w)
for f in('js','wasm'):shutil.copyfile(MT+'w/bergamot-translator-worker.'+f,O+'engine/bergamot-translator-worker.'+f)
css=re.search(r"CSS='''(.*?)'''",src,re.S)[1]
css=re.sub(r'\.r\{.*?\n','',css)
css=re.sub(r'#t0:checked.*?\n#t1:checked.*?\n','',css);css=re.sub(r'\.js #q.*?\n','',css);css=re.sub(r'#q\{.*?\n','',css);css=re.sub(r'\.bar\{.*?\n\.tabs\{.*?\n\.tabs label\{.*?\n','',css);css=re.sub(r'#st\{.*?\n','',css)
css+='''
body{padding-bottom:calc(env(safe-area-inset-bottom) + 84px)}
nav{position:fixed;left:0;right:0;bottom:0;z-index:10;background:var(--card);border-top:1px solid var(--line);display:flex;padding:6px 10px calc(env(safe-area-inset-bottom) + 6px);gap:6px}
nav button{flex:1;margin:0;background:none;color:var(--mut)}nav button[aria-pressed=true]{background:var(--accs);color:var(--acc)}
#dir{display:flex;gap:6px;margin:14px 0 10px}#dir button{flex:1;margin:0;padding:10px 4px;font-size:15px;background:var(--card);color:var(--ink);border:1px solid var(--line)}#dir button[aria-pressed=true]{background:var(--acc);color:var(--bg);border-color:var(--acc)}
.in{position:relative}#q{width:100%;min-height:104px;resize:none;font:inherit;font-size:21px;line-height:1.35;padding:14px 52px 14px 14px;border-radius:14px;border:1.5px solid var(--acc);background:var(--card);color:var(--ink);display:block}
#x{position:absolute;right:4px;top:4px;margin:0;background:none;color:var(--mut);font-size:22px;padding:8px 14px}
#fq{width:100%;font:inherit;font-size:18px;padding:13px 14px;border-radius:12px;border:1.5px solid var(--acc);background:var(--card);color:var(--ink);-webkit-appearance:none;margin:14px 0 6px}
:focus-visible{outline:3px solid var(--acc);outline-offset:1px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px 14px;margin:10px 0;overflow-wrap:anywhere}.card b{font-size:13px}.card .t{font-size:22px;font-weight:600;line-height:1.3;white-space:pre-line}.card .p{margin:4px 0 0;color:var(--mut);font-size:16px}
.card .a{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}.a button{margin:0;padding:8px 12px;font-size:15px}.wait{opacity:.5}
.es b{color:var(--acc)}.msg{color:var(--mut);padding:14px 2px;margin:0}
#st{background:var(--accs);border-radius:12px;padding:10px 14px;margin:12px 0 0;font-size:15px}#st div{height:6px;border-radius:3px;background:var(--line);margin-top:8px;overflow:hidden}#st i{display:block;height:100%;width:0;background:var(--acc)}
#inst{background:var(--card);border:1.5px solid var(--acc);border-radius:14px;padding:14px 16px;margin:14px 0}#inst h2{margin-top:0}#inst ol{margin:0;padding-left:20px}
h2{font-size:17px;margin:18px 0 8px}#rec .item{display:block;width:100%;text-align:left;background:var(--card);color:var(--ink);border:1px solid var(--line);font-weight:400;margin:6px 0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.chips{display:flex;flex-wrap:wrap;gap:8px}.chip{margin:0;background:var(--card);color:var(--ink);border:1px solid var(--line);font-weight:500;padding:9px 13px}.chip[aria-pressed=true]{background:var(--acc);color:var(--bg);border-color:var(--acc)}
#bt{font-size:23px;font-weight:700;line-height:1.3;margin:18px 0 6px;scroll-margin-top:12px}#big .h{font-size:44px;font-weight:700;line-height:1.2;margin:24px 0 12px;overflow-wrap:anywhere}#big .p{font-size:20px}
#big .card{padding:12px 14px;border:1px solid var(--line)}.cr{font-size:13px;color:var(--mut)}
'''
sr=re.search(r"var stop=\{\}.*?(?=\nvar T=\[)",src,re.S)[0]
sr=sr.replace('R.map(','P.map(').replace('R.length','P.length')
data=[[x['es'],x['de'],x['pd'],x['at'],x['pa'],x['ch'],x['pc'],x['en'],x['pe'],x['k'],x['c']] for x in R]
j=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
DV='m1'
app=open('app.js',encoding='utf8').read().replace('__SEARCH__',sr).replace('__DATA__',j(data)).replace('__BUILD__',j(dict(start=S,groups=G))).replace('__FILES__',j(F)).replace('__VER__',DV)
conv=open('conv.js',encoding='utf8').read();sw=open('swpron.js',encoding='utf8').read()
help_=re.search(r"HELP='''(.*?)'''",src,re.S)[1].replace('verás el mismo texto.','verás el mismo texto. En frases libres cambia las palabras típicas, no el acento.').replace('y todos lo entienden.</p>','y todos lo entienden. En frases libres el suizo se forma con reglas y puede tener errores: ante la duda, muestra el alemán.</p>')
body=f'''<main>
<div id="st" hidden><span></span><div><i id="pb"></i></div></div>
<section id="inst" hidden><h2>Instálala en tu iPhone</h2><ol><li>Toca Compartir en Safari.</li><li>Elige «Añadir a pantalla de inicio».</li><li>Abre «Traductor» desde el icono nuevo, con wifi, y espera a que diga «Listo».</li></ol></section>
<button id="dl" hidden>Descargar</button>
<div id="v1"><div id="dir"><button data-s="es">Español →</button><button data-s="de">Alemán → Español</button><button data-s="en">Inglés → Español</button></div>
<div class="in"><textarea id="q" rows="3" aria-label="Texto para traducir" autocapitalize="sentences"></textarea><button id="x" aria-label="Borrar" hidden>✕</button></div>
<div id="out" aria-live="polite"></div><div id="rec"></div></div>
<div id="v2" hidden><div id="bt"></div><button id="bu" hidden>Deshacer</button><div id="bo" aria-live="polite"></div><div id="b1" class="chips"></div><div id="b2"></div></div>
<div id="v3" hidden><input id="fq" type="search" placeholder="Busca: baño, cuenta, tren…" aria-label="Buscar frase" autocomplete="off"><div id="fr"></div><div id="cats">{''.join(f'<details class="c" data-c="{i}"><summary><span>{c[0]}</span>{e(c[1])}<small>{sum(x["c"]==i for x in R)}</small></summary></details>' for i,c in enumerate(C))}{help_}<p class="cr">Motor de traducción: Bergamot y modelos de Mozilla Firefox (MPL 2.0). Pronunciación generada con eSpeak NG y wordfreq.</p></div></div>
</main><nav><button data-v="v1" aria-pressed="true">Traducir</button><button data-v="v2" aria-pressed="false">Armar frase</button><button data-v="v3" aria-pressed="false">Frases</button></nav><div id="big"></div>'''
p=f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Traductor</title><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Traductor"><meta name="format-detection" content="telephone=no"><meta name="theme-color" content="#0b6b58"><link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png"><style>{css}</style></head><body>{body}<script>{conv}</script><script>{sw}</script><script>{open('spell.js',encoding='utf8').read()}</script><script>{app}</script></body></html>'''
open(O+'index.html','w',encoding='utf8').write(p)
sh=['./','palabras-es.gz','index.html','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png','engine/worker.js','engine/bergamot-translator-worker.js','engine/bergamot-translator-worker.wasm']
v=hashlib.sha1((p+w).encode()).hexdigest()[:8]
open(O+'sw.js','w').write(f'''const C='traductor-app-{v}',D='traductor-datos-{DV}',F={json.dumps(sh)};
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(f=>new Request(f,{{cache:'reload'}})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('traductor-')&&x!==C&&x!==D).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{{if(e.request.method!=='GET'||e.request.url.includes('/models/'))return;e.respondWith(caches.open(C).then(c=>c.match(e.request,{{ignoreSearch:true}})).then(r=>r||fetch(e.request).catch(()=>e.request.mode==='navigate'?caches.match('index.html'):Response.error())))}});
''')
print(v,sum(x[1] for x in F)/1e6,'MB')
