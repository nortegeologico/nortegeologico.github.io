document.documentElement.classList.add('js');
const $=i=>document.getElementById(i),B=document.body;
let LANG='es';try{if(localStorage.getItem('ng-lang')==='en')LANG='en'}catch(e){}
const esc=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const fmt=t=>esc(t).replace(/\*([^*]+)\*/g,'<b>$1</b>').replace(/\n/g,'<br>');
const ES=new Map();document.querySelectorAll('[data-k],[data-i]').forEach(e=>ES.set(e,e.innerHTML));
const SVC={'Survey gyro':['Survey gyro','Gyro survey'],'Orientaciones':['Orientaciones','Tool orientation'],'Tortuosidad':['Tortuosidad','Tortuosity'],'PLT':['PLT','PLT'],'ILT':['ILT','ILT'],
 'Gyro en diamantina':['Gyro en diamantina','Gyro in diamond drilling'],'Alineación de torre':['Alineación de torre','Rig alignment'],'Gamma natural':['Gamma natural','Natural gamma'],'PLT · ILT en salmueras':['PLT · ILT en salmueras','PLT · ILT in brine'],'Barras para diamantina':['Barras para diamantina','Diamond drilling rods']};
const sn=s=>(SVC[s]||[s,s])[LANG==='en'?1:0];
const PEOPLE={og:{n:'Lautaro Juaneda',wa:'5491121662209',m:'lautaro@nortegeolog.com'},min:{n:'Lucas Molina',wa:'5492616837381',m:'lucas.molina@nortegeolog.com'}};
const sel=new Set();
function setLang(l){LANG=l;try{localStorage.setItem('ng-lang',l)}catch(e){}document.documentElement.lang=l;
 document.querySelectorAll('[data-k]').forEach(e=>{const v=EN.k[e.dataset.k];e.innerHTML=(l==='en'&&v)?fmt(v):ES.get(e)});
 document.querySelectorAll('[data-i]').forEach(e=>{const v=EN.ui[e.dataset.i];e.innerHTML=(l==='en'&&v)?v:ES.get(e)});
 $('lang').textContent=l==='en'?'ES':'EN';$('lang').setAttribute('aria-label',l==='en'?'Español':'English');mods();upd();ilt(cur);if($('dlg').open)fill()}
$('lang').onclick=()=>setLang(LANG==='en'?'es':'en');
const rows=()=>[...document.querySelectorAll('.row[data-svc]')].filter(r=>r.offsetParent!==null);
const chosen=()=>rows().map(r=>r.dataset.svc).filter(s=>sel.has(s));
let past=false;
function upd(){const n=chosen().length;$('bb').classList.toggle('on',past||n>0);
 $('bbn').textContent=n?(n+' '+(LANG==='en'?(n===1?'service':'services'):(n===1?'servicio':'servicios'))):(LANG==='en'?'Request a quote':'Solicitar cotización');
 $('bb').querySelector('[data-k]').style.display=n?'':'none';
 document.querySelectorAll('.ad').forEach(a=>{const on=sel.has(a.closest('.row').dataset.svc);a.setAttribute('aria-pressed',on);let t=a.querySelector('.lb');if(!t){t=document.createElement('span');t.className='lb';a.appendChild(t)}t.textContent=on?(LANG==='en'?'Added':'Agregado'):(LANG==='en'?'Add':'Agregar')})}
new IntersectionObserver(e=>{past=!e[0].isIntersecting;upd()}).observe(document.querySelector('.sw'));
document.querySelectorAll('.sw button').forEach(b=>b.onclick=()=>{document.querySelectorAll('.sw button').forEach(x=>x.setAttribute('aria-pressed',x===b));B.dataset.ind=b.dataset.set;upd()});
document.querySelectorAll('.row').forEach(r=>{const t=r.querySelector('.rt'),a=r.querySelector('.ad');
 if(t)t.onclick=()=>{const o=r.classList.toggle('open');t.setAttribute('aria-expanded',o)};
 a.onclick=()=>{const s=r.dataset.svc;sel.has(s)?sel.delete(s):sel.add(s);upd()}});
