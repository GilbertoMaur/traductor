// Corrector de español: faltas de una o dos letras, acentos y confusiones b/v, h, s/c/z, ll/y, k/qu.
(function(g){
var F=null,A='abcdefghijklmnñopqrstuvwxyzáéíóúü';
var KEEP=/^(esta|estas|este|esto|si|el|tu|mi|como|que|se|de|te|solo|aun|cual|quien|donde|cuando|cuanto|porque|hacia|seria|sabia|publico|practico|termino|numero|ingles|papa|papas|perdida|hablo|llego|pago|trabajo|cambio|gusto|paso|quede|compre|pague|llame|busque|tome|viaje|deje|reserve|regalo|ano|continua|cena|desayuno|almuerzo|camino|bano|lavo|peso|dejo|toco|espero|entro|quedo|estudio|marco|uso|ayudo|perdio)$/;
var X={tacsi:'taxi',taksi:'taxi',tasi:'taxi',taxy:'taxi',ano:'año',anos:'años',bano:'baño',banos:'baños',manana:'mañana',nino:'niño',ninos:'niños',nina:'niña',senor:'señor',senora:'señora',espanol:'español',pequeno:'pequeño',xq:'porque',pq:'porque',q:'que',k:'que',tmb:'también',tb:'también',porfa:'por favor',porfavor:'por favor',xfa:'por favor',grasias:'gracias',ola:'hola',aki:'aquí',ingles:'inglés',numero:'número',perdio:'perdió',aver:'a ver',haber:'haber',almenos:'al menos',osea:'o sea',nose:'no sé',tengoque:'tengo que',haci:'así',asi:'así',ahi:'ahí',despues:'después',telefono:'teléfono',alguin:'alguien',algien:'alguien',kiero:'quiero',ntp:'no te preocupes',vinos:'vinos',euros:'euros',hoteles:'hoteles'};
function load(t){if(!t)return;F=new Map();t.split('\n').forEach(function(l,i){var p=l.split(' ');F.set(p[0],+p[1])})}
function fr(w){return F.get(w)||0}
function pl(s){return s.normalize('NFD').replace(/[\u0300\u0301\u0308]/g,'').normalize('NFC')}
function ph(s){return pl(s).replace(/ll/g,'y').replace(/qu(?=[ei])/g,'k').replace(/c(?=[ei])|z/g,'s').replace(/c/g,'k').replace(/v/g,'b').replace(/(^|[^k])h/g,'$1').replace(/g(?=[ei])/g,'j').replace(/x|ks/g,'s').replace(/(.)\1/g,'$1')}
function ed(w){var o=new Set(),i,j;for(i=0;i<=w.length;i++){var a=w.slice(0,i),b=w.slice(i);if(b)o.add(a+b.slice(1));if(b.length>1)o.add(a+b[1]+b[0]+b.slice(2));for(j=0;j<A.length;j++){if(b)o.add(a+A[j]+b.slice(1));o.add(a+A[j]+b)}}return o}
var memo={};
function best(w){if(memo[w])return memo[w];var c=[],p=ph(w),e1=ed(w);
 e1.forEach(function(x){var f=fr(x);if(f)c.push([x,f+(ph(x)===p?2:0)+(x[0]===w[0]?.8:0)+(x.length===w.length&&x.split('').sort().join('')===w.split('').sort().join('')?.9:0)+(x.length===w.length+1?.3:0)])});
 F.forEach(function(f,x){if(Math.abs(x.length-w.length)<3&&f>2.8&&ph(x)===p)c.push([x,f+1.7])});
 if(!c.length&&w.length>5)e1.forEach(function(y){if(y.length>=w.length-1)ed(y).forEach(function(x){var f=fr(x);if(f>3)c.push([x,f+(x[0]===w[0]?.8:-1)])})});
 c.sort(function(a,b){return b[1]-a[1]});return memo[w]=c.length?c[0]:[w,0]}
function acc(w){ // «dias» -> «días»
 var b=null,m=fr(w);for(var i=0;i<w.length;i++){var k='aeioun'.indexOf(w[i]);if(k<0)continue;var x=w.slice(0,i)+'áéíóúñ'[k]+w.slice(i+1),f=fr(x);if(k===3&&i===w.length-1&&m>1.5&&f<m+1.2)continue;if(f>m+.25&&(!b||f>b[1]))b=[x,f]}return b?b[0]:w}
function word(w,first,all){var l=w.toLowerCase(),r=l,up=w[0]!==l[0];
 if(X[l])r=X[l];
 else if(l.length<3||KEEP.test(l)||/\d/.test(l))return w;
 else if(up&&!first&&!all)return w;
 else{var f=fr(l);
  if(f){r=/[áéíóúñü]/.test(l)?l:acc(l);if(r===l&&f<2.75){var b=best(l);if(b[0]!==l&&fr(b[0])>f+1.6&&(ph(b[0])===ph(l)||fr(b[0])>f+2.3&&l.length>4))r=b[0]}}
  else if(up&&first&&l.length<4)return w;
  else r=best(l)[0]}
 if(r===l)return w;return up?r[0].toUpperCase()+r.slice(1):r}
function fix(t){if(!F)return t;var all=t===t.toUpperCase()&&/[A-Z]{4}/.test(t);if(all)t=t.toLowerCase();var first=true;
 t=t.replace(/[a-zA-ZñáéíóúüÑÁÉÍÓÚÜ]+|[.?!¿¡\n]/g,function(w){if(!/[a-zñáéíóúü]/i.test(w)){first=true;return w}var r=word(w,first,all);first=false;return r});
 return ctx(t)}
var L='a-zñáéíóúü';
function rx(s){return new RegExp('(^|[^'+L+'])'+s+'(?!['+L+'])','gi')}
var CT=[[rx('(como|cómo) estas'),'$1cómo estás'],[rx('(como|cómo) esta (usted|señora?|todo)'),'$1cómo está $3'],[rx('que tal'),'$1qué tal'],[rx('(yo|él|ella|usted|no|me|ya|todo|comida|hotel|tren) esta(?= )'),'$1$2 está'],[rx('esta (abierto|abierta|cerrado|cerrada|lejos|cerca|incluido|incluida|libre|ocupado|ocupada|roto|rota|enfermo|enferma|muy|bien|mal|perdido|frío|fría|caliente|listo|lista|rico|rica|en|aquí|ahí)'),'$1está $2'],[rx('(el|la|los|las|mi|su) (.{2,14}) esta (?=[a-zñáéíóú]+(ado|ada|ido|ida|to|ta))'),'$1$2 $3 está '],[rx('mas'),'$1más'],[rx('tu (eres|puedes|tienes|quieres|sabes)'),'$1tú $2'],[rx('a que hora'),'$1a qué hora'],[rx('ay (un|una|algún|alguna|algun|algo|mucho|mucha|otro|otra)'),'$1hay $2'],[rx('voy a ver'),'$1voy a ver'],[rx('(me|te|le|nos) (gustaria)'),'$1$2 gustaría'],[rx('si, por favor'),'$1sí, por favor']];
function ctx(t){CT.forEach(function(c){t=t.replace(c[0],c[1])});return t}
g.Sp={load:load,fix:fix,last:''};
})(typeof self!=='undefined'?self:globalThis);
