# Generador de la web nueva (index.html). Ejecutar: python3 gen.py
import json,re,html as H
D=json.load(open('/tmp/keys.json'));K0,I0,EN0=D['K'],D['I'],D['EN']
ENw=json.load(open('/tmp/enw.json'))['ENw']
tracker=open('/tmp/tracker.js').read();lgy=open('/tmp/lgy2.js').read()
ENk=dict(EN0['k']);ENu=dict(EN0['ui'])
for k,v in list(ENk.items()):
    ENk[k]=v.replace('guides and pumps','centralizers and pumps').replace('and guide design','and centralizer design').replace('rods, guides and pump','rods, centralizers and pump')
ENk.update(ENw)
ENk['produccion.h_ej']='Injection share by zone'
ENk['produccion.texto3']=ENk['produccion.texto3'].replace(' enters the formation',' enters')
ENu['ui93']='Data Fiscal'
NEW={}
def W(key,es,en,tag='span',a=''):
    ENk[key]=en;NEW[key]=(es,en);return f'<{tag} data-k="{key}"{a}>{es}</{tag}>'
def K(key,tag='span',a=''):
    return f'<{tag} data-k="{key}"{a}>{K0[key]}</{tag}>'
def I(key,tag='span',a=''):
    return f'<{tag} data-i="{key}"{a}>{I0[key]}</{tag}>'
PLUS='<svg viewBox="0 0 20 20" aria-hidden="true"><path class="pl" d="M10 4v12M4 10h12"/><path class="ck" d="M4 10.5l4 4 8-9"/></svg>'
def row(svc,mk,mes,men,unit,sk,ses,sen,detail):
    return (f'<div class="row" data-svc="{svc}"><div class="rh"><button class="rt" type="button" aria-expanded="false">'
            f'<span class="m">{W(mk,mes,men)}<span class="u">{unit}</span></span>{W(sk,ses,sen,"span",chr(32)+"class=\"meta\"")}</button>'
            f'<button class="ad" type="button" aria-pressed="false" aria-label="Agregar {svc} al pedido">{PLUS}</button></div>'
            f'<div class="rd"><div class="rdi">{detail}</div></div></div>')
def dl(pairs,note):
    return '<dl class="spec">'+''.join(f'<div>{I(a,"dt")}{I(b,"dd")}</div>' for a,b in pairs)+'</dl>'+I(note,'p',' class="note"')
GY=[('ui260','ui261'),('ui22','ui230'),('ui24','ui232'),('ui25','ui26'),('ui262','ui263'),('ui264','ui265'),('ui27','ui28'),('ui29','ui266'),('ui298','ui299'),('ui267','ui268')]
GM=[('ui273','ui274'),('ui275','ui276'),('ui277','ui278'),('ui279','ui280'),('ui281','ui282'),('ui283','ui284'),('ui285','ui286'),('ui287','ui288'),('ui289','ui290'),('ui291','ui292'),('ui293','ui294'),('ui295','ui296')]
def mod(m,t,d):
    return f'<div class="mc"><b>{K(t)}</b><span>{K(d)}</span><em data-m="{m}"><i class="mn">0</i> {W("w.srv","servicios realizados","jobs performed")}</em><em class="dsp" data-md="{m}">{W("w.disp","Disponible · consultar","Available · ask us")}</em></div>'
tray=('<div class="c2"><div><div class="g">'+K('direccional.texto2','p')+'</div>'+
 '<div class="g"><h4>'+W('w.hMod','Modalidades','Run modes')+'</h4><div class="mods">'+mod('wireline','direccional.modo1','direccional.span1')+mod('drop','direccional.modo3','direccional.span3')+mod('alambre','direccional.modo4','direccional.span4')+'</div></div>'+
 '<div class="g"><h4>'+K('direccional.k_cuando')+'</h4><div class="mods">'+''.join(f'<div class="mc"><b>{K(f"direccional.w{i}t")}</b><span>{K(f"direccional.w{i}d")}</span></div>' for i in (1,2,3))+'</div>'+K('direccional.w_n','p',' class="note"')+'</div></div><div>'+
 '<div class="g"><h4>'+I('ui35')+'</h4><ul class="pts">'+''.join(K(f'direccional.punto{i}','li') for i in (1,2,3,4))+'</ul></div>'+
 '<div class="g"><h4>'+K('direccional.h_spec')+'</h4>'+K('direccional.m1','p')+K('direccional.m2','p')+'</div>'+
 '<div class="g"><h4>'+I('ui21')+'</h4>'+dl(GY,'ui271')+'</div></div></div>')
