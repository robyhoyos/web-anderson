"""Genera sitio/ a partir de proyectos/*/ (info.md y acceso.html).  Uso: python3 construir.py"""
import glob, os, random, shutil
shutil.rmtree('sitio', ignore_errors=True); os.makedirs('sitio/img')
shutil.copy('proyectos/02-quality/capturas/1-visor-3d.png', 'sitio/img/quality.png')
shutil.copy('proyectos/02-quality/capturas/2-tablero.png', 'sitio/img/tablero.png')
if os.path.exists('foto.jpg'): shutil.copy('foto.jpg', 'sitio/img/foto.jpg')
random.seed(7)
def ondas():
    o=[]
    for i in range(90):
        t=i/90; c=random.choice(['#00c2de','#00c2de','#1668ff','#7be7f5','#c9a04e'])
        y=620-t*230+random.uniform(-14,14)
        d=f'M-40 {y+150:.0f} C 560 {y+40:.0f}, {700+t*120:.0f} {420-t*330:.0f}, 1300 {260-t*330:.0f}'
        dash='' if i%3 else f' stroke-dasharray="{random.randint(2,30)} {random.randint(8,40)}"'
        o.append(f'<path d="{d}" stroke="{c}" stroke-width="{random.choice([.6,.8,1.2,2])}" opacity="{random.uniform(.15,.75):.2f}"{dash}/>')
    return '<svg class="ondas" viewBox="0 0 1200 600" preserveAspectRatio="xMaxYMid slice" fill="none" aria-hidden="true">'+''.join(o)+'</svg>'
