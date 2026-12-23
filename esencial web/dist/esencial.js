'use strict';

// Las guías y sus enlaces funcionan incluso sin JavaScript.
const visor = document.getElementById('visor');
const ampliar = document.querySelector('.ampliar');
if (visor && ampliar && typeof visor.showModal === 'function') {
  const lienzo = visor.querySelector('.lienzo');
  const foto = ampliar.querySelector('img').cloneNode();
  lienzo.append(foto);
  ampliar.addEventListener('click', event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    visor.showModal();
    lienzo.scrollTop = 0;
  });
  visor.addEventListener('click', event => {
    if (event.target === visor || event.target === lienzo) visor.close();
  });
}

const copiar = document.querySelector('.copiar');
if (copiar && navigator.clipboard?.writeText) {
  const aviso = document.createElement('span');
  aviso.setAttribute('role','status');
  aviso.className = 'aviso';
  document.body.append(aviso);
  copiar.hidden = false;
  let tiempo;
  copiar.addEventListener('click', async () => {
    clearTimeout(tiempo);
    try {
      await navigator.clipboard.writeText(location.origin + location.pathname);
      aviso.textContent = 'Enlace copiado';
    } catch {
      aviso.textContent = 'Copia el enlace desde la barra del navegador.';
    }
    tiempo = setTimeout(() => { aviso.textContent = ''; }, 2500);
  });
}

const campo = document.getElementById('buscar');
if (campo) {
  const lista = document.getElementById('resultados');
  const vacio = document.getElementById('vacio');
  const borrar = document.getElementById('borrar');
  const estado = document.querySelector('.estado');
  const limpiar = texto => texto.toLocaleLowerCase('es').normalize('NFD')
    .replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim();
  const grupos = Array.from(lista.children, grupo => {
    const nombre = limpiar(grupo.querySelector('h2 span:last-child').firstChild.textContent);
    return {
      grupo,
      filas: Array.from(grupo.querySelectorAll('li'), fila => ({
        fila, texto: limpiar([nombre, fila.querySelector('span:last-child').textContent, fila.dataset.claves].join(' '))
      }))
    };
  });

  function filtrar() {
    const consulta = limpiar(campo.value);
    const terminos = consulta.split(' ').filter(Boolean);
    // Para una frase conocida prevalece la coincidencia completa.
    const frase = terminos.length > 1 && grupos.some(({filas}) =>
      filas.some(({texto}) => texto.includes(consulta)));
    let total = 0;
    let visibles = 0;
    for (const {grupo, filas} of grupos) {
      let encontrados = 0;
      for (const {fila, texto} of filas) {
        fila.hidden = frase ? !texto.includes(consulta) : !terminos.every(t => texto.includes(t));
        if (!fila.hidden) encontrados++;
      }
      grupo.hidden = encontrados === 0;
      if (encontrados) visibles++;
      total += encontrados;
    }
    lista.classList.toggle('filtrada', terminos.length > 0);
    lista.dataset.grupos = visibles;
    estado.textContent = !terminos.length ? '' : total === 1 ? '1 apartado' : total + ' apartados';
    vacio.hidden = total !== 0;
    borrar.hidden = campo.value.length === 0;
  }

  function restablecer() {
    campo.value = '';
    filtrar();
    campo.focus();
  }

  campo.closest('.busqueda').hidden = false;
  campo.addEventListener('input', filtrar);
  campo.addEventListener('keydown', e => {
    if (e.key === 'Escape') restablecer();
    if (e.key === 'Enter' && campo.value.trim()) {
      e.preventDefault();
      lista.querySelector('li:not([hidden]) a')?.focus();
    }
  });
  borrar.addEventListener('click',restablecer);
  vacio.querySelector('button').addEventListener('click',restablecer);
  window.addEventListener('pageshow',filtrar);
  filtrar();
}