ori=(K('direccional.texto3','p')+'<div class="chips">'+''.join(K(f'direccional.chip{i}') for i in range(1,6))+'</div><h4>'+I('ui36')+'</h4>'+K('direccional.texto4','p'))
tor=(K('direccional.texto5','p')+'<h4>'+I('ui37')+'</h4><ul class="pts">'+''.join(K(f'direccional.punto{i}','li') for i in (5,6,7))+'</ul>'+
 '<div class="simb"><div>'+K('direccional.h_sim','b')+K('direccional.t_sim','p')+'</div><a class="btn2" href="https://apps.nortegeolog.com/simulmd" target="_blank" rel="noopener">'+K('direccional.b_sim')+' ↗</a></div>')
OG=[row('Survey gyro','w.mTray','Trayectoria del pozo','Well trajectory','m · °','w.sTray','Survey gyro · perforación, terminación y producción','Gyro survey · drilling, completion and production',tray),
 row('Orientaciones','w.mOri','Orientación de herramientas','Tool orientation','°','w.sOri','Whipstock, cañones, UBHO / mule shoe, coronas','Whipstock, perforating guns, UBHO / mule shoe, cores',ori),
 row('Tortuosidad','w.mTor','Tortuosidad','Tortuosity','°/30 m','w.sTor','Gyro continuo · bombeo mecánico','Continuous gyro · rod pumping',tor),
 row('PLT','w.mApo','Aporte de cada capa','Inflow from each zone','m³/d','w.sPlt','PLT · pozos productores','PLT · producing wells',K('produccion.texto2','p')),
 row('ILT','w.mAdm','Admisión de cada capa','Intake into each zone','m³/d','w.sIlt','ILT · pozos inyectores','ILT · injection wells',K('produccion.texto3','p'))]
MI=[row('Gyro en diamantina','w.mTray2','Trayectoria del pozo','Well trajectory','m · °','w.sGd','Gyro · perforación diamantina','Gyro · diamond drilling',K('mineria.texto2','p')+'<h4>'+I('ui272')+'</h4>'+dl(GM,'ui297')),
 row('Alineación de torre','w.mRig','Rumbo e inclinación de la torre','Rig azimuth and inclination','°','w.sRig','Alineación de torre','Rig alignment',K('mineria.texto6','p')),
 row('Gamma natural','w.mGam','Radiación natural','Natural gamma','API','w.sGam','Gamma natural · correlación litológica','Natural gamma · lithological correlation',K('mineria.texto4','p')),
 row('PLT · ILT en salmueras','w.mSal','Aporte y admisión en salmuera','Brine inflow and injection profile','m³/h','w.sSal','PLT · ILT · proyectos de litio','PLT · ILT · lithium projects',K('mineria.texto5','p'))]
PLTHOW='<div class="how og"><h3>'+W('w.hPltHow','PLT · ILT: cómo trabajamos','PLT · ILT: how we work')+'</h3><ul class="pts row5">'+''.join(K(f'produccion.punto{i}','li') for i in range(1,6))+'</ul></div>'
P_ILT={"10":[18,10,2,2,0,4,11,24,8,21,0,0,0],"20":[39,1,2,1,2,8,5,23,8,4,7,0,0],"30":[38,3,4,5,0,1,10,18,5,9,3,4,0],"40":[53,0,4,0,1,5,6,20,1,8,2,0,0],"55":[54,6,1,3,1,3,6,15,3,5,3,0,0]}
CSS=open('/home/claude/nueva/style.css').read()
JS=open('/home/claude/nueva/app.js').read()
PAGE_PLACEHOLDER=1
page=f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Norte Geolog · Servicios en pozo</title>
<meta name="claude:search" content="Vista previa de la nueva web de una empresa de servicios en pozo para petróleo, gas y minería. Se elige la industria, se ven los servicios por lo que miden con su detalle técnico, se arma un pedido de varios servicios y se envía por WhatsApp o correo. Diseño claro y tipográfico con un caso interactivo de salmuera.">
<meta name="description" content="Servicios en pozo para petróleo, gas y minería: survey gyro, orientaciones, tortuosidad, PLT · ILT, alineación de torre, gamma natural y barras para diamantina.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@300;400;600;700&family=Source+Code+Pro:wght@500&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body data-ind="og">
<header class="hd"><div class="w">
<a class="brand" href="#" aria-label="Inicio"><img src="media/logo-hd-base.webp" alt="Norte Geolog" width="101" height="60"><canvas class="lgy" width="160" height="160" aria-hidden="true"></canvas></a>
<nav class="nav" aria-label="Principal"><a href="#medimos">{W('w.navS','Servicios','Services')}</a><a href="#nosotros">{I('ui3')}</a><a href="#contacto">{I('ui90')}</a></nav>
<button class="lang" id="lang" type="button" aria-label="English">EN</button>
</div></header>
<main>
<section class="hero"><div class="w hw"><div class="hl">

