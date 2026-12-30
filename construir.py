"""Genera sitio/ a partir de perfil.md y proyectos/*/info.md.  Uso: python3 construir.py"""
import glob, html, os, shutil
def leer(f):
    return {k.strip(): v.strip() for k, v in (l.split(':', 1) for l in open(f, encoding='utf-8') if ':' in l)}
e = html.escape
p = leer('perfil.md')
shutil.rmtree('sitio', ignore_errors=True); os.makedirs('sitio/img'); shutil.copy('giro.webp', 'sitio/img/giro.webp')

def botones(a):
    return ''.join(f'<a class="btn {c}" href="{e(a[k])}" target="_blank" rel="noopener">{t}</a>'
                   for k, t, c in (('enlace', 'Abrir la aplicación', 'lleno'), ('codigo', 'Ver en GitHub', '')) if a.get(k))
def chips(a):
    return '<ul class="chips">' + ''.join(f'<li>{e(x.strip())}</li>' for x in a['tecnologias'].split(',')) + '</ul>'

grandes, chicas, moviles = '', '', ''
for carpeta in sorted(glob.glob('proyectos/*/')):
    a = leer(carpeta + 'info.md'); n = os.path.basename(carpeta[:-1])
    estilo = f'--f:{a.get("fondo","#fff")};--t:{a.get("texto","#0E1726")};--a:{a.get("acento","#1D5FE0")}'
    if a.get('formato') != 'destacada':
        mini = f'<article class="mini" style="{estilo}"><h3>{e(a["nombre"])}</h3><p class="lema">{e(a["lema"])}</p><p>{e(a["que"])}</p>{chips(a)}{botones(a)}</article>'
        if a['tipo'] == 'android': moviles += mini
        else: chicas += mini
        continue
    fotos = []
    for f in sorted(glob.glob(carpeta + 'capturas/*.png')):
        d = f'img/{n}-{os.path.basename(f)}'; shutil.copy(f, 'sitio/' + d); fotos.append(d)
    movil = a['tipo'] == 'web'
    vis = ''.join(f'<img class="{"movil" if movil else "pantalla"}" src="{d}" alt="Pantalla de {e(a["nombre"])}" loading="lazy">' for d in fotos)
    arq = ''.join(f'<li>{e(x.strip())}</li>' for x in a.get('arquitectura', '').split('>') if x.strip())
    arq = f'<details><summary>Cómo está construida</summary><ol class="arq">{arq}</ol></details>' if arq else ''
    aporte = f'<p class="aporte"><b>Mi trabajo.</b> {e(a["aporte"])}</p>' if a.get('aporte') else ''
    grandes += f'''<section class="banda {'lado' if movil else 'apilada'}" style="{estilo}"><div class="caja">
<div class="info"><h3>{e(a['nombre'])}</h3><p class="lema">{e(a['lema'])}</p><p>{e(a['que'])}</p>{aporte}{chips(a)}{arq}<p>{botones(a)}</p></div>
<div class="vis">{vis}</div></div></section>'''

hab = ''
for g in p['habilidades'].split('|'):
    k, v = g.split('=', 1)
    hab += f'<div class="fila"><h3>{e(k.strip())}</h3><p>{e(v.strip())}</p></div>'

