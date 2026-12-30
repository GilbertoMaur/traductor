const {chromium,devices}=require('playwright'),{spawn}=require('child_process');
(async()=>{const s=spawn('python3',[__dirname+'/srv.py','8201']);await new Promise(r=>setTimeout(r,900));
const b=await chromium.launch();const ip={...devices['iPhone 13']};delete ip.defaultBrowserType;const er=[];
const c=await b.newContext({...ip,permissions:['clipboard-write']});await c.addInitScript(()=>{Object.defineProperty(navigator,'standalone',{get:()=>true})});let p=await c.newPage();const hook=p=>{p.on('pageerror',e=>er.push(e.message));p.on('console',m=>/error|warn/.test(m.type())&&er.push(m.text()))};hook(p);
let t=Date.now();await p.goto('http://localhost:8201/traductor/');await p.waitForTimeout(700);await p.screenshot({path:'n1.png'});await p.waitForFunction(()=>__t.ready.ok,null,{timeout:60000});console.log('descarga+carga',Date.now()-t);
s.kill();await c.setOffline(true);await p.close();p=await c.newPage();hook(p);t=Date.now();await p.goto('http://localhost:8201/traductor/');await p.waitForFunction(()=>__t.ready.ok);console.log('arranque sin red',Date.now()-t);
await p.fill('#q','Perdí mi maleta en el tren, ¿me puede ayudar?');await p.waitForSelector('#out .card');await p.waitForTimeout(500);await p.screenshot({path:'n2.png',fullPage:true});
for(const x of require('fs').readFileSync(process.env.HOME+'/mt/s2.txt','utf8').trim().split('\n')){t=Date.now();const r=await p.evaluate(x=>__t.translate(x,'es'),x);console.log('\n'+x+'  '+(Date.now()-t)+'ms');r.forEach(q=>console.log('  '+q.k,q.t,'  ['+q.p+']'))}
for(const [x,l] of [['Wo ist Ihr Ausweis','de'],['Der nächste Zug fährt um 15 Uhr von Gleis 4 ab.','de'],['Bitte warten Sie hier, der Arzt kommt gleich','de'],['The room is not ready yet','en']])console.log(x,'=>',(await p.evaluate(([x,l])=>__t.translate(x,l),[x,l]))[0].t);
await p.click('nav button[data-v=v2]');await p.screenshot({path:'n3.png'});await p.click('text=Me puede traer');await p.click('.chip:text-is("una botella de agua")');await p.click('.chip:text-is("por favor")');await p.waitForSelector('#bo .card');await p.waitForTimeout(300);await p.evaluate(()=>scrollTo(0,0));await p.screenshot({path:'n4.png'});
await p.click('nav button[data-v=v3]');await p.fill('#fq','cuenta');await p.click('#fr .e');await p.screenshot({path:'n5.png'});
console.log('overflow',await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth),'errores',er);
const c2=await b.newContext(ip);p=await c2.newPage();const s2=spawn('python3',[__dirname+'/srv.py','8202']);await new Promise(r=>setTimeout(r,900));await p.goto('http://localhost:8202/traductor/');await p.waitForTimeout(800);await p.screenshot({path:'n6.png'});s2.kill();
await b.close();process.exit()})().catch(e=>{console.log(e);process.exit(1)})
