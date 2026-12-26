#!/usr/bin/env python3
"""Build a gamified study app from a content JSON file.

Usage:
    python3 build.py content.json out/index.html

Reads ../assets/template.html (next to this script), injects the content as
JavaScript at the /*__CONTENT__*/ marker, fills the {{TITLE}}, {{LOGO}},
{{COUNT}} and {{SEARCH}} slots, and writes one HTML file.
Theory images named in units[].theory[].img[].src, or in <img src="..."> inside a
reading's html, are relative to content.json.
With config.imgBase (a URL ending in /, e.g. a raw.githubusercontent.com folder)
each relative src is prefixed with it and nothing is copied, so the site hosts
only the HTML. Otherwise, if the output folder is a different folder, the images
are copied next to the HTML under the same relative paths (deploy them with it).
Optional content (see references/content-guide.md): "figs" (SVG markup by name),
"cards" (short theory cards), "qa" (full answers with unlock steps). With
config.math the page gets KaTeX inlined from assets/vendor, and with
config.offline the Archivo font too, so the single HTML file works without a network.
Run validate.js on the content first.
"""
import json, os, re, sys, html, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, '..', 'assets', 'template.html')
VENDOR = os.path.join(HERE, '..', 'assets', 'vendor')

DEFAULT_GLYPH = ('<path d="M10 14h40v34H10z"/><path d="M30 14v34M16 22h9M16 30h9M35 22h9M35 30h9"/>')

def fail(msg):
    print('BUILD ERROR:', msg); sys.exit(1)

def js(obj):
    # JSON is valid JavaScript; stop a stray "</script" from closing the tag.
    return json.dumps(obj, ensure_ascii=False).replace('</', '<\\/')

