"""Prepara los archivos estáticos para la dirección de GitHub Pages."""
import argparse
import re
import shutil
from pathlib import Path


RUTAS_HTML = re.compile(r"""(\s(?:href|src)\s*=\s*['"])/(?!/)""", re.IGNORECASE)
RUTAS_CSS = re.compile(r"""(url\(\s*['"]?)/(?!/)""", re.IGNORECASE)


def ajustar_rutas(archivo, patron, base):
    contenido = archivo.read_text(encoding="utf-8")
    actualizado = patron.sub(lambda ruta: f"{ruta[1]}{base}/", contenido)
    if actualizado != contenido:
        archivo.write_text(actualizado, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ruta_base")
    parser.add_argument("destino", type=Path)
    argumentos = parser.parse_args()
    base = argumentos.ruta_base.rstrip("/")
    if base and not re.fullmatch(r"(?:/[\w.-]+)+", base):
        parser.error("La ruta base debe ser una ruta web a partir de la raíz.")

    origen = Path(__file__).parent / "dist"
    shutil.copytree(origen, argumentos.destino)
    if base:
        for pagina in argumentos.destino.rglob("*.html"):
            ajustar_rutas(pagina, RUTAS_HTML, base)
        for estilos in argumentos.destino.rglob("*.css"):
            ajustar_rutas(estilos, RUTAS_CSS, base)


if __name__ == "__main__":
    main()