// modalidades (contadores de la planilla)
const MODN={wireline:59,drop:0,alambre:75};
function mods(){document.querySelectorAll('[data-m]').forEach(e=>{const v=+MODN[e.dataset.m]||0;e.querySelector('.mn').textContent=v;e.closest('.mc').classList.toggle('zero',!v)})}
// pedido
const D=$('dlg');
const val=i=>$(i).value.trim();
function msg(){const ind=B.dataset.ind==='og'?'Petróleo y Gas':'Minería',n=chosen();
 return ['Solicitud de cotización · '+ind,n.length&&'Servicios: '+n.join(', '),val('pozo')&&'Pozo / proyecto: '+val('pozo'),val('ins')&&'Pedido de barras: '+val('ins'),val('zona')&&'Yacimiento / provincia: '+val('zona'),val('prof')&&'Profundidad aproximada: '+val('prof')+' m',B.dataset.ind==='og'&&val('idc')&&'Diámetro interno de cañería: '+val('idc')+' pulg.',val('temp')&&'Temperatura de fondo: '+val('temp')+' °C',val('q')&&'Caudal estimado: '+val('q')+' m³/d',val('fecha')&&'Fecha estimada: '+val('fecha'),val('com')&&'Comentarios: '+val('com'),'—',[val('nom'),val('emp')].filter(Boolean).join(' · '),val('mail'),val('tel')&&($('cc').value+' '+val('tel'))].filter(Boolean).join('\n')}
function fill(){const p=PEOPLE[B.dataset.ind];$('indN').textContent=B.dataset.ind==='og'?'Petróleo y Gas':'Minería';$('toN').textContent=p.n;
 $('svcOpts').innerHTML=rows().map(r=>{const s=r.dataset.svc;return `<button type="button" class="opt${sel.has(s)?' on':''}" data-s="${esc(s)}" aria-pressed="${sel.has(s)}">${esc(sn(s))}</button>`}).join('');
 $('insL').hidden=!sel.has('Barras para diamantina')||B.dataset.ind!=='min';needs();links()}
const NEED={'Survey gyro':['prof','idc','temp'],'Orientaciones':['prof','idc','temp'],'Tortuosidad':['prof','idc','temp'],'PLT':['prof','idc','temp','q'],'ILT':['prof','idc','temp','q'],'Gyro en diamantina':['prof','temp'],'Alineación de torre':[],'Gamma natural':['prof','temp'],'PLT · ILT en salmueras':['prof','temp'],'Barras para diamantina':[]};
function needs(){const n=chosen(),set=new Set(n.flatMap(s=>NEED[s]||[]));document.querySelectorAll('[data-need]').forEach(l=>{l.hidden=n.length?!set.has(l.dataset.need):false})}
function links(){const p=PEOPLE[B.dataset.ind],m=msg();$('wa').href='https://wa.me/'+p.wa+'?text='+encodeURIComponent(m);$('send').href='mailto:'+p.m+'?subject='+encodeURIComponent('Solicitud de cotización')+'&body='+encodeURIComponent(m)}
$('svcOpts').onclick=e=>{const b=e.target.closest('button');if(!b)return;const s=b.dataset.s;sel.has(s)?sel.delete(s):sel.add(s);upd();fill()};
$('cot').onclick=()=>{fill();if(location.hash!=='#cotizar')history.pushState(null,'','#cotizar');dispatchEvent(new HashChangeEvent('hashchange'));D.showModal()};
D.addEventListener('input',links);$('dx').onclick=()=>D.close();
D.addEventListener('close',()=>{if(location.hash==='#cotizar')history.pushState(null,'',location.pathname+location.search)});
D.addEventListener('click',e=>{if(e.target===D)D.close()});
['wa','send'].forEach(id=>$(id).addEventListener('click',e=>{const miss=['nom','emp','mail'].filter(i=>!val(i)||(i==='mail'&&!$(i).checkValidity()));
 document.querySelectorAll('.f input').forEach(x=>x.classList.toggle('bad',miss.includes(x.id)));let er=D.querySelector('.err');
 if(miss.length||!chosen().length){e.preventDefault();e.stopImmediatePropagation();if(!er){er=document.createElement('p');er.className='err';$('send').parentNode.after(er)}
  er.textContent=!chosen().length?(LANG==='en'?'Choose at least one service.':'Elija al menos un servicio.'):(LANG==='en'?'Please complete name, company and email.':'Complete nombre, empresa y correo.')}else if(er)er.remove()},true));
