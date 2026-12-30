"""Genera hoja-de-vida.pdf.  Uso: python3 cv.py"""
import os
from playwright.sync_api import sync_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ff=''.join(f"@font-face{{font-family:M;font-weight:{w};src:url(fuentes/manrope-latin-{w}-normal.woff2)}}" for w in (400,500,700,800))
def a(u,t): return f'<a href="{u}">{t}</a>'
def h(t,sub,f,puntos):
    return f'<div class="j"><div class="l"><b>{t}</b><span>{f}</span></div>'+(f'<div class="s">{sub}</div>' if sub else '')+'<ul>'+''.join(f'<li>{p}</li>' for p in puntos)+'</ul></div>'
html=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Hoja de vida, Roby Anderson Pérez Hoyos</title><style>{ff}
@page{{size:A4;margin:11mm 15mm}}*{{margin:0;padding:0;box-sizing:border-box}}
body{{font:9.6pt/1.42 M,sans-serif;color:#2b3138}}a{{color:#0b6e87;text-decoration:none}}
header{{display:flex;justify-content:space-between;gap:8mm;align-items:center;padding-bottom:4mm;border-bottom:2px solid #0b6e87}}
h1{{font-size:21pt;font-weight:800;color:#10151b;line-height:1.15}}.rol{{font-size:11.5pt;color:#0b6e87;font-weight:700;margin:1mm 0 2mm}}
header img{{width:29mm;height:35mm;object-fit:cover;border-radius:2mm}}
h2{{font-size:11pt;font-weight:800;color:#10151b;border-bottom:1px solid #cfd6dc;padding-bottom:1mm;margin:4mm 0 2mm}}
.j{{margin-bottom:2.2mm}}.l{{display:flex;justify-content:space-between;gap:4mm}}.l b{{color:#10151b}}.l span{{color:#66707a;white-space:nowrap}}.s{{color:#66707a}}
ul{{padding-left:4.5mm}}li{{margin-top:.4mm}}
.k{{display:grid;grid-template-columns:36mm 1fr;row-gap:.8mm}}.k b{{color:#10151b}}
</style></head><body>
<header><div><h1>Roby Anderson Pérez Hoyos</h1><div class="rol">Desarrollador de software: web, escritorio y Android</div>
<div>Popayán, Colombia · {a('mailto:robyhoyos@gmail.com','robyhoyos@gmail.com')} · {a('https://wa.me/573136615014','Escribir por WhatsApp')}</div>
<div>Portafolio: <b>{a('https://web-anderson.onrender.com','web-anderson.onrender.com')}</b></div>
<div>{a('https://www.linkedin.com/in/roby-hoyos-95b7b6445/','linkedin.com/in/roby-hoyos-95b7b6445')} · {a('https://github.com/robyhoyos','github.com/robyhoyos')}</div></div><img src="foto-cv.jpg" alt="Foto"></header>
<h2>Perfil</h2><p>Desarrollador de software, por graduarse de Ingeniería de Sistemas en la Universidad del Cauca. Llevo un producto completo desde la necesidad del usuario hasta el despliegue: modelo de datos, interfaz, pruebas y publicación. He creado sistemas para negocios y una aplicación para una comunidad cristiana.</p>
<h2>Habilidades técnicas</h2><div class="k"><b>Interfaz</b><span>React, Next.js, TypeScript, JavaScript, Angular, Astro, Tailwind CSS</span><b>Servidor y datos</b><span>Node.js, Spring Boot, PostgreSQL (Supabase), SQLite, Prisma</span><b>Escritorio y móvil</b><span>Electron, Android con Kotlin y Jetpack Compose, PWA</span><b>Herramientas</b><span>Git, GitHub Actions, Docker, Vitest, Render, Scrum, IA aplicada al desarrollo</span></div>
<h2>Experiencia</h2>
{h('Desarrollador de software independiente','','feb. 2026 a la fecha',['Desarrollo sistemas de escritorio con Electron para taller automotriz, hotel, fotografía y facturación.','Construyo aplicaciones web y Android, con base de datos, control de acceso y despliegue.'])}
{h('Analista desarrollador front-end','Lubryrepuestos, Popayán','ene. 2022 a jun. 2023',['Interfaces y componentes reutilizables para las aplicaciones de contabilidad y administración.'])}
{h('Desarrollador de software','JESA Software, Popayán','sep. 2019 a may. 2020',['Soluciones a medida y asesoría técnica.'])}
{h('Tutor y docente','','2019 a 2021',['Matemáticas y programación en la Universidad del Cauca; sistemas en el Colegio Liceo Cervantes.'])}
<h2>Proyectos destacados</h2>
{h('Quality 323, gestión de taller','','Electron, React, SQLite',['Órdenes con visor 3D de daños, inventario, caja, nómina y reportes. Funciona sin internet. Hecho en equipo de dos.'])}
{h('Valientes de David, comunidad cristiana','',a('https://valientes-de-david.onrender.com','Ver aplicación'),['Muros por generación, mensajes y reuniones con asistencia. Las cuentas de menores las verifica un líder.'])}
{h('Ransound, reproductor de música','',a('https://ransound.onrender.com','Ver aplicación'),['Sin anuncios ni internet, con letras, en web y Android. Acceso solo para cuentas aprobadas.'])}
<h2>Formación</h2>
<div class="l"><span style="color:inherit;white-space:normal"><b>Ingeniería de Sistemas</b>, Universidad del Cauca</span><span>2018, por graduarme</span></div>
<div class="l"><span style="color:inherit;white-space:normal"><b>Bachiller técnico, diploma en Electricidad</b>, I.E. Francisco de Paula Santander, El Tambo</span><span>2008</span></div>
<h2>Publicación, cursos e idiomas</h2><p>Coautor de un artículo derivado del trabajo de grado (JIISIC 2026). Scrum, Apache Kafka y XI Congreso Colombiano de Computación. Español nativo, inglés B1.</p>
</body></html>'''
open('_cv.html','w',encoding='utf-8').write(html)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.goto('file://'+os.path.abspath('_cv.html'),wait_until='networkidle');g.evaluate('document.fonts.ready')
    g.pdf(path='hoja-de-vida.pdf',prefer_css_page_size=True,print_background=True);b.close()
os.remove('_cv.html')
