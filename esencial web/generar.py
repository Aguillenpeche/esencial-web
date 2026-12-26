"""Genera todas las páginas estáticas de Godworker. Requiere únicamente Python 3."""
import hashlib
import json
import re
from pathlib import Path
from html import escape as esc

BASE = Path(__file__).parent
WEB = BASE / 'dist'
APPS = json.loads((BASE / 'contenido.json').read_text(encoding="utf-8"))
MARCA = 'Godworker'
LOGOTIPO = '/recursos/godworker.svg'
ICONO_PESTANA = 'favicon.ico'
ICONO_INICIO = 'apple-touch-icon.png'
APPLE = 'https://support.apple.com/es-es/guide/iphone/iphea86e5236/ios'
GOOGLE = 'https://support.google.com/chrome/answer/9658361?hl=es&amp;co=GENIE.Platform%3DAndroid'
VATICANO = 'https://www.vatican.va/roman_curia/congregations/ccdds/documents/rc_con_ccdds_doc_20030317_ordinamento-messale_sp.html'

def icon(path, box='0 0 24 24', peso='1.85'):
    return f'<svg aria-hidden="true" viewBox="{box}" fill="none" stroke="currentColor" stroke-width="{peso}" stroke-linecap="round" stroke-linejoin="round"><path d="{path}"/></svg>'

MOVIL = icon('M8 2.5h8A2.5 2.5 0 0118.5 5v14a2.5 2.5 0 01-2.5 2.5H8A2.5 2.5 0 015.5 19V5A2.5 2.5 0 018 2.5zM11 18.3h2')
INDICE = icon('M8 6h13M8 12h13M8 18h13M3 6h.1M3 12h.1M3 18h.1',peso='2.2')
AMPLIAR = icon('M17 17l4 4M6.5 10.5h8M10.5 6.5v8M19 10.5a8.5 8.5 0 11-17 0 8.5 8.5 0 0117 0Z')
LUPA = icon('M16.5 16.5l4.8 4.8M18.5 10.5a8 8 0 11-16 0 8 8 0 0116 0Z')
CERRAR = icon('M5 5l14 14M19 5 5 19')
ENLACE = icon('M10 14a5 5 0 007.5.5l3-3a5 5 0 00-7-7L12 6M14 10a5 5 0 00-7.5-.5l-3 3a5 5 0 007 7L12 18')
PUNTO = '<span class="punto" aria-hidden="true">.</span>'
VISOR = f'''<dialog id="visor" aria-label="Captura ampliada"><form method="dialog"><button autofocus aria-label="Cerrar captura" title="Cerrar">{CERRAR}</button></form>
<div class="lienzo"></div></dialog>'''

def version(nombre):
    return hashlib.sha256((WEB / nombre).read_bytes()).hexdigest()[:10]

def simbolo(app):
    return '<span class="simbolo-app" aria-hidden="true">' + APPS[app]['simbolo'] + '</span>'

def abrir(app, texto='Abrir app', clase='boton'):
    return f'<a class="{clase}" href="{APPS[app]["url"]}" rel="noopener noreferrer" target="_blank" aria-label="{texto} · {APPS[app]["nombre"]} en otra pestaña">{texto}</a>'

def cabecera(app, tipo, logotipo):
    instalar = f'<a class="boton" href="/instalar/">{MOVIL}<span class="largo">Cómo instalar</span><span class="corto">Instalar</span></a>'
    guias = '<a class="ir-guias" href="/guias/">Guías<span class="largo"> de uso</span></a>'
    if tipo=='instalar':
        instalar = '<a href="/" class="boton">Inicio</a>'
    if tipo=='indice':
        guias = '<a class="ir-guias" href="/">Inicio</a>'
    return f'''<header class="cabecera">
<a href="/" class="marca" aria-label="{MARCA}, inicio" aria-describedby="lema-marca">
  <img src="{logotipo}" alt="" width="64" height="64">
  <span class="marca-texto">{MARCA}<small id="lema-marca" lang="en">Growing in Faith</small></span>
</a>
<nav aria-label="Principal">{guias}{abrir(app) if tipo=="tema" else instalar}</nav></header>'''

def pagina(ruta, titulo, descripcion, cuerpo, tipo, app=''):
    destino = WEB / ruta.strip('/') / 'index.html'
    destino.parent.mkdir(exist_ok=True,parents=True)
    visor = VISOR if tipo in ('tema','guia') else ''
    logotipo = f'{LOGOTIPO}?v={version(LOGOTIPO.lstrip("/"))}'
    destino.write_text(f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(titulo)} · {MARCA}</title>
