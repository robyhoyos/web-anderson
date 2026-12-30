"""Versión pública (web): genera hoja-de-vida.pdf. Hoja de vida de Roby Anderson Pérez Hoyos. Edita los datos y ejecuta:  python3 cv.py
Requiere playwright."""
import os, re, html
os.chdir(os.path.dirname(os.path.abspath(__file__)))
NOMBRE='Roby Anderson Pérez Hoyos'
CARGO='Full Stack Developer'
CONTACTO=[('Popayán, Colombia',''),('Escribir por WhatsApp','https://wa.me/573136615014'),('robyhoyos@gmail.com','mailto:robyhoyos@gmail.com')]
ENLACES=[('web-anderson.onrender.com','https://web-anderson.onrender.com'),('linkedin.com/in/roby-hoyos-95b7b6445','https://linkedin.com/in/roby-hoyos-95b7b6445'),('github.com/robyhoyos','https://github.com/robyhoyos')]
PERFIL=('Desarrollador Full Stack con más de 4 años de experiencia en desarrollo de software, con base sólida en frontend (React y Angular) '
 'y soluciones completas con TypeScript, Node.js y bases de datos relacionales. Llevo un producto desde el análisis de requerimientos hasta la puesta '
 'en producción: Quality 323, sistema de gestión para talleres automotrices con más de 50 usuarios. Diferencial en aplicaciones de escritorio (Electron) y Android (Kotlin).')
STACK=[('Stack principal','React, TypeScript, JavaScript, Next.js, Node.js, PostgreSQL, Supabase, SQLite'),
 ('Escritorio y móvil','Electron, Kotlin, Jetpack Compose, PWA'),
 ('Complementario','Angular, Astro, Tailwind CSS, Spring Boot, Prisma'),
 ('Entrega y calidad','Git, GitHub, GitHub Actions, Docker, Vitest, Render, Scrum, desarrollo asistido por IA')]
QUALITY=('Quality 323: sistema de gestión para talleres automotrices','Electron · React · SQLite · En producción, más de 50 usuarios · Equipo de 2 personas',[
 'Solución empresarial que integra órdenes de servicio, inventario, caja, nómina y reportes, y funciona sin conexión a internet.',
 'Visor 3D interactivo para identificar y seleccionar los daños de cada vehículo.',
 'Acceso a datos y autorización por rol aislados en el proceso principal (Node.js); la interfaz React solo presenta la información.',
 'SQLite con migraciones versionadas, bitácora de cambios, respaldos con verificación de integridad, reportes PDF y Excel y pruebas con Vitest.'])
EXPERIENCIA=[
 ('Desarrollador de Software Independiente','Soluciones para clientes','feb. 2026 – actualidad',[
  'Analizo necesidades de negocio y diseño soluciones para clientes de los sectores automotriz, hotelero, fotográfico y de facturación.',
  'Desarrollo frontend, backend y bases de datos para aplicaciones de escritorio, web y Android.',
  'Implemento módulos administrativos y operativos, y participo en las pruebas y los despliegues.']),
 ('Desarrollador Frontend','Proyecto Cuotas Partes, Universidad del Cauca','ene. 2025 – actualidad',['Desarrollo del frontend del proyecto con React.']),
 ('Desarrollador Frontend','Nexura International S.A.S.','jun. 2024 – nov. 2024',['Desarrollo frontend con Angular.']),
 ('Analista Desarrollador Frontend','Lubryrepuestos','ene. 2022 – jun. 2023',['Desarrollé el frontend de las aplicaciones de contabilidad y administración del sistema web.']),
 ('Desarrollador de Software','JESA Software','sep. 2019 – may. 2020',['Diseñé, construí y mantuve aplicaciones de software y brindé asesoría técnica.']),
 ('Tutor y Docente','Universidad del Cauca y Colegio Liceo Cervantes','2019 – 2021',['Tutorías de matemáticas y programación, y docencia de sistemas.'])]
PROYECTOS=[
 ('Valientes de David: aplicación para una comunidad cristiana','Next.js · TypeScript · Supabase','https://valientes-de-david.onrender.com',
  'Muros por generación, mensajes, reuniones y control de asistencia; un líder verifica las cuentas de menores.'),
 ('Ransound: reproductor de música web y Android','JavaScript · PWA · Android · Supabase','https://ransound.onrender.com',
  'Reproducción sin conexión, letras de canciones y acceso mediante cuentas aprobadas.')]
FORMACION=[('Ingeniería de Sistemas','Universidad del Cauca','2018 – actualidad · pendiente trabajo de grado'),
 ('Bachiller Técnico, especialidad en Electricidad','I.E. Politécnica Francisco de Paula Santander, El Tambo, Cauca','')]
PUBLICACION='Coautor de «Patrones de interacción humano–LLM en la Ingeniería de Requerimientos: control humano declarado frente a control evaluado», aceptado en JIISIC 2026.'
CURSOS=['CCNA: Introducción a las redes, Cisco Networking Academy, Universidad del Cauca (oct. 2026)','XI Congreso Colombiano de Computación (ciberseguridad y ciberdefensa)','Fundamentos de Scrum','Taller de Apache Kafka']
IDIOMAS='Español: nativo. Inglés: B1 (intermedio).'
PIE='Referencias disponibles a solicitud.'