def main():
    if len(sys.argv) != 3:
        print(__doc__); sys.exit(2)
    src, out = sys.argv[1], sys.argv[2]
    c = json.load(open(src, encoding='utf-8'))
    for k in ('config', 'units', 'concepts'):
        if k not in c: fail(f'missing top-level "{k}"')
    cfg = c['config']
    for k in ('title', 'logo', 'key'):
        if not cfg.get(k): fail(f'config.{k} is required')
    cfg.setdefault('boss', 'The Boss')
    cfg.setdefault('intro', "I'm Dee. Let's learn these {n} concepts together.")
    cfg.setdefault('search', f"A Duolingo-style study app for {cfg['title']} with lessons, recall questions, streaks and arcade games.")

    units = c['units']
    U = [{'k': u['k'], 'n': u['n'], 'g': u.get('g', '')} for u in units]
    NUC = {u['k']: u.get('nuc', []) for u in units}
    NFACT = {u['k']: u.get('fact', '') for u in units}
    GLYPH = {u['k']: u['glyph'] for u in units if u.get('glyph')}
    GLYPH['_'] = DEFAULT_GLYPH
    TH = {u['k']: u['theory'] for u in units if u.get('theory')}
    base = cfg.pop('imgBase', '')
    if base and not base.endswith('/'): base += '/'
    remote = lambda s: '://' in s or s.startswith('data:')
    # images: units[].theory[].img[].src, and src="..." of <img> tags inside theory html
    tag_src = re.compile(r'(<img\b[^>]*?\bsrc=")([^"]+)(")')
    imgs = [m['src'] for rs in TH.values() for r in rs for m in r.get('img', [])]
    imgs += [g[1] for rs in TH.values() for r in rs for g in tag_src.findall(r.get('html', ''))]
    if base:
        pre = lambda s: s if remote(s) or s.startswith(('/', '#')) else base + s
        TH = {k: [dict(r, img=[dict(m, src=pre(m['src'])) for m in r.get('img', [])],
                       **({'html': tag_src.sub(lambda g: g[1] + pre(g[2]) + g[3], r['html'])} if r.get('html') else {}))
                  for r in rs] for k, rs in TH.items()}
    DER = c.get('derive') or []
    MAT = c.get('match') or []
    QA = c.get('qa') or {}
    bank = c.get('bank') or {}
    if QA and not bank:  # the exam map shows the exact questions from the full answers
        for k in ('S', 'P', 'E'):
            codes = sorted((x for x in QA if x[0] == k), key=lambda x: int(x[1:]))
            if [int(x[1:]) for x in codes] != list(range(1, len(codes) + 1)): fail(f'qa codes {k}1, {k}2, ... must run without gaps')
            bank[k] = [QA[x]['q'] for x in codes]
    BANK = {k: bank.get(k, []) for k in ('S', 'P', 'E')}

    content = ('const CONF=' + js(cfg) + ';\n'
               'const Q=' + js(c['concepts']) + ';\n'
               'const BANK=' + js(BANK) + ';\n'
               'const U=' + js(U) + ';\n'
               'const NUC=' + js(NUC) + ';\n'
               'const NFACT=' + js(NFACT) + ';\n'
               'const GLYPH=' + js(GLYPH) + ';\n'
               'const TH=' + js(TH) + ';\n'
               'const DER=' + js(DER) + ';\n'
               'const MAT=' + js(MAT) + ';\n'
               'const FIG=' + js(c.get('figs') or {}) + ';\n'
               'const CARDS=' + js(c.get('cards') or []) + ';\n'
               'const QA=' + js(QA) + ';\n')

    t = open(TEMPLATE, encoding='utf-8').read()
    if t.count('/*__CONTENT__*/') != 1: fail('template marker missing')
    vendor = lambda f: open(os.path.join(VENDOR, f), encoding='utf-8').read()
    fonts = re.compile(r'<!--__FONTS__-->.*?<!--__/FONTS__-->', re.S)
    if not fonts.search(t) or '<!--__VENDOR__-->' not in t: fail('template font or vendor marker missing')
    if cfg.get('offline'): t = fonts.sub(lambda m: '<style>' + vendor('archivo.css') + '</style>', t)
    t = t.replace('<!--__VENDOR__-->', '<style>' + vendor('katex.css') + '</style>\n<script>' + vendor('katex.min.js') + '</script>' if cfg.get('math') else '')
    t = t.replace('/*__CONTENT__*/', content)
    esc = lambda s: html.escape(str(s), quote=True)
    t = (t.replace('{{TITLE}}', esc(cfg['title']))
          .replace('{{LOGO}}', esc(cfg['logo']))
          .replace('{{COUNT}}', esc(cfg.get('logoNote', len(c['concepts']))))
          .replace('{{SEARCH}}', esc(cfg['search'])))
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(t)
    src_dir, out_dir = os.path.dirname(os.path.abspath(src)), os.path.dirname(os.path.abspath(out))
    copied = missing = 0
    for s in imgs:
        if remote(s): continue
        a, b = os.path.join(src_dir, s), os.path.join(out_dir, s)
        if not os.path.exists(a): missing += 1; print('BUILD WARN: theory image not found:', s); continue
        if not base and os.path.abspath(a) != os.path.abspath(b):
            os.makedirs(os.path.dirname(b), exist_ok=True); shutil.copy2(a, b); copied += 1
    print(f"Built {out}: {len(c['concepts'])} concepts, {len(U)} units, "
          f"{sum(len(v) for v in BANK.values())} question-bank questions, {len(t)//1024} KB")
    if TH or DER or MAT:
        print(f"Theory: {sum(len(v) for v in TH.values())} readings, {len(imgs)} images"
              f"{f' ({copied} copied next to the HTML)' if copied else ''}"
              f"{f' (loaded from {base})' if base else ''}; "
              f"{len(DER)} derivations, {len(MAT)} match sets")
    if QA or c.get('cards'):
        print(f"Exam-eve content: {len(c.get('cards') or [])} theory cards, {len(c.get('figs') or {})} figures, {len(QA)} full answers "
              f"({sum(1 for q in QA.values() if any(p.get('p') for p in q['pts']))} with unlock steps, {sum(1 for q in QA.values() for p in q['pts'] if p.get('p'))} small questions)")

if __name__ == '__main__':
    main()
