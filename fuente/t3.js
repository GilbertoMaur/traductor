const {chromium,devices}=require('playwright'),{spawn}=require('child_process');const port=process.argv[2]||8211;
(async()=>{const s=spawn('python3',[__dirname+'/srv.py',port]);await new Promise(r=>setTimeout(r,900));const b=await chromium.launch();const c=await b.newContext();const p=await c.newPage();p.on('console',m=>/error|warn/.test(m.type())&&console.log('  consola:',m.text()));
await p.goto(`http://localhost:${port}/traductor/`);await p.waitForFunction(()=>__t.ready.ok,null,{timeout:40000});
const T=(x,l)=>p.evaluate(([x,l])=>__t.translate(x,l).then(r=>r.map(q=>q.t).join(' | '),e=>'ERR '+e.message),[x,l]);
console.log('X',await p.evaluate(()=>1));console.log('1',await T('Hola buenos dias','es'));
for(let i=0;i<4;i++){console.log('de',await T('Bitte warten Sie hier, der Arzt kommt.','de'));console.log('en',await T('The room is ready now','en'));console.log('es',await T('Hola buenos dias','es'))}
console.log('--- carrera');console.log(await p.evaluate(async()=>{const o=[];for(let k=0;k<3;k++){const r=await Promise.all([__t.translate('Hola buenos dias','es'),__t.translate('Bitte warten Sie hier','de'),__t.translate('Necesito un taxi ahora','es'),__t.translate('The room is ready','en'),__t.translate('Tengo mucha hambre hoy','es')].map(q=>q.then(r=>r.map(x=>x.t).join(' | '),e=>'ERR '+e.message)));o.push(...r)}return o.join('\n')}));
console.log('después',await T('Hola buenos dias','es'));
console.log('--- 150 seguidas, vacías:',await p.evaluate(async()=>{let v=0;for(let i=0;i<150;i++){const r=await __t.translate('Hola buenos dias amigo '+i,'es');if(r.some(x=>!x.t.trim()))v++}return v}));
await b.close();s.kill();process.exit()})().catch(e=>{console.log(e);process.exit(1)})