css = '''*{box-sizing:border-box;margin:0}html{scroll-behavior:smooth}
body{font:17px/1.6 Figtree,system-ui,sans-serif;background:#eef2f8;color:#0e1726}
h1,h2,h3,.marca{font-family:'Bricolage Grotesque',system-ui,sans-serif;line-height:1.05;letter-spacing:-.02em}
a{color:inherit}:focus-visible{outline:3px solid #38bdf8;outline-offset:3px}
.caja{max-width:1140px;margin:auto;padding:0 24px}
.portada{background:#15263f;color:#fff}
.portada nav{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;padding-top:22px}.marca{font-size:20px;font-weight:700;text-decoration:none}nav span a{margin-left:22px;text-decoration:none;font-size:15px;color:#c3d1ea}nav span a:first-child{margin:0}
.hero{display:grid;grid-template-columns:1.1fr 1fr;align-items:center;gap:20px;min-height:600px;padding-top:30px;padding-bottom:50px}
h1{font-size:clamp(38px,4.6vw,58px);font-weight:800}.rol{color:#c3d1ea;margin:22px 0 28px;max-width:44ch}
.btn{display:inline-block;padding:11px 20px;margin:0 10px 10px 0;border:1.5px solid currentColor;border-radius:8px;text-decoration:none;font-weight:600;font-size:15px}.btn:hover{filter:brightness(1.15);text-decoration:underline}
.portada .lleno{background:#38bdf8;border-color:#38bdf8;color:#08121f}
#giro{width:100%;aspect-ratio:504/258;background:url(img/giro.webp) 0 0/600% 600%;cursor:grab;touch-action:pan-y;}#giro:active{cursor:grabbing}
.pie{text-align:center;font-size:14px;color:#9fb2d4;position:relative}
h2{font-size:clamp(30px,4vw,44px);padding-top:70px;padding-bottom:30px}
.banda{background:var(--f);color:var(--t);padding:72px 0}
.lado .caja{display:grid;grid-template-columns:1.2fr 1fr;gap:50px;align-items:center}
.banda h3{font-size:clamp(34px,4.6vw,56px);font-weight:800}.lema{font-size:21px;margin:10px 0 16px;font-weight:600;line-height:1.35}.info>p{max-width:62ch}.aporte{margin-top:14px}
.chips{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:8px;margin:20px 0}.chips li{font-size:13px;font-weight:600;border-radius:6px;padding:3px 10px;background:color-mix(in srgb,var(--t) 10%,transparent)}
.banda .lleno{background:var(--a);border-color:var(--a);color:#0c0b10}
.movil{display:block;width:min(100%,290px);margin:auto;border-radius:34px;border:8px solid #000;box-shadow:0 30px 70px -20px var(--a)}
.apilada .vis{display:grid;grid-template-columns:1.25fr 1fr;gap:20px;align-items:start;margin-top:30px}.pantalla{width:100%;border-radius:10px;border:1px solid #d5dcea;box-shadow:0 24px 50px -28px #15263f}
details{margin:0 0 22px}summary{cursor:pointer;font-weight:600;color:var(--a)}
.arq{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:6px;margin-top:14px;counter-reset:c}.arq li{counter-increment:c;background:#0e1726;color:#fff;padding:10px 16px;border-radius:8px;font-size:14px}.arq li::before{content:counter(c) ". ";color:#38bdf8;font-weight:700}
.tres{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:18px}.mini{background:var(--f);color:var(--t);border-radius:18px;padding:30px}.mini h3{font-size:30px}.mini .lema{font-size:17px}.mini .btn{margin-top:4px}
.fila{display:grid;grid-template-columns:260px 1fr;gap:20px;padding:20px 0;border-top:2px solid #cfd8ea}.fila h3{font-size:22px}
footer{background:#15263f;color:#fff;margin-top:80px;padding:10px 0 70px}footer h2{padding-bottom:10px;max-width:18ch}footer p{margin-bottom:24px;color:#c3d1ea}footer .lleno{background:#38bdf8;border-color:#38bdf8;color:#08121f}
@media(max-width:820px){.hero,.lado .caja,.apilada .vis,.fila{grid-template-columns:1fr}.hero{min-height:0}.fila{gap:4px}.banda{padding:52px 0}}'''

js = '''const g=document.getElementById('giro');let f=0,x=null,auto=null;
const pinta=n=>{f=(n%36+36)%36;g.style.backgroundPosition=(f%6)*20+'% '+Math.floor(f/6)*20+'%'};
const para=()=>{clearInterval(auto);auto=null};
if(!matchMedia('(prefers-reduced-motion:reduce)').matches){let k=0;auto=setInterval(()=>{pinta(f+1);if(++k>=36)para()},90)}
g.onpointerdown=v=>{para();x=v.clientX;g.setPointerCapture(v.pointerId)};
g.onpointermove=v=>{if(x===null)return;const d=Math.trunc((v.clientX-x)/12);if(d){pinta(f+d);x=v.clientX}};
g.onpointerup=g.onpointercancel=()=>x=null;
g.onkeydown=v=>{const d={ArrowLeft:-1,ArrowRight:1}[v.key];if(d){para();pinta(f+d)}};'''

open('sitio/index.html', 'w', encoding='utf-8').write(f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(p['nombre'])}</title><meta name="claude:search" content="Portafolio de software con un carro 3D que se gira arrastrando, proyectos con pantallas, habilidades y contacto."><meta name="description" content="{e(p['titulo'])}">
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=Figtree:wght@400;600;700&display=swap" rel="stylesheet"><style>{css}</style></head><body>
<header class="portada"><nav class="caja"><a class="marca" href="#">{e(p['nombre'])}</a><span><a href="#proyectos">Proyectos</a><a href="#habilidades">Habilidades</a><a href="#contacto">Contacto</a></span></nav>
<div class="caja hero"><div><h1>{e(p['titulo'])}</h1><p class="rol">{e(p['rol'])}</p><a class="btn lleno" href="#proyectos">Ver mis proyectos</a><a class="btn" href="{e(p['linkedin'])}" target="_blank" rel="noopener">Mi LinkedIn</a></div>
<div><div id="giro" tabindex="0" role="img" aria-label="Carro en 3D con dos daños marcados; arrastra o usa las flechas para girarlo"></div><p class="pie">Arrástralo. Es el visor de daños que programé para Quality 323.</p></div></div></header>
<main><div id="proyectos" class="caja"><h2>Proyectos</h2></div>{grandes}
<div class="caja"><h2>Aplicaciones Android</h2><div class="tres">{moviles}</div></div>
<div class="caja"><h2>Aplicaciones de escritorio</h2><div class="tres">{chicas}</div></div>
<div id="habilidades" class="caja"><h2>Con qué trabajo</h2>{hab}</div></main>
<footer id="contacto"><div class="caja"><h2>¿Buscas a alguien que lleve una idea hasta la pantalla?</h2><p>{e(p['correo'])}</p><a class="btn lleno" href="mailto:{e(p['correo'])}">Escríbeme</a><a class="btn" href="{e(p['linkedin'])}" target="_blank" rel="noopener">LinkedIn</a><a class="btn" href="{e(p['github'])}" target="_blank" rel="noopener">GitHub</a></div></footer>
<script>{js}</script></body></html>''')