def esc(t): return html.escape(t,quote=False)
def a(t,u): return f'<a href="{u}">{esc(t)}</a>' if u else esc(t)
def lista(p): return '<ul>'+''.join(f'<li>{esc(x)}</li>' for x in p)+'</ul>'
def cuerpo():
    h=f'<h2>Perfil profesional</h2><p>{esc(PERFIL)}</p><h2>Competencias técnicas</h2>'
    h+=''.join(f'<p class="k"><b>{k}:</b> {v}</p>' for k,v in STACK)
    t,m,p=QUALITY; h+=f'<h2>Proyecto principal</h2><div class="q"><h3>{esc(t)}</h3><p class="m">{m}</p>{lista(p)}</div>'
    h+='<h2>Experiencia profesional</h2>'+''.join(f'<div class="j"><h3>{c}</h3><p class="m">{e} <span>{f}</span></p>{lista(p)}</div>' for c,e,f,p in EXPERIENCIA)
    h+='<h2>Otros proyectos</h2>'+''.join(f'<div class="j"><h3>{esc(t)}</h3><p class="m">{tec} <span>{a("Ver aplicación",u)}</span></p><p>{esc(d)}</p></div>' for t,tec,u,d in PROYECTOS)
    h+='<h2>Formación</h2>'+''.join(f'<div class="j"><h3>{c}</h3><p class="m">{e} {f"<span>{f}</span>" if f else ""}</p></div>' for c,e,f in FORMACION)
    h+=f'<div class="j"><h2>Publicación</h2><p>{esc(PUBLICACION)}</p></div>'
    h+=f'<div class="j"><h2>Cursos</h2>{lista(CURSOS)}<h2>Idiomas</h2><p>{IDIOMAS}</p><p class="pie">{PIE}</p></div>'
    return h
FF=''.join(f"@font-face{{font-family:M;font-weight:{w};src:url(fuentes/manrope-latin-{w}-normal.woff2)}}" for w in (400,500,700,800))
BASE='''@page{size:A4;margin:14mm 16mm}*{margin:0;padding:0;box-sizing:border-box}
ul{padding-left:4.6mm}li{margin-top:.7mm}a{text-decoration:none}h3{font-size:10.8pt;break-after:avoid}h2{break-after:avoid}.j{break-inside:avoid;margin-bottom:3mm}'''
DISENO=FF+BASE+'''body{font:10.2pt/1.45 M,sans-serif;color:#2a2f36}a{color:#0e5a73}
header{display:flex;justify-content:space-between;align-items:center;gap:8mm;border-bottom:2.5px solid #0e5a73;padding-bottom:4.5mm}
h1{font-size:22pt;font-weight:800;color:#111820;line-height:1.15}.cargo{font-size:12.5pt;font-weight:700;color:#0e5a73;margin:.5mm 0 2.5mm}header p{font-size:9.6pt}
header img{width:30mm;height:36mm;object-fit:cover;border-radius:2mm}
h2{font-size:11.5pt;font-weight:800;color:#0e5a73;border-bottom:1px solid #d3dbe0;padding-bottom:1mm;margin:4.8mm 0 2.4mm}
h3{font-weight:800;color:#111820}.m{color:#5d6873;font-size:9.6pt}.m span{float:right}.k{margin-bottom:.8mm}.k b{color:#111820}
.q{background:#f2f6f8;border-left:3px solid #0e5a73;padding:3mm 4mm;break-inside:avoid}.pie{color:#5d6873;margin-top:4mm}'''
SIMPLE=BASE+'''body{font:10.5pt/1.42 Arial,Liberation Sans,sans-serif;color:#000}a{color:#000}h1{font-size:18pt}.cargo{font-size:12pt;font-weight:700}
h2{font-size:12pt;text-transform:none;border-bottom:1px solid #999;margin:4mm 0 2mm}h3{font-size:11pt}.m span::before{content:"| "}.q{break-inside:auto}'''
def pagina(css,foto):
    c=' · '.join(a(t,u) for t,u in CONTACTO); e=' · '.join(a(t,u) for t,u in ENLACES)
    img='<img src="foto-cv.jpg" alt="Foto de perfil">' if foto else ''
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{NOMBRE} - {CARGO}</title><style>{css}</style></head><body><header><div><h1>{NOMBRE}</h1><p class="cargo">{CARGO}</p><p>{c}</p><p>{e}</p></div>{img}</header>{cuerpo()}</body></html>'
base=NOMBRE.replace('é','e')+' - CV'
def pdfs():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page()
        for nombre,css,foto in (('hoja-de-vida.pdf',DISENO,True),):
            open('_t.html','w',encoding='utf-8').write(pagina(css,foto));g.goto('file://'+os.path.abspath('_t.html'),wait_until='networkidle');g.evaluate('document.fonts.ready')
            g.pdf(path=nombre,prefer_css_page_size=True,print_background=True,tagged=True,outline=True)
        b.close()
    os.remove('_t.html')
pdfs()
