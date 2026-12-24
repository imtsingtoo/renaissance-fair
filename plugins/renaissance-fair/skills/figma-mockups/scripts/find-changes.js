// Runs in Figma through use_figma. Lists what differs between the page the owner edits and "As built".
// Set WORK to the name of the page that the owner edits.
// Every layer on "As built" ends in " #<id>", the id of the layer that it was copied from.
const WORK = 'Mockups';
const work = figma.root.children.find((p) => p.name === WORK);
const base = figma.root.children.find((p) => p.name.startsWith('As built'));
await base.loadAsync();
await figma.setCurrentPageAsync(work);
const paint = (ps) => Array.isArray(ps) ? ps.filter((p) => p.visible !== false).map((p) => p.type === 'SOLID' ? [p.color.r, p.color.g, p.color.b].map((v) => Math.round(v * 255).toString(16).padStart(2, '0')).join('') + (p.opacity < 1 ? '@' + p.opacity.toFixed(2) : '') : p.type).join('+') : 'mixed';
const look = (n) => {
  const o = { size: Math.round(n.width) + 'x' + Math.round(n.height), at: Math.round(n.x) + ',' + Math.round(n.y), visible: n.visible };
  if ('fills' in n) o.colour = paint(n.fills);
  if ('strokes' in n) o.line = paint(n.strokes) + ' ' + String(typeof n.strokeWeight === 'symbol' ? 'mixed' : n.strokeWeight);
  if ('opacity' in n) o.opacity = n.opacity;
  if ('topLeftRadius' in n) o.radius = n.topLeftRadius;
  if ('layoutMode' in n && n.layoutMode !== 'NONE') o.space = [n.itemSpacing, n.paddingTop, n.paddingRight, n.paddingBottom, n.paddingLeft].join(' ');
  if (n.type === 'TEXT') { o.text = n.characters; o.type = n.getStyledTextSegments(['fontName', 'fontSize', 'textDecoration']).map((s) => [s.fontName.family, s.fontName.style, s.fontSize, s.textDecoration].join(' ')).filter((v, i, a) => a.indexOf(v) === i).join(' | '); if (o.colour === 'mixed') o.colour = n.getStyledTextSegments(['fills']).map((s) => paint(s.fills)).join(' | '); }
  return o;
};
const idOf = (n) => n.name.slice(n.name.lastIndexOf(' #') + 2);
const before = new Map();
for (const top of base.children) for (const n of [top, ...('findAll' in top ? top.findAll(() => true) : [])]) if (n.name.includes(' #')) before.set(idOf(n), n);
const pageOf = (n) => { while (n.parent && n.parent.type !== 'PAGE') n = n.parent; return n.name; };
const changed = [], added = [], removed = [];
const seen = new Set();
for (const top of work.children) for (const n of [top, ...('findAll' in top ? top.findAll(() => true) : [])]) {
  seen.add(n.id);
  const b = before.get(n.id);
  if (!b) { if (!n.parent || before.has(n.parent.id) || n.parent.type === 'PAGE') added.push([pageOf(n), n.type, n.name.slice(0, 60), n.id, look(n)]); continue; }
  const x = look(b), y = look(n), d = {};
  for (const k of Object.keys({ ...x, ...y })) if (x[k] !== y[k]) d[k] = [x[k], y[k]];
  if (n.parent.type !== 'PAGE' && b.parent.type !== 'PAGE' && idOf(b.parent) !== n.parent.id) d.movedInto = n.parent.name;
  if (Object.keys(d).length) changed.push([pageOf(n), n.type, n.name.slice(0, 60), n.id, d]);
}
for (const [id, n] of before) if (!seen.has(id) && (n.parent.type === 'PAGE' || seen.has(idOf(n.parent)))) removed.push([pageOf(n), n.type, n.name.slice(0, 60)]);
// A layer whose place or height alone changed was only pushed along by another change.
const pushed = (c) => Object.keys(c[4]).every((k) => k === 'at' || k === 'size');
const real = changed.filter((c) => !pushed(c));
const colours = {};
for (const v of await figma.variables.getLocalVariablesAsync('COLOR')) { const c = Object.values(v.valuesByMode)[0]; if ('r' in c) colours[v.name] = paint([{ type: 'SOLID', color: c, opacity: 1 }]); }
return { real: real.slice(0, 80), realCount: real.length, movedOrResized: changed.filter(pushed).slice(0, 40).map((c) => [c[0], c[2], c[3], c[4]]), movedCount: changed.length - real.length, added: added.slice(0, 40), removed: removed.slice(0, 40), colours };
