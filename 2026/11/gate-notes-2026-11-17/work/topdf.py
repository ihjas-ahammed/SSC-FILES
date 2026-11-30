import sys, re, subprocess, markdown, pathlib, html, tempfile, os
md_path, out_pdf, ncol = pathlib.Path(sys.argv[1]), sys.argv[2], int(sys.argv[3])
raw = md_path.read_text()
text = re.sub(r'^```(?:markdown|md)?\n(.*)\n```\s*$', r'\1', raw.strip(), flags=re.S)
store = []
def keep(m):
    store.append(m.group(0)); return f"@@M{len(store)-1}@@"
text = re.sub(r'\$\$.+?\$\$', keep, text, flags=re.S)
text = re.sub(r'\\\[.+?\\\]', keep, text, flags=re.S)
text = re.sub(r'\\\(.+?\\\)', keep, text)
text = re.sub(r'(?<![\\$])\$(?!\s)[^$\n]+?(?<!\s)\$', keep, text)
body = markdown.markdown(text, extensions=['tables', 'fenced_code', 'sane_lists'])
body = re.sub(r'@@M(\d+)@@', lambda m: html.escape(store[int(m.group(1))], quote=False), body)
t = re.search(r'^#\s+(.+)$', text, re.M)
title = html.escape(t.group(1) if t else md_path.stem)
size = '10.5pt' if ncol == 1 else '8.8pt'
css = """
@page { size: A4; margin: 15mm 13mm 16mm; }
html { font-family: 'Noto Sans','DejaVu Sans',sans-serif; color:#1b1f24; font-size:SIZE; line-height:1.55; }
body { margin:0; }
.cols { column-count:NCOL; column-gap:8mm; column-rule:1px solid #d8dde3; }
h1 { font-size:1.6em; color:#0b3d6b; border-bottom:3px solid #0b3d6b; padding-bottom:4px; margin:0 0 .6em; }
h2 { font-size:1.28em; color:#0b3d6b; margin:1.1em 0 .35em; break-after:avoid; }
h3 { font-size:1.1em; color:#1f5f99; margin:.9em 0 .3em; break-after:avoid; }
p { margin:.45em 0; orphans:3; widows:3; } li { margin:.2em 0; }
table { border-collapse:collapse; margin:.6em 0; font-size:.92em; width:100%; break-inside:avoid; }
th,td { border:1px solid #b9c2cc; padding:3px 6px; } th { background:#e8f0f8; }
code { background:#f1f3f5; padding:0 3px; border-radius:3px; font-family:'DejaVu Sans Mono',monospace; font-size:.88em; }
pre { background:#f1f3f5; padding:6px 8px; border-radius:5px; white-space:pre-wrap; break-inside:avoid; }
pre code { background:none; padding:0; }
blockquote { margin:.6em 0; padding:.2em .8em; border-left:4px solid #1f5f99; background:#f3f7fb; break-inside:avoid; }
mjx-container[display="true"] { overflow-x:auto; overflow-y:hidden; max-width:100%; }
hr { border:0; border-top:1px solid #d8dde3; margin:1em 0; }
img { max-width:100%; }
""".replace('SIZE', size).replace('NCOL', str(ncol))
page = f"""<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><style>{css}</style>
<script>window.MathJax={{tex:{{inlineMath:[['$','$'],['\\\\(','\\\\)']],displayMath:[['$$','$$'],['\\\\[','\\\\]']]}},svg:{{fontCache:'none'}},startup:{{pageReady:()=>MathJax.startup.defaultPageReady().then(()=>{{document.title+=' [ready]'}})}}}};</script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/mathjax/3.2.2/es5/tex-svg.js"></script></head>
<body><div class="cols">{body}</div></body></html>"""
tmp = pathlib.Path(tempfile.mkdtemp(dir=os.environ.get('TMPD', '.'))) 
h = tmp / 'n.html'; h.write_text(page)
prof = tmp / 'prof'
subprocess.run(['google-chrome-stable', '--headless=new', '--no-sandbox', '--disable-gpu', f'--user-data-dir={prof}',
    '--no-pdf-header-footer', '--virtual-time-budget=30000', f'--print-to-pdf={out_pdf}', h.as_uri()],
    check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
print(out_pdf)