<h1 data-k="inicio.titulo1">Sabemos de pozos.</h1>
{W('w.lead','Medimos lo que pasa en el pozo.','We measure what happens in the well.','p',' class="lead"')}
<div class="sw" role="group" aria-label="Industria">
<button type="button" data-set="og" aria-pressed="true">{I('ui200','span',' class="t"')}{W('w.ogCuencas','Cuencas Neuquina, Cuyana, Golfo San Jorge y Noroeste','Neuquén, Cuyo, Golfo San Jorge and Northwest basins','span',' class="s"')}</button>
<button type="button" data-set="min" aria-pressed="false">{I('ui201','span',' class="t"')}{W('w.minSub','Perforación diamantina y proyectos de litio','Diamond drilling and lithium projects','span',' class="s"')}</button>
</div></div><div class="hr"><svg class="ring" id="ring" viewBox="-215 -215 430 430" role="img" aria-label="Rosa de rumbos con las magnitudes que medimos"><g class="rg" id="rg"><circle r="184" fill="none" stroke="#0B1620" stroke-width="1.2"/><circle r="150" fill="none" stroke="#D5DEE7"/><g stroke="#0B1620" stroke-width="1"><line x1="0.0" y1="-166.0" x2="0.0" y2="-184.0"/><line x1="15.3" y1="-175.3" x2="16.0" y2="-183.3"/><line x1="30.6" y1="-173.3" x2="32.0" y2="-181.2"/><line x1="45.6" y1="-170.0" x2="47.6" y2="-177.7"/><line x1="60.2" y1="-165.4" x2="62.9" y2="-172.9"/><line x1="74.4" y1="-159.5" x2="77.8" y2="-166.8"/><line x1="83.0" y1="-143.8" x2="92.0" y2="-159.3"/><line x1="100.9" y1="-144.2" x2="105.5" y2="-150.7"/><line x1="113.1" y1="-134.8" x2="118.3" y2="-141.0"/><line x1="124.5" y1="-124.5" x2="130.1" y2="-130.1"/><line x1="134.8" y1="-113.1" x2="141.0" y2="-118.3"/><line x1="144.2" y1="-100.9" x2="150.7" y2="-105.5"/><line x1="143.8" y1="-83.0" x2="159.3" y2="-92.0"/><line x1="159.5" y1="-74.4" x2="166.8" y2="-77.8"/><line x1="165.4" y1="-60.2" x2="172.9" y2="-62.9"/><line x1="170.0" y1="-45.6" x2="177.7" y2="-47.6"/><line x1="173.3" y1="-30.6" x2="181.2" y2="-32.0"/><line x1="175.3" y1="-15.3" x2="183.3" y2="-16.0"/><line x1="166.0" y1="-0.0" x2="184.0" y2="-0.0"/><line x1="175.3" y1="15.3" x2="183.3" y2="16.0"/><line x1="173.3" y1="30.6" x2="181.2" y2="32.0"/><line x1="170.0" y1="45.6" x2="177.7" y2="47.6"/><line x1="165.4" y1="60.2" x2="172.9" y2="62.9"/><line x1="159.5" y1="74.4" x2="166.8" y2="77.8"/><line x1="143.8" y1="83.0" x2="159.3" y2="92.0"/><line x1="144.2" y1="100.9" x2="150.7" y2="105.5"/><line x1="134.8" y1="113.1" x2="141.0" y2="118.3"/><line x1="124.5" y1="124.5" x2="130.1" y2="130.1"/><line x1="113.1" y1="134.8" x2="118.3" y2="141.0"/><line x1="100.9" y1="144.2" x2="105.5" y2="150.7"/><line x1="83.0" y1="143.8" x2="92.0" y2="159.3"/><line x1="74.4" y1="159.5" x2="77.8" y2="166.8"/><line x1="60.2" y1="165.4" x2="62.9" y2="172.9"/><line x1="45.6" y1="170.0" x2="47.6" y2="177.7"/><line x1="30.6" y1="173.3" x2="32.0" y2="181.2"/><line x1="15.3" y1="175.3" x2="16.0" y2="183.3"/><line x1="0.0" y1="166.0" x2="0.0" y2="184.0"/><line x1="-15.3" y1="175.3" x2="-16.0" y2="183.3"/><line x1="-30.6" y1="173.3" x2="-32.0" y2="181.2"/><line x1="-45.6" y1="170.0" x2="-47.6" y2="177.7"/><line x1="-60.2" y1="165.4" x2="-62.9" y2="172.9"/><line x1="-74.4" y1="159.5" x2="-77.8" y2="166.8"/><line x1="-83.0" y1="143.8" x2="-92.0" y2="159.3"/><line x1="-100.9" y1="144.2" x2="-105.5" y2="150.7"/><line x1="-113.1" y1="134.8" x2="-118.3" y2="141.0"/><line x1="-124.5" y1="124.5" x2="-130.1" y2="130.1"/><line x1="-134.8" y1="113.1" x2="-141.0" y2="118.3"/><line x1="-144.2" y1="100.9" x2="-150.7" y2="105.5"/><line x1="-143.8" y1="83.0" x2="-159.3" y2="92.0"/><line x1="-159.5" y1="74.4" x2="-166.8" y2="77.8"/><line x1="-165.4" y1="60.2" x2="-172.9" y2="62.9"/><line x1="-170.0" y1="45.6" x2="-177.7" y2="47.6"/><line x1="-173.3" y1="30.6" x2="-181.2" y2="32.0"/><line x1="-175.3" y1="15.3" x2="-183.3" y2="16.0"/><line x1="-166.0" y1="0.0" x2="-184.0" y2="0.0"/><line x1="-175.3" y1="-15.3" x2="-183.3" y2="-16.0"/><line x1="-173.3" y1="-30.6" x2="-181.2" y2="-32.0"/><line x1="-170.0" y1="-45.6" x2="-177.7" y2="-47.6"/><line x1="-165.4" y1="-60.2" x2="-172.9" y2="-62.9"/><line x1="-159.5" y1="-74.4" x2="-166.8" y2="-77.8"/><line x1="-143.8" y1="-83.0" x2="-159.3" y2="-92.0"/><line x1="-144.2" y1="-100.9" x2="-150.7" y2="-105.5"/><line x1="-134.8" y1="-113.1" x2="-141.0" y2="-118.3"/><line x1="-124.5" y1="-124.5" x2="-130.1" y2="-130.1"/><line x1="-113.1" y1="-134.8" x2="-118.3" y2="-141.0"/><line x1="-100.9" y1="-144.2" x2="-105.5" y2="-150.7"/><line x1="-83.0" y1="-143.8" x2="-92.0" y2="-159.3"/><line x1="-74.4" y1="-159.5" x2="-77.8" y2="-166.8"/><line x1="-60.2" y1="-165.4" x2="-62.9" y2="-172.9"/><line x1="-45.6" y1="-170.0" x2="-47.6" y2="-177.7"/><line x1="-30.6" y1="-173.3" x2="-32.0" y2="-181.2"/><line x1="-15.3" y1="-175.3" x2="-16.0" y2="-183.3"/></g><g font-family="Source Code Pro,monospace" font-size="11" fill="#5E6E7E"><text x="0.0" y="-194.0" text-anchor="middle">0</text><text x="99.0" y="-167.5" text-anchor="middle">30</text><text x="171.5" y="-95.0" text-anchor="middle">60</text><text x="198.0" y="4.0" text-anchor="middle">90</text><text x="171.5" y="103.0" text-anchor="middle">120</text><text x="99.0" y="175.5" text-anchor="middle">150</text><text x="0.0" y="202.0" text-anchor="middle">180</text><text x="-99.0" y="175.5" text-anchor="middle">210</text><text x="-171.5" y="103.0" text-anchor="middle">240</text><text x="-198.0" y="4.0" text-anchor="middle">270</text><text x="-171.5" y="-95.0" text-anchor="middle">300</text><text x="-99.0" y="-167.5" text-anchor="middle">330</text></g><g id="rl" font-family="Source Sans 3,sans-serif"></g></g><path d="M0 -212 L9 -190 L-9 -190 Z" fill="#F1AF0D"/><line x1="0" y1="-188" x2="0" y2="-60" stroke="#F1AF0D" stroke-width="2"/><circle r="5" fill="#0B1620"/><text id="rc" y="40" text-anchor="middle" font-family="Source Code Pro,monospace" font-size="13" fill="#3C4B5A"></text></svg></div></div></section>

