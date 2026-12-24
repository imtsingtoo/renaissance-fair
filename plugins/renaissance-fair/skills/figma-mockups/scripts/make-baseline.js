// Runs in Figma through use_figma, once, after the pages and the cards of reasons are finished.
// Set WORK to the name of the page that the owner edits.
// Copies everything on it to a new page, "As built". Each copied layer gets " #<id>" at the
// end of its name: the id of the layer that it was copied from. find-changes.js compares by these ids.
// Later edits by us must be made on both pages, or they show up as changes by the owner.
const WORK = 'Mockups';
const work = figma.root.children.find((p) => p.name === WORK);
if (!work) return { stop: `No page "${WORK}"` };
if (figma.root.children.some((p) => p.name.startsWith('As built'))) return { stop: '"As built" exists already' };
await figma.setCurrentPageAsync(work);

// Every font in use, because layers with text are copied and moved to another page.
const fonts = new Map();
for (const text of work.findAllWithCriteria({ types: ['TEXT'] }))
  for (const part of text.getStyledTextSegments(['fontName'])) fonts.set(JSON.stringify(part.fontName), part.fontName);
await Promise.all([...fonts.values()].map((font) => figma.loadFontAsync(font)));

const base = figma.createPage();
base.name = 'As built (for comparison, please leave)';
let count = 0;
// A fresh copy has the same children in the same order as its original.
const tag = (original, copy) => {
  copy.name = copy.name + ' #' + original.id;
  count++;
  if ('children' in original) original.children.forEach((child, i) => tag(child, copy.children[i]));
};
const createdNodeIds = [];
for (const node of [...work.children]) {
  const copy = node.clone();
  base.appendChild(copy);
  copy.x = node.x;
  copy.y = node.y;
  tag(node, copy);
  createdNodeIds.push(copy.id);
}
// Both pages share these, so find-changes.js cannot see a changed one in the layers. Keep this list.
const colours = {};
for (const v of await figma.variables.getLocalVariablesAsync('COLOR')) {
  const c = Object.values(v.valuesByMode)[0];
  if ('r' in c) colours[v.name] = [c.r, c.g, c.b].map((x) => Math.round(x * 255).toString(16).padStart(2, '0')).join('');
}
return { basePage: base.id, count, createdNodeIds, colours };