FONTS=''.join(f'<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/{f}">' for f in ['open-sans@5/400.css','open-sans@5/600.css','saira-semi-condensed@5/700.css'])
CSS='''*{box-sizing:border-box;margin:0;padding:0}
body{background:#000;color:#d0d3d6;font:16px/1.6 'Open Sans','Segoe UI',sans-serif}
.w{max-width:1120px;margin:auto;padding:0 28px}
nav{border-bottom:1px solid #222;background:#000}nav .w{display:flex;align-items:center;gap:30px;height:64px}
nav b{color:#fff;font:700 24px 'Saira Semi Condensed','Arial Narrow',sans-serif;margin-right:14px}
nav a{color:#fff;text-decoration:none;font-size:15px;padding:19px 0 17px;border-bottom:3px solid transparent;white-space:nowrap}nav a.on{border-color:#00c2de}
h1,h2,h3{font-family:'Saira Semi Condensed','Arial Narrow',sans-serif;color:#fff;line-height:1.12}
h1 em{font-style:normal;color:#00c2de}
.hero{position:relative;overflow:hidden}.ondas{position:absolute;inset:0;width:100%;height:100%}
.hero .w{position:relative;min-height:460px;display:flex;align-items:center;justify-content:space-between;gap:30px;padding-top:40px;padding-bottom:40px}
h1{font-size:clamp(36px,5.4vw,60px);max-width:640px;margin-bottom:14px;text-shadow:0 2px 20px #000}
.hero p{max-width:520px;font-size:17px;text-shadow:0 1px 8px #000}
.foto{width:210px;height:210px;object-fit:cover;border-radius:50%;background:#111;border:2px solid #00c2de;display:flex;align-items:center;justify-content:center;flex:none}
.btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}
.b{display:inline-block;border:1px solid #00c2de;color:#fff;background:#000a;text-decoration:none;padding:11px 22px;font-weight:600;font-size:14px;cursor:pointer}
.b.p{background:#00c2de;color:#000}
section{padding:52px 0 0}.t{text-align:center;max-width:680px;margin:0 auto 30px}.t h2{font-size:38px;margin-bottom:8px}
.car{border:1px solid #2a2d30;border-radius:12px;overflow:hidden;background:#101214}
.slide{display:none}.slide.on{display:block}
.slide img{display:block;width:100%;height:500px;object-fit:cover;object-position:center 85%;background:#000}
.slide div{padding:18px 24px}.slide h3{font-size:22px}a.l{color:#00c2de;text-decoration:none;font-weight:600}
.dots{display:flex;justify-content:center;gap:10px;padding:18px}.dots button{width:36px;height:6px;border:0;border-radius:3px;background:#555;cursor:pointer}.dots button.on{background:#00c2de}
.g{display:grid;gap:16px}.g2{grid-template-columns:repeat(2,minmax(0,1fr))}.g3{grid-template-columns:repeat(3,minmax(0,1fr))}.g4{grid-template-columns:repeat(4,minmax(0,1fr))}
.c{background:#16181a;padding:24px}.c h3{font-size:20px;margin-bottom:8px}.c p{font-size:15px}.f{color:#00c2de;font-size:13px;margin:4px 0 8px}
.app{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:40px;background:#16181a;padding:36px;margin-bottom:16px}
.app h2{font-size:32px;margin-bottom:8px}.app h3{font-size:20px;margin:18px 0 8px}.app h3:first-child{margin-top:0}.app ul,.app ol{padding-left:20px}
footer{border-top:1px solid #222;margin-top:60px;padding:26px 0;text-align:center}
@media(max-width:800px){.g2,.g3,.g4,.app{grid-template-columns:minmax(0,1fr)}.hero .w{flex-direction:column-reverse;align-items:flex-start;justify-content:flex-end}.foto{width:130px;height:130px}.slide img{height:240px}nav .w{gap:18px}nav b{display:none}.app{padding:22px}}
@media print{body,.c{background:#fff;color:#222}h1,h2,h3,h1 em{color:#000;text-shadow:none}.hero p{text-shadow:none}.hero .w{min-height:0}.c{border:1px solid #ccc;break-inside:avoid}section{padding-top:20px}nav,.btns,.ondas,.destacados,footer .btns{display:none}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}}'''
WA='https://wa.me/573136615014'
def page(title,body,on):
    a,b=('on','') if on==0 else ('','on')
    return f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>{FONTS}<style>{CSS}</style></head><body><nav><div class="w"><b>Roby Pérez</b><a class="{a}" href="index.html">Hoja de vida</a><a class="{b}" href="apps.html">Mis aplicaciones</a></div></nav>{body}<footer><div class="btns" style="justify-content:center;margin:0"><a class="b p" href="{WA}">Escribir por WhatsApp</a><a class="b" href="mailto:robyhoyos@gmail.com">robyhoyos@gmail.com</a><a class="b" href="https://www.linkedin.com/in/roby-hoyos-95b7b6445/">LinkedIn</a><a class="b" href="https://github.com/robyhoyos">GitHub</a></div></footer></body></html>'
