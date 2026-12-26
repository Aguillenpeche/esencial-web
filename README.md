# Godworker

Guías de uso de Misal Romano, Sagrada Biblia, Libro de oraciones, Oración mental y Misas Cerca.

El directorio [esencial web](esencial%20web/) contiene el código de la web, los textos editables y las capturas. La generación escribe las páginas en [dist](esencial%20web/dist/).

Para abrir la web en tu equipo, ejecuta desde la raíz de este repositorio con Python 3 instalado

```sh
cd "esencial web"
python3 generar.py
python3 comprobar.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Entra en [la portada local](http://127.0.0.1:8000/). Para actualizar los contenidos, sigue las [instrucciones de generación](esencial%20web/README.md).
