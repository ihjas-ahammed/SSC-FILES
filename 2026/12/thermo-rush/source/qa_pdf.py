#!/usr/bin/env python3
"""content.json -> ../Thermo_Module_1_QA.pdf : every question and answer by topic, two columns, A4.
Needs pdflatex (pxfonts, titlesec, microtype) and rsvg-convert."""
import json, os, re, subprocess, shutil, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(HERE, 'content.json'), encoding='utf-8'))
FIGS = ['rain', 'gaslaws', 'cvcp', 'zeroth', 'thermalize', 'lever', 'paths', 'paths2', 'paddle', 'piston', 'isotherm', 'adiabats']

TXT = {'°': r'$^\circ$', '²': r'$^2$', '³': r'$^3$', '¹': r'$^1$', '½': r'$\frac12$', '×': r'$\times$', '÷': r'$\div$', 'Δ': r'$\Delta$', 'Σ': r'$\Sigma$', 'γ': r'$\gamma$',
       '–': '--', '’': "'", '“': '``', '”': "''", '…': r'\dots{}', '⁶': r'$^6$', '⁻': r'$^-$', '₁': r'$_1$', '₂': r'$_2$', 'ₚ': r'$_p$', '→': r'$\to$', '−': r'$-$', '∮': r'$\oint$',
       'ʰ': r'$^h$', 'ᵗ': r'$^t$', 'ᵞ': r'$^\gamma$', 'ᵥ': r'$_v$', '—': '---', '≈': r'$\approx$'}
MATH = {'γ': r'\gamma ', 'Δ': r'\Delta ', '×': r'\times ', '−': '-', '→': r'\to ', '°': r'^\circ ', '≈': r'\approx ', '÷': r'\div '}
ESC = {'\\': r'\textbackslash{}', '&': r'\&', '%': r'\%', '#': r'\#', '_': r'\_', '{': r'\{', '}': r'\}', '~': r'\textasciitilde{}', '^': r'\textasciicircum{}', '<': r'\textless{}', '>': r'\textgreater{}', '$': r'\$'}

def tex(s):
    M = []
    def keep(m):
        disp = m.group(1) is not None
        body = ''.join(MATH.get(c, c) for c in (m.group(1) if disp else m.group(2)))
        M.append(r'\dm{%s}' % body if disp else '$%s$' % body)
        return '\x01%d\x02' % (len(M) - 1)
    s = re.sub(r'\$\$([^$]+)\$\$|\$([^$]+)\$', keep, str(s))
    s = s.replace('[[', '').replace(']]', '')
    s = ''.join(ESC.get(c, c) for c in s)
    s = re.sub(r'(^|[\s(])"', r'\1``', s).replace('"', "''")
    s = re.sub(r'\*\*([^*]+)\*\*', r'\\textbf{\1}', s)
    s = re.sub(r'(^|[^*\w])\*([^*\n]+)\*(?!\*)', r'\1\\textit{\2}', s)
    s = ''.join(TXT.get(c, c) for c in s)
    return re.sub('\x01(\\d+)\x02', lambda m: M[int(m.group(1))], s)

tmp = tempfile.mkdtemp()
def figure(name):
    if not os.path.exists(os.path.join(tmp, name + '.pdf')):
        svg = open(os.path.join(HERE, 'figs', name + '.svg'), encoding='utf-8').read().replace('Archivo,system-ui,sans-serif', 'Source Sans 3')
        subprocess.run(['rsvg-convert', '-f', 'pdf', '-o', os.path.join(tmp, name + '.pdf')], input=svg.encode(), check=True)
    return r'\par\smallskip\centerline{\includegraphics[width=.8\linewidth,height=42mm,keepaspectratio]{%s.pdf}}\smallskip' % name

code = lambda c: C['config']['codes'][c[0]] + c[1:]
marks = {'S': 3, 'P': 6, 'E': 10}
out = [r'''\documentclass[10pt,a4paper,twocolumn]{article}
\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}
\usepackage[margin=12mm,bottom=13mm,footskip=6mm]{geometry}
\usepackage{amsmath,needspace}\usepackage{pxfonts}\usepackage{microtype,graphicx,xcolor}
\definecolor{ink}{HTML}{14161B}\definecolor{acc}{HTML}{B8283E}
\setlength{\columnsep}{6mm}\setlength{\columnseprule}{.3pt}
\setlength{\parindent}{0pt}\setlength{\parskip}{1.6pt plus 1pt}
\newcommand{\dd}{\mathrm{d}}
\newcommand{\dbar}{\mathrm{d}\mkern-7mu\raisebox{1.15ex}{\rule{.36em}{.4pt}}\mkern1mu}
\newcommand{\dm}[1]{\par\vskip2pt\sbox0{$\displaystyle #1$}\centerline{\ifdim\wd0>\linewidth\resizebox{\linewidth}{!}{\usebox0}\else\usebox0\fi}\vskip2pt}
\newcommand{\topic}[2]{\par\needspace{32mm}\vskip5pt\colorbox{ink}{\parbox{\dimexpr\linewidth-2\fboxsep}{\color{white}\bfseries\large #1\par\normalfont\scriptsize #2}}\par\nobreak\vskip3pt}
\newcommand{\qn}[3]{\par\vskip5pt plus 2pt\penalty-100{\color{acc}\bfseries #1}\ {\bfseries #2}\ {\footnotesize(#3 marks)}\par\nobreak\vskip1pt}
\emergencystretch=1.5em \tolerance=2000 \raggedbottom
\begin{document}
{\bfseries\Large PHY6CJ 304 Thermodynamics, Module 1}\par
{\footnotesize Zeroth and first law: all %d questions with answers, sorted by topic. A = 3 marks, B = 6 marks, C = 10 marks.}\par
''' % len(C['qa'])]
used, done = set(), []
for u in C['units']:
    qs = [c for k in 'SPE' for c in sorted((x for x in C['qa'] if x[0] == k and C['qa'][x]['u'] == u['k']), key=lambda x: int(x[1:]))]
    out.append(r'\topic{%s}{%s}' % (tex(u['n']), ', '.join(map(code, qs))))
    for c in qs:
        q = C['qa'][c]; done.append(c)
        out.append(r'\qn{%s}{%s}{%d}' % (code(c), tex(q['q']), marks[c[0]]))
        if q.get('same'):
            out.append(r'\textit{Same question as %s: see the answer there.}\par' % code(q['same'])); continue
        for p in q['pts']:
            out.append(tex(p['r']) + r'\par')
        f = q.get('f')
        if f in FIGS and f not in used:
            used.add(f); out.append(figure(f))
assert sorted(done) == sorted(C['qa'])
out.append(r'\end{document}')
open(os.path.join(tmp, 'qa.tex'), 'w', encoding='utf-8').write('\n'.join(out))
r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'qa.tex'], cwd=tmp, capture_output=True, text=True, errors='replace')
if r.returncode: raise SystemExit(r.stdout[-3000:])
shutil.copy(os.path.join(tmp, 'qa.pdf'), os.path.join(HERE, '..', C['config']['pdf']))
print(re.findall(r'Output written on .*', r.stdout), 'overfull:', len(re.findall(r'Overfull \\hbox', r.stdout)), 'figures:', len(used), 'questions:', len(done))
