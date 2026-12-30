const {chromium,devices}=require('playwright');const http=require('http'),fs=require('fs');const O='/mnt/project-files/traductor/';
(async()=>{
const b=await chromium.launch();
let p=await b.newPage();
for(const s of[180,192,512]){await p.setViewportSize({width:s,height:s});await p.setContent(`<body style="margin:0;width:${s}px;height:${s}px;background:#0b6b58;color:#fff;display:flex;align-items:center;justify-content:center;font:700 ${s*.44}px 'DejaVu Sans'">Ña</body>`);await p.screenshot({path:O+`web/icon-${s}.png`})}
await p.goto('file://'+__dirname+'/print.html');await p.pdf({path:O+'Traductor.pdf',preferCSSPageSize:true,printBackground:true,tagged:true,outline:true,displayHeaderFooter:false});
const mt={html:'text/html',js:'text/javascript',png:'image/png',webmanifest:'application/manifest+json'};
const srv=http.createServer((q,r)=>{let f=q.url.split('?')[0].replace('/app/','')||'index.html';try{const d=fs.readFileSync(O+'web/'+f);r.setHeader('content-type',mt[f.split('.').pop()]);r.end(d)}catch(e){r.statusCode=404;r.end()}}).listen(8123);
const ip={...devices['iPhone 13']};delete ip.defaultBrowserType;
let c=await b.newContext(ip);p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));p.on('console',m=>m.type()=='error'&&er.push(m.text()));
await p.goto('http://localhost:8123/app/');await p.waitForFunction(()=>document.getElementById('st').textContent.includes('Lista'));await p.screenshot({path:'a.png'});
srv.close();srv.closeAllConnections();await c.setOffline(true);await p.reload();
for(const q of['baño','cuenta','quiero una cerveza','donde esta la farmacia','boleto de tren','Spital','me duele la cabeza','25','desayuno','aeropuerto','zanahoria','carro','xqzk','hola','tarjeta','cuanto vale']){await p.fill('#q',q);console.log(q,'=>',await p.$$eval('#res .es,#res .msg',x=>x.slice(0,4).map(e=>e.textContent)))}
await p.fill('#q','la cuenta');await p.screenshot({path:'b.png'});await p.click('#res .e');await p.screenshot({path:'c.png'});await p.click('#big button');
await p.fill('#q','');await p.click('label[for=t3]');await p.click('details.c summary');await p.screenshot({path:'d.png'});
console.log('overflow',await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth),'errors',er);
c=await b.newContext({...ip,javaScriptEnabled:false});p=await c.newPage();await p.goto('file://'+O+'Traductor.html');await p.click('details.c summary');await p.click('label[for=t2]');await p.screenshot({path:'e.png'});
await b.close();process.exit()})()