<meta name="description" content="{esc(descripcion)}">
<meta name="theme-color" content="#ffffff">
<meta name="referrer" content="no-referrer">
<meta property="og:locale" content="es_ES">
<meta property="og:title" content="{esc(titulo)} · {MARCA}">
<meta property="og:description" content="{esc(descripcion)}">
<link rel="icon" href="/{ICONO_PESTANA}?v={version(ICONO_PESTANA)}" sizes="16x16 32x32 48x48" type="image/x-icon">
<link rel="icon" href="{logotipo}" type="image/svg+xml" sizes="any">
<link rel="apple-touch-icon" href="/{ICONO_INICIO}?v={version(ICONO_INICIO)}" sizes="180x180">
<link rel="preload" href="/recursos/manrope.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/esencial.css?v={version('esencial.css')}">
<script defer src="/esencial.js?v={version('esencial.js')}"></script>
</head>
<body class="{tipo} {app}">
<a class="saltar" href="#contenido">Ir al contenido</a>
<div class="marco">{cabecera(app,tipo,logotipo)}
{cuerpo}</div>
{visor}
</body>
</html>
''',encoding="utf-8")

def captura(app, tema, portada=False):
    ruta = f'/recursos/{app}/{tema["ruta"]}.png'
    alt = esc(APPS[app]['nombre']+' · '+tema['alternativa'])
    foto = f'<img class="pantalla" src="{ruta}" alt="{alt}" width="585" height="1266" decoding="async">'
    if portada:
        return f'<a class="muestra" tabindex="-1" aria-hidden="true" href="/{app}/">{foto}</a>'
    return f'''<figure><a class="ampliar" href="{ruta}" aria-label="Ampliar captura. {alt}">{foto}<span>{AMPLIAR} Ampliar captura</span></a></figure>'''

def copiar(texto):
    return f'<button type="button" class="copiar" hidden aria-label="Copiar enlace de {esc(texto)}" title="Copiar enlace">{ENLACE}<span>Copiar enlace</span></button>'

def filas(app, actual=None, buscar=False):
    contenido=[]
    for i, t in enumerate(APPS[app]['apartados'],1):
        aria = ' aria-current="page"' if t['ruta']==actual else ''
        extra=''
        if buscar:
            claves=[t['encabezado'], *[p for paso in t['pasos'] for p in paso], t['consejo']]
            extra=f' data-claves="{esc(" ".join(claves))}"'
        contenido.append(f'''<li{extra}><a href="/{app}/{t["ruta"]}/"{aria}><span class="num" aria-hidden="true">{i:02}</span><span>{esc(t['titulo'])}</span></a></li>''')
    return '<ol class="lista">'+'\n'.join(contenido)+'</ol>'

def inicio():
    resumen='Encuentra misa, sigue las lecturas y ten a mano la Biblia y tus oraciones.'
    bloques=[]
    for app, a in APPS.items():
        name=a['nombre']
        bloques.append(f'''<article class="producto {app}">
        {captura(app,a["apartados"][0],True)}
        <h2><a href="/{app}/">{name}</a></h2>
        <div class="acciones"><a class="enlace-guia" href="/{app}/" aria-label="Ver guía de {name}">Ver guía</a>
        <span class="divisor"></span>{abrir(app,'Abrir','enlace-abrir')}</div></article>''')
    pagina('/','Tiempo para Dios', resumen, f'''<main id="contenido">
    <div class="intro"><h1>Tiempo <span>para Dios{PUNTO}</span></h1><p>{resumen}</p></div>
    <div class="apps">{"".join(bloques)}</div></main>''','portada')

def indice():
    grupos=[]
    for app, a in APPS.items():
        grupos.append(f'''<section class="grupo {app}"><h2><a class="identidad" href="/{app}/">{simbolo(app)}<span>{a["nombre"]}<small>{len(a["apartados"])} apartados</small></span></a></h2>
        {filas(app,buscar=True)}</section>''')
    pagina('/guias/','Guías de uso',f'Busca una función o consulta las guías de {MARCA}.',f'''<main id="contenido">
    <div class="intro"><h1>Guías de uso{PUNTO}</h1>
    <div class="busqueda" role="search" hidden>{LUPA}<input id="buscar" type="search" autocomplete="off" autocapitalize="off" spellcheck="false"
    aria-label="Buscar en las guías" placeholder="Buscar en las guías" aria-controls="resultados">
    <button type="button" id="borrar" aria-label="Borrar búsqueda" hidden>{CERRAR}</button></div>
    <div class="estado" aria-live="polite" aria-atomic="true"></div></div>
    <div id="resultados" class="grupos">{"".join(grupos)}</div>
    <div id="vacio" hidden><h2>Sin resultados</h2><p>Prueba con «Rosario», «Aleluya» o «temporizador».</p>
    <button type="button" class="boton">Ver todos los apartados</button></div></main>''','indice')

def guia(app, a):
    nombre=a['nombre']
    pagina(f'/{app}/',f'{nombre} · Guía de uso',a['resumen'],f'''<main id="contenido" class="presentacion"><div>
    <h1 class="identidad">{simbolo(app)}<span>{nombre}</span></h1>
    <p class="resumen">{a['resumen']}</p>
    <div class="opciones">{abrir(app)}<a class="como" href="/{app}/instalar/">Cómo instalar</a>{copiar("la guía de "+nombre)}</div>
    <div class="titulo-indice"><h2>Guía de uso</h2></div>
    <nav aria-label="Apartados de {nombre}">{filas(app)}</nav>
    </div>{captura(app,a["apartados"][0])}</main>''','guia',app)

def tema(app, a, i):
    nombre=a['nombre']
    todos=a['apartados']
    t=todos[i]
    n=len(todos)
    sig=f'/{app}/{todos[i+1]["ruta"]}/' if i+1<n else f'/{app}/'
    ant=f'/{app}/{todos[i-1]["ruta"]}/' if i else f'/{app}/'
    posterior = esc(todos[i+1]["titulo"]) if i+1<n else "Volver al índice"
    pasos = []
    for subtitulo, texto in t['pasos']:
        parrafo=esc(texto)
        if app=='misal' and t['ruta']=='lecturas-salmo-y-aleluya':
            parrafo=parrafo.replace('En Cuaresma',f'En <a href="{VATICANO}" target="_blank" rel="noopener noreferrer" aria-label="Cuaresma, consulta la Ordenación General del Misal Romano">Cuaresma</a>')
        pasos.append(f'<section><h2>{esc(subtitulo)}</h2><p>{parrafo}</p></section>')
    enlace_instalar='<a href="/instalar/" class="mas-info">Ver los pasos para iPhone y Android</a>' if t["ruta"]=='instalar' else ''
    pagina(f'/{app}/{t["ruta"]}/', f'{t["titulo"]} · {nombre}',t['pasos'][0][1],f'''<div class="lectura">
    <nav class="lateral" aria-label="Apartados de {nombre}"><a class="identidad" href="/{app}/">{simbolo(app)}{nombre}</a>
    {filas(app,t["ruta"])}</nav>
    <main id="contenido"><div class="ruta"><a href="/{app}/" aria-label="Índice de {nombre}">{INDICE}<span class="largo">Índice</span><span class="corto">{nombre}</span></a>
    <span class="progreso">{i+1:02} / {n:02}</span>{copiar("este apartado")}</div>
    <h1>{esc(t['encabezado'])}</h1>
    <div class="pasos">{"".join(pasos)}</div>
    {captura(app,t)}
    <div class="nota"><p>{esc(t["consejo"])}</p>{enlace_instalar}</div>
    <nav class="pasar" aria-label="Recorrer guía"><a href="{ant}" rel="prev">{"Anterior" if i else "Índice"}</a>
    <a class="sigue" href="{sig}" rel="next"><span class="largo">{posterior}</span><span class="corto">{"Siguiente" if i+1<n else "Índice"}</span></a></nav></main></div>''','tema',app)

def instalar():
    links=''.join(f'<a href="{info["url"]}" target="_blank" rel="noopener noreferrer" class="identidad {app}">{simbolo(app)}{info["nombre"]}</a>' for app,info in APPS.items())
    guias=[
      ("iPhone","Apple",APPLE,["Abre la aplicación en Safari. Pulsa «Compartir». Si el botón está oculto, entra en el menú de página.","Elige «Añadir a pantalla de inicio». Si falta esa opción, busca «Editar acciones» al final de la lista.","Activa «Abrir como app web» si aparece y confirma con «Añadir»."]),
      ("Android","Google",GOOGLE,["Abre la aplicación en Chrome. Pulsa los tres puntos junto a la barra de direcciones.","Entra en «Instalar y crear acceso directo» y toca «Instalar». En algunas versiones aparece «Añadir a pantalla de inicio».","Confirma la instalación. Abre la aplicación desde su icono para comprobar que se ha añadido."])]
    os=[]
    for sistema,empresa,url,pasos in guias:
        lista=''.join(f'<li>{paso}</li>' for paso in pasos)
        os.append(f'<section><h2>{sistema}</h2><ol>{lista}</ol><a class="ayuda" href="{url}" target="_blank" rel="noopener noreferrer">Ayuda de {empresa}</a></section>')
    pagina('/instalar/','Cómo instalar las aplicaciones',f'Añade las apps de {MARCA} a la pantalla de inicio del iPhone o de un móvil Android.',f'''<main id="contenido">
    <div class="intro"><h1>Cada app, con su icono{PUNTO}</h1><p>Abre aquí la aplicación que quieras añadir al móvil y sigue los pasos de tu teléfono.</p></div>
    <nav class="elegir" aria-label="Abrir la aplicación que quieres instalar">{links}</nav>
    <div class="sistemas">{"".join(os)}</div></main>''','instalar')

if __name__ == '__main__':
    inicio()
    indice()
    instalar()
    for app, info in APPS.items():
        guia(app,info)
        for i in range(len(info['apartados'])):
            tema(app,info,i)