def card(t,x,s=''): return f'<div class="c"><h3>{t}</h3>'+(f'<div class="f">{s}</div>' if s else '')+f'<p>{x}</p></div>'
def sec(t,sub,inner,cls=''): return f'<section class="{cls}"><div class="w"><div class="t"><h2>{t}</h2>'+(f'<p>{sub}</p>' if sub else '')+f'</div>{inner}</div></section>'
slides=[('quality','Quality 323','Sistema de gestión para un taller de latonería y pintura, con visor 3D.'),('tablero','Tablero del taller','Órdenes, inventario, caja y nómina en un solo lugar.')]
car='<div class="car">'+''.join(f'<div class="slide{" on" if i==0 else ""}"><img src="img/{f}.png" alt="Captura de {t}"><div><h3>{t}</h3><p>{x}</p></div></div>' for i,(f,t,x) in enumerate(slides))+'<div class="dots">'+''.join(f'<button class="{"on" if i==0 else ""}" aria-label="Imagen {i+1}" onclick="ir({i})"></button>' for i in range(len(slides)))+'''</div></div><script>let n=0;const s=document.querySelectorAll('.slide'),d=document.querySelectorAll('.dots button');function ir(i){n=i;s.forEach((e,k)=>e.classList.toggle('on',k===i));d.forEach((e,k)=>e.classList.toggle('on',k===i))}if(!matchMedia('(prefers-reduced-motion: reduce)').matches)setInterval(()=>ir((n+1)%s.length),5000)</script>'''
def hero(h,p,btns,extra=''): return f'<header class="hero">{ondas()}<div class="w"><div><h1>{h}</h1><p>{p}</p><div class="btns">{btns}</div></div>{extra}</div></header>'
cv=hero('Roby Anderson Pérez Hoyos, <em>desarrollador de software</em>','Construyo aplicaciones web, de escritorio y Android, desde la base de datos hasta el despliegue. Popayán, Colombia. Disponible para trabajar.',f'<a class="b p" href="{WA}">Escribirme</a><a class="b" href="apps.html">Ver mis aplicaciones</a><a class="b" href="#" onclick="print();return false">Guardar hoja de vida en PDF</a>',('<img class="foto" src="img/foto.jpg" alt="Foto de Roby Anderson Pérez Hoyos">' if os.path.exists('foto.jpg') else ''))
cv+=sec('Destacado','',car,'destacados')
cv+=sec('Experiencia','',  '<div class="g g2">'+card('Desarrollador independiente','Diseño, programo y publico aplicaciones de escritorio, web y Android con React, Electron, Next.js, Kotlin y PostgreSQL.','Febrero 2026 a la fecha')+card('Front-end en Lubryrepuestos','Interfaces y componentes para las aplicaciones de contabilidad y administración de la empresa.','Enero 2022 a junio 2023')+card('Desarrollador en JESA Software','Construcción y mantenimiento de soluciones a medida y asesoría técnica.','Septiembre 2019 a mayo 2020')+card('Tutor y docente','Tutorías de matemáticas y programación en la Universidad del Cauca; docencia de sistemas en el Colegio Liceo Cervantes.','2019 a 2021')+'</div>')
def leer(f): return {k.strip():v.strip() for k,v in (l.split(':',1) for l in open(f,encoding='utf-8') if ':' in l)}
apps_info=[leer(f) for f in sorted(glob.glob('proyectos/*/info.md'))]
cv+=sec('Proyectos','','<div class="g g4">'+''.join(card(p['nombre'],p['lema'],', '.join((['Android'] if p.get('tipo')=='android' else [])+p['tecnologias'].split(', ')[:3])+(' y app Android' if p['nombre']=='Ransound' else '')) for p in apps_info)+'</div>')
cv+=sec('Habilidades','','<div class="g g4">'+card('Interfaz','React, Next.js, TypeScript, Angular, Astro')+card('Servidor y datos','Node.js, Spring Boot, PostgreSQL, Supabase, SQLite')+card('Escritorio y móvil','Electron, Kotlin, Android')+card('Herramientas','Git, GitHub, Docker, Scrum, IA aplicada')+'</div>')
cv+=sec('Formación','','<div class="g g3">'+card('Ingeniería de Sistemas','Universidad del Cauca','2018 a la fecha, por graduarme')+card('Bachiller técnico','Con diploma en Electricidad. I.E. Francisco de Paula Santander, El Tambo, Cauca.','2008')+card('Publicación y cursos','Coautor de un artículo de la tesis (JIISIC 2026). Scrum, Apache Kafka y XI Congreso Colombiano de Computación.')+card('Idiomas','Español nativo. Inglés B1, intermedio.')+'</div>').replace('g g3','g g4')
apps=hero('Mis aplicaciones, <em>listas para usar</em>','Elige una, lee cómo se entra y úsala desde el celular o el computador.',f'<a class="b p" href="{WA}">¿Problemas para entrar? Escríbeme</a>')
apps+='<section><div class="w">'+''.join(open(f,encoding='utf-8').read() for f in sorted(glob.glob('proyectos/*/acceso.html')))+'</div></section>'
open('sitio/index.html','w',encoding='utf-8').write(page('Roby Anderson Pérez Hoyos',cv,0))
open('sitio/apps.html','w',encoding='utf-8').write(page('Mis aplicaciones',apps,1))
