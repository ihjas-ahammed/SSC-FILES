"""Build day1.html (Week 2 · Day 1 study page) from the SSC-V7 prototype cp3.html.

Keeps cp3's CSS, MathJax set-up, derivation engine and study runtime. Swaps in:
  title, brand, masthead, storage keys      (progress does not mix with cp3)
  window.DERIVS                             from day1_derivs.py
  the content block (STATIONS, MODULES, Q)  from day1_content.js
  extra widgets + MathJax-for-prose         from day1_widgets.js (hooked into the runtime's WIDGETS table)
  extra CSS                                 from day1.css
Usage:  python3 make_day1.py      (run from anywhere; writes day1.html next to this file)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from day1_derivs import DERIVS  # noqa: E402

def rd(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return f.read()

html = rd('cp3.html')

def swap(old, new, count=1):
    global html
    n = html.count(old)
    if n != count:
        sys.exit(f'expected {count} copy/copies of {old[:70]!r}, found {n}')
    html = html.replace(old, new)

# 1. title, brand, masthead
swap('<title>Interactive Study & Derivations Skeleton</title>', '<title>Week 2 · Day 1 Study</title>')
swap('<span class="brand"><span class="tex">CP3</span><small>Interactive Skeleton</small></span>',
     '<span class="brand"><span class="tex">W2·D1</span><small>Aptitude · DBMS · Linear Algebra</small></span>')
swap('''    <h1>Interactive <em>Skeleton Template</em></h1>
    <p>Complete skeleton featuring all interactive tools: live Python execution in browser, animated mathematical derivations with synchronized figures, OMR quiz sheets, 3D Leitner flashcards, matching pairs, and code challenges.</p>''',
     '''    <h1>Week 2 · <em>Day 1</em></h1>
    <p>General Aptitude (Number System &amp; Divisibility, H.C.F. and L.C.M.), Databases (the E-R model) and Linear Algebra. Every section ends with a self-test; speed drills, sorters, a key lab, an elimination stepper, animated derivations and a spacing plan help you practise, not just read.</p>''')
swap('<p class="foot">Python runs in your browser (Pyodide). Built with the study engine.</p>',
     '<p class="foot">Built from the SSC-V7 study engine. Python cells run in your browser (Pyodide). Sources: the four Day 1 PDFs.</p>')
swap('placeholder="e.g. umair-python-2026"', 'placeholder="e.g. my-week2-code"')

# 2. derivations
i = html.find('window.DERIVS=')
j = html.find(';\n', i)
if i < 0 or j < 0:
    sys.exit('window.DERIVS not found')
html = html[:i] + 'window.DERIVS=' + json.dumps(DERIVS, ensure_ascii=False) + html[j:]
swap("var DONE_KEY = 'cp3_derivs_done_v1';", "var DONE_KEY = 'w2d1_derivs_done_v1';")

# 3. content block: from the skeleton marker to the end of its <script>
a = html.find('/* ═══════════════════ SKELETON DATA & STATIONS ═══════════════════ */')
b = html.find('</script>', a)
if a < 0 or b < 0:
    sys.exit('skeleton content block not found')
content = rd('day1_content.js')
if '</script' in content:
    sys.exit('day1_content.js must not contain </script')
html = html[:a] + content + '\n' + html[b:]

# 4. widgets: load before the runtime, then add them to its WIDGETS table
widgets = rd('day1_widgets.js')
rt = html.find('<script>/* ══════════════════════════════════════════════════════════════════\n   Python · Units 1–19 — study engine')
if rt < 0:
    sys.exit('runtime script not found')
html = html[:rt] + '<script>\n' + widgets + '\n</script>\n' + html[rt:]
swap("const WIDGETS={omr,cards,match,fill,parsons,predict,challenge,",
     "const WIDGETS={omr,cards,match,fill,parsons,predict,challenge,\n"
     "  ...window.DAY1_WIDGETS({$,$$,shell:(...a)=>shell(...a),get state(){return state;},persist:()=>persist(),"
     "record:(k,v)=>record(k,v),hash,shuffle,toast:m=>toast(m)}),")

# 5. storage keys (runtime)
swap("const APP='ssc_cp3_skeleton';", "const APP='ssc_w2d1';")
swap("const LS='cp3_progress_v1',LSID='cp3_syncid_v1';", "const LS='w2d1_progress_v1',LSID='w2d1_syncid_v1';")
swap("const LSIDE='cp3_ide_v1';", "const LSIDE='w2d1_ide_v1';")
swap("KEY='cp3_theme'", "KEY='w2d1_theme'")
swap("localStorage.setItem('cp3_view',v)", "localStorage.setItem('w2d1_view',v)")
swap("localStorage.getItem('cp3_view')", "localStorage.getItem('w2d1_view')")
swap("'cp3_OFFLINE.html'", "'day1_OFFLINE.html'", 2)

# 6. CSS
html = html.replace('</style>', rd('day1.css') + '</style>', 1)

out = os.path.join(HERE, 'day1.html')
with open(out, 'w', encoding='utf-8') as f:
    f.write(html)
print('wrote', out, len(html), 'bytes')