// caso ILT
let cur='55';
$('qs').innerHTML=Object.keys(P_ILT).map(q=>`<button type="button" data-q="${q}" aria-pressed="false">${q} m³/h</button>`).join('');
$('lays').innerHTML=P_ILT['55'].map((_,i)=>`<div class="lay"><span>C${i+1}</span><span><i style="transform:scaleX(0)"></i></span><em>0 %</em></div>`).join('');
function ilt(q){cur=q;const v=P_ILT[q];document.querySelectorAll('#qs button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.q===q));
 document.querySelectorAll('.lay').forEach((l,i)=>{l.querySelector('i').style.transform='scaleX('+(v[i]/60)+')';l.querySelector('em').textContent=v[i]+' %'})}
$('qs').onclick=e=>{const b=e.target.closest('button');if(b)ilt(b.dataset.q)};ilt('55');
// planilla
(function(){const SH='1AkDlGVBXeksyfdMMjk8tKeJ9XCI1uWmbj4i373yD_Mg';
 const csv=s=>{const R=[];let r=[],f='',q=false;for(let i=0;i<s.length;i++){const c=s[i];if(q){if(c=='"'){if(s[i+1]=='"'){f+='"';i++}else q=false}else f+=c}else if(c=='"')q=true;else if(c==','){r.push(f);f=''}else if(c=='\n'){r.push(f);R.push(r);r=[];f=''}else if(c!='\r')f+=c}if(f!==''||r.length){r.push(f);R.push(r)}return R};
 const get=t=>fetch('https://docs.google.com/spreadsheets/d/'+SH+'/gviz/tq?tqx=out:csv&headers=1&sheet='+encodeURIComponent(t),{cache:'no-store'}).then(r=>r.ok?r.text():Promise.reject()).then(t=>{if(/^\s*</.test(t))throw 0;const R=csv(t);R.shift();return R}).catch(()=>null);
 function use(d){if(!d)return;
  (d.tx||[]).forEach(r=>{const es=(r[2]||'').trim(),en=(r[3]||'').trim(),c=(r[4]||'').trim();if(!c)return;
   const ui=/^ui\d+$/.test(c),q=ui?'[data-i="'+c+'"]':'[data-k="'+c+'"]';
   document.querySelectorAll(q).forEach(e=>{if(es){const h=ui?es:fmt(es);ES.set(e,h);if(LANG==='es')e.innerHTML=h}});if(en)(ui?EN.ui:EN.k)[c]=en});
  const n={};(d.nu||[]).forEach(r=>{const c=(r[2]||'').trim(),v=String(r[1]||'').trim().replace(',','.');if(c&&v!=='')n[c]=v});
  document.querySelectorAll('[data-n]').forEach(e=>{const v=n[e.dataset.n];if(v&&!isNaN(+v))e.textContent=v});
  ['wireline','drop','alambre'].forEach(k=>{if(n[k]!==undefined&&!isNaN(+n[k]))MODN[k]=+n[k]});mods();
  (d.co||[]).forEach(r=>{const c=(r[2]||'').trim(),v=(r[1]||'').trim();if(!c||!v)return;if(c==='visitas_url'){if(window.NG_VIS)NG_VIS(v);return}
   document.querySelectorAll('[data-ct="'+c+'"]').forEach(a=>{if(c==='mail'){a.href='mailto:'+v;a.textContent=v}else a.href=v})});
  if(LANG==='en')setLang('en')}
 try{use(JSON.parse(localStorage.getItem('ng-sheet2')||'null'))}catch(e){}
 Promise.all(['Textos','Números','Contacto'].map(get)).then(([tx,nu,co])=>{if(!tx)return;const d={tx,nu,co};use(d);try{localStorage.setItem('ng-sheet2',JSON.stringify(d))}catch(e){}});
})();
mods();upd();if(LANG==='en')setLang('en');
// rosa de rumbos: magnitudes por industria
const RING={og:[['Trayectoria','m · °','Trajectory'],['Orientación','°','Orientation'],['Tortuosidad','°/30 m','Tortuosity'],['Aporte','m³/d','Inflow'],['Admisión','m³/d','Intake']],
 min:[['Trayectoria','m · °','Trajectory'],['Torre','°','Rig'],['Gamma','API','Gamma'],['Salmuera','m³/h','Brine']]};
let rot=0;
function ring(spin){const L=RING[B.dataset.ind],n=L.length,g=document.getElementById('rl');
 if(spin){rot-=360/n;const rg=document.getElementById('rg');rg.style.animation='none';rg.style.transform='rotate('+rot+'deg)'}
 g.innerHTML=L.map((m,i)=>{const a=(i/n)*2*Math.PI+Math.PI/n,x=Math.sin(a)*120,y=-Math.cos(a)*120,px=Math.sin(a)*150,py=-Math.cos(a)*150;
  return `<circle cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" r="3.5"/><g transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${-rot})"><text y="-2" text-anchor="middle">${esc(LANG==='en'?m[2]:m[0])}</text><text class="ru" y="15" text-anchor="middle">${esc(m[1])}</text></g>`}).join('');
 document.getElementById('rc').textContent=n+(LANG==='en'?' measurements':' mediciones')}
document.querySelectorAll('.sw button').forEach(b=>b.addEventListener('click',()=>ring(true)));
document.getElementById('lang').addEventListener('click',()=>ring(false));
ring(false);
