import gi,sys,os
gi.require_version('Gtk','3.0');gi.require_version('WebKit2','4.1')
from gi.repository import Gtk,WebKit2,GLib
w=Gtk.Window();w.set_default_size(390,844);v=WebKit2.WebView();w.add(v);w.show_all()
s=v.get_settings();s.set_enable_write_console_messages_to_stdout(True)
JS='''(async()=>{const t0=Date.now();while(!window.__t||!__t.ready.ok){if(Date.now()-t0>70000)throw Error('timeout '+document.getElementById('st').textContent);await new Promise(r=>setTimeout(r,200))}
const o=['WEBKIT listo '+(Date.now()-t0)+'ms sw='+!!navigator.serviceWorker.controller];for(const x of ['Perdí mi maleta en el tren y necesito ayuda','¿Dónde puedo comprar un boleto?']){const t=Date.now(),r=await __t.translate(x,'es');o.push(r.map(q=>q.t).join(' | ')+' '+(Date.now()-t)+'ms')}
o.push((await __t.translate('Der Zug hat zehn Minuten Verspätung.','de'))[0].t);console.log(o.join('\\n'));document.title='FIN'})().catch(e=>{console.log('WKERR '+e);document.title='FIN'})'''
def lc(v,e):
    if e==WebKit2.LoadEvent.FINISHED:v.evaluate_javascript(JS,-1,None,None,None,None,None)
v.connect('load-changed',lc);v.connect('notify::title',lambda *a:v.get_title()=='FIN' and Gtk.main_quit())
GLib.timeout_add_seconds(90,Gtk.main_quit)
v.load_uri('http://localhost:8203/traductor/');Gtk.main()