<section class="sec" id="medimos"><div class="w">
{W('w.hMed','Qué medimos','What we measure','h2',' class="h2"')}
{W('w.hint','Toque un servicio para ver el detalle. Agregue los que necesite y cotícelos en un solo pedido.','Tap a service to see the details. Add the ones you need and get them quoted in a single request.','p',' class="hint"')}
<div class="mag og">{''.join(OG)}</div>
{PLTHOW}
<div class="mag mi">{''.join(MI)}</div>
</div></section>

<section class="sec mi"><div class="w">
{K('produccion.h_ej','h2',' class="h2"')}
{K('produccion.t_ej','p',' class="lead sm"')}
<div class="ilt"><div class="qs" id="qs" role="group" aria-label="Caudal"></div><div id="lays" role="img" aria-label="Distribución de la inyección por capa"></div></div>
<div class="insu"><div>{K('mineria.h_ins','b')}{K('mineria.t_ins','p')}</div>
<div class="row" data-svc="Barras para diamantina" style="border:0"><button class="ad" type="button" aria-pressed="false" aria-label="Agregar barras para diamantina al pedido">{PLUS}</button></div></div>
</div></section>

<section class="sec og band"><div class="w">
{I('ui319','h2',' class="h2"')}
<div class="nums">
<div><b data-n="pozos">117</b>{K('inicio.stat2')}</div>
<div><b data-n="pads">31</b>{K('inicio.f1')}</div>
<div><b data-n="yacimientos">7</b>{I('ui322')}</div>
</div></div></section>

