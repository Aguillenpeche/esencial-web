# Godworker

Web estática de las guías de Godworker. El contenido en español y las rutas se editan en `contenido.json`. Cada captura se guarda en `dist/recursos/<aplicación>/<apartado>.png`. La fuente Manrope y los símbolos proceden de las aplicaciones.

Tras actualizar textos, estilos o interacciones, ejecuta `python3 generar.py` y `python3 comprobar.py`. El generador escribe cada página en su directorio y calcula las versiones de la hoja de estilos y del JavaScript. La web se sirve desde la raíz de `dist` con índices de directorio.

La navegación y los enlaces a las aplicaciones son HTML. El buscador filtra los textos localmente y nunca envía las consultas. JavaScript añade también la vista ampliada de capturas y la copia del enlace de cada guía o apartado.
