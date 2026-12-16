// Arma los documentos de aprobación de una semana (un .md por marca) a partir de datos/*.json.
// Uso: node plantillas/documento.js semana-01
const path = require('path'), fs = require('fs');
const raiz = path.resolve(__dirname, '..');
const semana = process.argv[2] || 'semana-01';
const datos = path.join(raiz, semana, 'datos');
const todos = fs.readdirSync(datos).filter(f => f.endsWith('.json')).sort()
  .flatMap(f => JSON.parse(fs.readFileSync(path.join(datos, f), 'utf8')));
const DIAS = ['Domingo','Lunes','Martes','Miércoles','Jueves','Viernes','Sábado'];
const ORDEN = { post: 0, carrusel: 1, reel: 2 };
const FORMATO = { post: 'Post', carrusel: 'Carrusel', reel: 'Reel' };
const dia = f => { const d = new Date(f + 'T12:00:00'); return `${DIAS[d.getDay()]} ${d.getDate()}/${d.getMonth() + 1}`; };
const cita = t => String(t || '').split('\n').map(l => '> ' + l).join('\n');
const sello = i => i.estado === 'aprobado' ? '✅ aprobado' : '📝 borrador, a aprobar';
const img = i => {
  const marca = i.marca === 'FABBenok' ? 'FABBenok' : 'HUELGA_AFECTIVA';
  const carpeta = { post: 'POSTS', carrusel: 'CARRUSELES', reel: 'REELS' }[i.formato];
  const n = i.formato === 'post' ? i.id : i.formato === 'carrusel' ? i.id + '_01' : i.id + '_PORTADA';
  return `../PROYECTO/${marca}/DICIEMBRE/SEMANA_${semana.replace(/\D/g, '').padStart(2, '0')}/${carpeta}/${n}.jpg`;
};

// Formatos recurrentes de la referencia (Formato 01–06)
function formatoEditorial(i) {
  const p = i.plano, r = i.formato === 'reel';
  if (r && (p === 'FB-02' || p === 'HA-03')) return '01 · Una idea, una imagen';
  if (p === 'FB-03') return '02 · Dibujos que hablan';
  if (p === 'FB-04') return '05 · La sociedad en un dibujo';
  if (p === 'FB-06' || (r && p === 'HA-02')) return '04 · Conversaciones con uno mismo';
  if (p === 'HA-06') return '06 · Cartas que nunca envié';
  if (['FB-01', 'FB-05', 'HA-01', 'HA-04'].includes(p)) return '03 · Pensamientos incómodos';
  return null;
}
function pieza(i) {
  const o = [];
  o.push(`### ${i.hora} · ${FORMATO[i.formato]} ${i.numero} · ${i.plano} · ${i.titulo}`);
  o.push(`\`${i.id}\` · ${sello(i)} · Fuente: ${i.fuente || 'Nuevo'}${formatoEditorial(i) ? ` · Formato ${formatoEditorial(i)}` : ''}${i.caption_estado === 'borrador' ? ' · caption en borrador' : ''}`);
  if (i.formato === 'post') {
    if (i.titulo_poema) o.push(`**${i.titulo_poema}**`);
    o.push(cita(i.texto));
    if (i.destacado) o.push(`Intervención amarilla: «${i.destacado}»`);
    const a = i.arte || {};
    const arte = ['composicion', 'fondo', 'tipografia', 'paleta', 'ilustracion', 'foto'].filter(k => a[k]).map(k => `- **${k[0].toUpperCase() + k.slice(1)}:** ${a[k]}`);
    if (arte.length) o.push(arte.join('\n'));
  }
  if (i.formato === 'carrusel') {
    o.push((i.slides || []).map(s => `${s.n}. *${s.rol}* — ${s.titular ? `**${s.titular}**` : ''}${s.titular && s.texto ? ' · ' : ''}${(s.texto || '').replace(/\n+/g, ' / ')}${s.visual ? `\n   <br><sub>Visual: ${s.visual}</sub>` : ''}`).join('\n'));
  }
  if (i.formato === 'reel') {
    o.push(`**Concepto:** ${i.concepto} · **Duración:** ${i.duracion_s} s`);
    if (i.voz_en_off) o.push('**Voz en off:**\n' + cita(i.voz_en_off));
    o.push('| Tiempo | Plano | Cámara | Luz | Texto en pantalla | VO |\n|---|---|---|---|---|---|\n' +
      (i.storyboard || []).map(s => `| ${[s.tiempo, s.plano, s.camara, s.luz, s.texto_pantalla, s.vo].map(x => String(x || '—').replace(/\|/g, '/').replace(/\n/g, ' ')).join(' | ')} |`).join('\n'));
    o.push(`- **Dirección de fotografía:** ${i.direccion_fotografia}\n- **Ritmo de edición:** ${i.ritmo_edicion}\n- **Música:** ${i.musica}\n- **Portada:** «${(i.portada || {}).texto}» — ${(i.portada || {}).visual}`);
  }
  o.push(`**Caption:**\n${cita(i.caption)}\n\n${(i.hashtags || []).join(' ')}`);
  o.push(`<img src="${img(i)}" width="220">`);
  return o.join('\n\n');
}

for (const marca of ['FABBenok', 'Huelga Afectiva']) {
  const items = todos.filter(i => i.marca === marca)
    .sort((a, b) => a.fecha.localeCompare(b.fecha) || ORDEN[a.formato] - ORDEN[b.formato] || a.numero - b.numero);
  const aprob = items.filter(i => i.estado === 'aprobado').length;
  const out = [`# ${marca} · ${semana.replace('-', ' ').toUpperCase()} · biblioteca para aprobar`,
    `${items.length} piezas · ${aprob} con texto aprobado de la biblioteca · ${items.length - aprob} en borrador.`,
    'Marcá en cada pieza: ✅ va como está · ✏️ cambio (escribilo) · ❌ sale. Las imágenes se regeneran con `node plantillas/exportar.js` cuando el texto cambia.'];
  let fecha = '';
  for (const i of items) {
    if (i.fecha !== fecha) { fecha = i.fecha; out.push(`---\n\n## ${dia(fecha)} · ${i.eje}`); }
    out.push(pieza(i));
  }
  const nombre = marca === 'FABBenok' ? 'FABBenok.md' : 'HUELGA_AFECTIVA.md';
  fs.writeFileSync(path.join(raiz, semana, nombre), out.join('\n\n') + '\n');
  console.log(nombre, items.length);
}