<section class="sec" id="nosotros"><div class="w two">
<div>{K('nosotros.titulo1','h2',' class="h2"')}{K('nosotros.texto1','p',' class="lead sm"')}</div>
<div>{K('nosotros.subtitulo1','h3')}{K('nosotros.texto2','p')}<ul class="pts">{''.join(K(f"nosotros.punto{i}","li") for i in (1,2,3))}</ul>
<h3 class="og">{K('inicio.h_por')}</h3><ul class="pts og"><li><b>{K('inicio.por2t')}.</b> {K('inicio.por2d')}</li><li><b>{K('inicio.por4t')}.</b> {K('inicio.por4d')}</li></ul>
<h3>{I('ui50')}</h3>{W('w.baseOg','Base operativa en Neuquén. Operaciones en las cuencas Neuquina, Cuyana, Golfo San Jorge y Noroeste.','Operations base in Neuquén. Operations in the Neuquén, Cuyo, Golfo San Jorge and Northwest basins.','p',' class="og"')}{W('w.baseMi','Base en Mendoza para minería.','Mendoza base for mining.','p',' class="mi"')}</div>
</div></section>

<section class="dark sec" id="contacto"><div class="w">
{W('w.hCt','Hable con quien opera.','Talk to the people who run the job.','h2',' class="h2"')}
<div class="ct og">{W('w.cOg','Base Neuquén','Neuquén base','div',' class="k"')}<div class="n">Lautaro Juaneda</div><a href="mailto:lautaro@nortegeolog.com">lautaro@nortegeolog.com</a><a href="tel:+5491121662209">+54 9 11 2166-2209</a></div>
<div class="ct mi">{W('w.cMin','Base Mendoza','Mendoza base','div',' class="k"')}<div class="n">Lucas Molina</div><a href="mailto:lucas.molina@nortegeolog.com">lucas.molina@nortegeolog.com</a><a href="tel:+5492616837381">+54 9 261 683-7381</a></div>
</div></section>
</main>
<footer><div class="w">
<nav class="fl" aria-label="Contacto y redes"><a href="mailto:info@nortegeolog.com" data-ct="mail">info@nortegeolog.com</a><a href="https://www.linkedin.com/company/nortegeolog" data-ct="linkedin" target="_blank" rel="noopener">LinkedIn</a><a href="https://www.instagram.com/nortegeolog/" data-ct="instagram" target="_blank" rel="noopener">Instagram</a><a href="https://docs.google.com/forms/d/e/1FAIpQLSfPAPsbl0R8DUSbSixyL4jSybDURtO_lVMGLEicfAdAswkfVA/viewform" data-ct="escuchamos" target="_blank" rel="noopener">{I('ui91')}</a></nav>
<div class="fl">{I('ui92')}<a href="http://qr.afip.gob.ar/?qr=rtEJd09W7rceUFa7V7hbRA,," target="_blank" rel="noopener">{I('ui93')}</a><a href="https://www.nortegeolog.com/interno" data-ct="interno" target="_blank" rel="noopener">{I('ui94')}</a></div>
</div></footer>
<div class="bb" id="bb"><button type="button" id="cot"><span id="bbn">1 servicio</span>{W('w.bar1','Cotizar','Get a quote')}</button></div>
<dialog id="dlg" aria-labelledby="dlgT"><div class="dh">{K('cotizar.titulo1','h2',' id="dlgT"')}<button class="x" type="button" id="dx" aria-label="Cerrar">×</button></div>
<div class="db" id="s1"><div id="indSel" hidden><span class="ind sel" id="indN"></span></div>
<div class="chips" id="svcOpts"></div>
<p class="to">{W('w.cotTo','Lo recibe:','Goes to:')} <b id="toN"></b></p>
<div class="f">
<label class="wide"><span data-i="ui66">{I0['ui66']}</span><input id="pozo" autocomplete="off"></label>
<label class="wide" id="insL" hidden>{K('cotizar.lab_ins')}<input id="ins"></label>
<label><span data-i="ui67">{I0['ui67']}</span><input id="zona"></label>
<label data-need="prof"><span data-i="ui68">{I0['ui68']}</span><input id="prof" inputmode="numeric"></label>
<label class="og" data-need="idc">{K('cotizar.lab_id')}<input id="idc" inputmode="decimal"></label>
<label data-need="temp">{K('cotizar.lab_temp')}<input id="temp" inputmode="numeric"></label>
<label data-need="q" class="og">{W('w.fQ','Caudal estimado (m³/d)','Estimated rate (m³/d)')}<input id="q" inputmode="decimal"></label>
<label><span data-i="ui69">{I0['ui69']}</span><input id="fecha" type="date"></label>
<label class="wide"><span data-i="ui70">{I0['ui70']}</span><textarea id="com" rows="3"></textarea></label>
<label class="req"><span data-i="ui74">{I0['ui74']}</span><input id="nom" autocomplete="name"></label>
<label class="req"><span data-i="ui75">{I0['ui75']}</span><input id="emp" autocomplete="organization"></label>
<label><span data-i="ui316">{I0['ui316']}</span><input id="mail" type="email" autocomplete="email"></label>
<label class="wide"><span data-i="ui317">{I0['ui317']}</span><span class="telw"><select id="cc" aria-label="Código de país"><option value="+54">+54 Argentina</option><option value="+56">+56 Chile</option><option value="+591">+591 Bolivia</option><option value="+595">+595 Paraguay</option><option value="+598">+598 Uruguay</option><option value="+55">+55 Brasil</option><option value="+51">+51 Perú</option><option value="+57">+57 Colombia</option><option value="+593">+593 Ecuador</option><option value="+52">+52 México</option><option value="+1">+1 EE.UU. / Canadá</option><option value="+34">+34 España</option></select><input id="tel" type="tel" autocomplete="tel-national"></span></label>
</div>
<div class="acts"><a id="wa" href="#" target="_blank" rel="noopener">{I('ui81')}</a><a id="send" href="#">{W('w.bMail','Enviar por correo','Send by email')}</a></div>
{I('ui83','p',' class="to"')}
</div></dialog>
<script>{tracker}</script>
<script>{lgy}</script>
<script>{{const EN=__ENJ__;const P_ILT={json.dumps(P_ILT)};
{JS}}}</script>
</body>
</html>'''
used_k=set(re.findall(r'data-k="([^"]+)"',page));used_i=set(re.findall(r'data-i="([^"]+)"',page))
ENJ=json.dumps({'k':{k:v for k,v in ENk.items() if k in used_k},'ui':{k:v for k,v in ENu.items() if k in used_i}},ensure_ascii=False)
page=page.replace('__ENJ__',ENJ)
open('/home/claude/nueva/index.html','w').write(page)
json.dump(NEW,open('/home/claude/nueva/nuevas_claves.json','w'),ensure_ascii=False,indent=0)
print(len(page),'claves nuevas',len(NEW))
