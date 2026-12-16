// Build-time TeX -> SVG for build_review_html.py.
// stdin: JSON [[tex, display], ...]   stdout: JSON {svgs:[...], defs:"<path .../>...", errs:[[i, tex, msg]]}
// Glyphs use one shared cache (fontCache 'global'): every formula refers to <path id=...> in defs.
const {mathjax} = require('mathjax-full/js/mathjax.js');
const {TeX} = require('mathjax-full/js/input/tex.js');
const {SVG} = require('mathjax-full/js/output/svg.js');
const {liteAdaptor} = require('mathjax-full/js/adaptors/liteAdaptor.js');
const {RegisterHTMLHandler} = require('mathjax-full/js/handlers/html.js');
const {AllPackages} = require('mathjax-full/js/input/tex/AllPackages.js');
const adaptor = liteAdaptor();
RegisterHTMLHandler(adaptor);
const tex = new TeX({packages: AllPackages.filter(p => p !== 'bussproofs'),
  macros: {hbar: '\\hslash'}, formatError: (jax, err) => { throw err; }});
const svg = new SVG({fontCache: 'global'});
const doc = mathjax.document('', {InputJax: tex, OutputJax: svg});
const glyphs = new Map();
function harvest() {
  const cache = svg.fontCache.getCache();
  if (!cache) return;
  for (const kid of adaptor.childNodes(cache)) {
    const id = adaptor.getAttribute(kid, 'id');
    if (id && !glyphs.has(id)) glyphs.set(id, adaptor.outerHTML(kid));
  }
}
let input = '';
process.stdin.on('data', d => input += d).on('end', () => {
  const items = JSON.parse(input);
  const out = [], errs = [];
  items.forEach(([t, disp], i) => {
    try {
      const node = doc.convert(t, {display: !!disp, em: 16, ex: 8, containerWidth: 640});
      out.push(adaptor.innerHTML(node));
      harvest();
    } catch (e) { errs.push([i, t, String(e.message || e)]); out.push(null); }
  });
  process.stdout.write(JSON.stringify({svgs: out, defs: [...glyphs.values()].join(''), errs}));
});
