"""Verifica el mapa completo de páginas y la correspondencia de las capturas."""
import json, struct
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
from collections import Counter

from generar import ICONO_INICIO, LOGOTIPO

WEB=Path(__file__).parent/'dist'
APPS=json.loads((WEB.parent/'contenido.json').read_text(encoding="utf-8"))
class Chequeo(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.destinos=[]
        self.ref={}
        self.fotos=[]
        self.etiquetas=Counter()
        self.feed((WEB/path.strip('/')/'index.html').read_text(encoding='utf-8'))
        assert self.etiquetas['h1']==1 and self.etiquetas['main']==1, path
    def handle_starttag(self, tag, attrs):
        self.etiquetas[tag]+=1
        a=dict(attrs)
        if tag=='img':
            if urlparse(a['src']).path == LOGOTIPO:
                assert a['alt'] == '' and (a['width'], a['height']) == ('64', '64')
            else:
                self.fotos.append(a['src'])
                assert a['alt'] and a['width']=='585' and a['height']=='1266'
        if tag=='a':
            self.destinos.append(a['href'])
            if a.get('rel') in ('prev','next'):
                self.ref[a['rel']]=a['href']
        for k in ('href','src'):
            if k not in a:continue
            u=urlparse(a[k])
            if u.scheme=='https':
                assert u.hostname in (
                    'antonio-guillen-peche.github.io',
                    'support.apple.com',
                    'support.google.com',
                    'www.vatican.va',
                ), a[k]
            elif u.path:
                assert u.path.startswith('/') and '..' not in u.path
                obj=WEB/u.path.lstrip('/')
                assert (obj/'index.html' if obj.is_dir() else obj).is_file(),obj
            else:assert a[k]=='#contenido'
paginas={ '/','/guias/','/instalar/'}
fotos=set()
portada=Chequeo('/')
directorio=Chequeo('/guias/')
instalacion=Chequeo('/instalar/')
for slug, app in APPS.items():
    raiz=f'/{slug}/'
    paginas.add(raiz)
    ficha=Chequeo(raiz)
    for pagina in (portada,instalacion,ficha):
        assert app['url'] in pagina.destinos, app['url']
    assert raiz in portada.destinos and raiz in directorio.destinos
    pasos=[raiz]+[raiz+t['ruta']+'/' for t in app['apartados']]+[raiz]
    for i,t in enumerate(app['apartados'],1):
        p=pasos[i]
        paginas.add(p)
        assert p in ficha.destinos and p in directorio.destinos,p
        detalle=Chequeo(p)
        assert detalle.ref=={'prev':pasos[i-1],'next':pasos[i+1]},p
        assert app['url'] in detalle.destinos and raiz in detalle.destinos
        assert detalle.fotos==[f'/recursos/{slug}/{t["ruta"]}.png']
        foto=WEB/detalle.fotos[0].lstrip('/')
        assert struct.unpack('>II',foto.read_bytes()[16:24])==(585,1266)
        fotos.add(foto)
assert len(paginas)==len(list(WEB.rglob('*.html')))
icono_inicio=WEB/ICONO_INICIO
assert struct.unpack('>II',icono_inicio.read_bytes()[16:24])==(180,180)
assert fotos | {icono_inicio} == set(WEB.rglob('*.png'))
assert not any(f.is_symlink() for f in WEB.rglob('*'))
print(f'{len(paginas)} páginas, {len(fotos)} capturas, {len(APPS)} apps. Todos los destinos internos coinciden.')
