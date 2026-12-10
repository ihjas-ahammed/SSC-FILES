# Turns the Day 2 and Day 3 readings into HTML for the game's theory reader.
#
#   python3 make_theory_html.py   ->  theory_html.json  +  fig/*.webp, fig/*.svg
#
# The source is what both textbook editions are typeset from: each day's
# readings.md (Markdown with TeX math), its index and exam papers (the
# previous-year questions), figlabels.py (picture panels and their TeX labels)
# and schematics.py (circuitikz line drawings). The day's own build_textbooks.py
# is imported, so questions and figures are read exactly as the PDF builder reads them.
# Text and math stay text: the game renders the math with MathJax, so it follows
# the light and dark themes. Pictures are cropped from the design sheets (WebP)
# with their labels laid over them as HTML; circuits become SVG (inverted in dark).
# Needs: PyMuPDF, Pillow, mistune, beautifulsoup4, XeLaTeX with circuitikz, pdftocairo.
import html, importlib.util, json, re, subprocess, sys
from pathlib import Path
from tempfile import TemporaryDirectory

from bs4 import Comment, NavigableString
from PIL import Image

HERE = Path(__file__).resolve().parent
WEEK = HERE.parent
FIG = HERE / 'fig'
DAYS = [('d2', 'Day 2', WEEK / 'day2'), ('d3', 'Day 3', WEEK / 'day3')]
PANEL_PX, PANEL_Q = 560, 70           # longest side and WebP quality of a picture panel
# Label size as a share of the picture width, from the single-column PDF
# (font pt x 0.3528 mm / picture mm): cue 7.6 pt on 38 mm, example 7.6 on 44, wide 10.5 on 108.
LABEL_CQW = {'cue': 7.06, 'example': 6.1, 'wide': 3.43}
POINT = {'method': 'Method', 'prerequisite': 'Background from section 1', 'check': 'Check'}
E = lambda s: html.escape(s, quote=False)


def load_builder(folder):
    """Import a day's build_textbooks.py with its own figlabels and schematics."""
    for name in ('figlabels', 'schematics'):
        sys.modules.pop(name, None)
    sys.path.insert(0, str(folder))
    try:
        spec = importlib.util.spec_from_file_location(f'build_{folder.name}', folder / 'build_textbooks.py')
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    finally:
        sys.path.pop(0)
    return module


def text_math(text):
    """Exam text: keep \\( \\), \\[ \\] and $ $ math for MathJax, escape the rest."""
    out = []
    for part in re.split(r'(\\\(.*?\\\)|\\\[.*?\\\]|\$[^$]+\$)', text, flags=re.S):
        if part.startswith('$') and part.endswith('$') and len(part) > 1:
            out.append(r'\(' + E(part[1:-1]) + r'\)')
        elif part.startswith((r'\(', r'\[')):
            out.append(E(part))
        else:
            out.append(E(re.sub(r'\s+', ' ', part)))
    return ''.join(out)


def exam_html(node):
    if isinstance(node, Comment):
        return ''
    if isinstance(node, NavigableString):
        return text_math(str(node))
    if node.name == 'svg':
        svg = str(node)
        if 'xmlns=' not in svg[:300]:
            svg = svg.replace('<svg', '<svg xmlns="http://www.w3.org/2000/svg"', 1)
        return '<div class="r-exs">' + svg.replace('<svg', '<svg class="r-sch"', 1) + '</div>'
    if node.name == 'img':
        raise ValueError('unexpected image in an exam question')
    if node.name == 'br':
        return '<br>'
    classes = set(node.get('class', []))
    if 'nuc' in classes:
        mass, atomic = (p.get_text(strip=True) for p in node.find_all('span', recursive=False))
        return r'\({}^{' + mass + '}_{' + atomic + r'}\)'
    if 'blank' in classes:
        return '<span class="r-bl"></span>'
    body = ''.join(exam_html(child) for child in node.children)
    tags = {'sub': 'sub', 'sup': 'sup', 'b': 'b', 'strong': 'b', 'i': 'i', 'em': 'i'}
    if node.name in tags:
        return f'<{tags[node.name]}>{body.strip()}</{tags[node.name]}>'
    if node.name in {'div', 'p', 'li', 'tr'} and body.strip():
        return '<div>' + body.strip() + '</div>'
    if node.name in {'td', 'th'}:
        return body + ' '
    return body


def questions_html(group, wording):
    def body(q):
        return ''.join(exam_html(f) for f in q.fragments).strip()
    label = lambda q: f'{E(q.paper)} · Q.{q.number} · p. {q.page}'
    first, *others = group
    out = f'<div class="r-ex"><b class="r-exl">{label(first)}</b>{body(first)}'
    if others:
        seen = {wording(first)}
        out += '<b class="r-exa">Also asked</b>'
        for q in others:
            same = wording(q) in seen
            out += f'<div class="r-exo"><span>{label(q)}</span> ' + ('<i>same wording</i>' if same else body(q)) + '</div>'
            seen.add(wording(q))
    return out + '</div>'


def md_html(tokens):
    out = []
    for t in tokens:
        kind, inner = t['type'], md_html(t.get('children', []))
        if kind == 'text':
            out.append(E(t['raw']))
        elif kind == 'inline_math':
            out.append(r'\(' + E(t['raw']) + r'\)')
        elif kind == 'block_math':
            out.append(r'<div class="r-eq">\[' + E(t['raw']) + r'\]</div>')
        elif kind == 'strong':
            out.append(f'<b>{inner}</b>')
        elif kind == 'emphasis':
            out.append(f'<i>{inner}</i>')
        elif kind == 'heading':
            level = t['attrs']['level']
            out.append(f'<h{level}>{inner}</h{level}>')
        elif kind == 'paragraph':
            out.append(f'<p>{inner}</p>')
        elif kind == 'list_item':
            out.append(f'<li>{inner}</li>')
        elif kind == 'block_text':
            out.append(inner)
        elif kind == 'list':
            tag = 'ol' if t['attrs']['ordered'] else 'ul'
            out.append(f'<{tag}>{inner}</{tag}>')
        elif kind == 'table':
            out.append(f'<div class="r-tb"><table>{inner}</table></div>')
        elif kind == 'table_head':
            out.append('<thead><tr>' + ''.join(f'<th>{md_html(c["children"])}</th>' for c in t['children']) + '</tr></thead>')
        elif kind == 'table_body':
            out.append(f'<tbody>{inner}</tbody>')
        elif kind == 'table_row':
            out.append('<tr>' + ''.join(f'<td>{md_html(c["children"])}</td>' for c in t['children']) + '</tr>')
        elif kind == 'table_cell':
            out.append(inner)  # only reached while a table row collects its cells
        elif kind in {'linebreak', 'softbreak', 'blank_line'}:
            out.append(' ')
        else:
            raise ValueError(f'unsupported Markdown token: {kind}')
    return ''.join(out)


class Day:
    def __init__(self, tag, label, folder, build_dir):
        self.tag, self.label, self.folder, self.b = tag, label, folder, load_builder(folder)
        self.md = self.b.mistune.create_markdown(renderer='ast', plugins=['math', 'table'])
        colors = dict(re.findall(r'\\definecolor\{(\w+)\}\{HTML\}\{(\w+)\}', self.b.PREAMBLE))
        self.color = {k: '#' + colors.get(v, 'FFFFFF') if v != 'white' else '#ffffff'
                      for k, v in self.b.COLORS.items()}
        self.readings = self.b.read_readings()
        self.questions = self.b.read_questions()
        self.made, self.build_dir = {}, build_dir
        self.schematic_sizes = self.draw_schematics()

    def draw_schematics(self):
        """Each circuitikz drawing as its own SVG (pdftocairo keeps text as outlines)."""
        names = [n for n in self.b.used_figures(self.readings) if n in self.b.SCHEMATICS]
        if not names:
            return {}
        work = self.build_dir / self.tag
        work.mkdir()
        tex = (r'\documentclass[border=3pt,multi=page,11pt]{standalone}\usepackage{circuitikz}\begin{document}'
               + ''.join(r'\begin{page}' + self.b.tikz(n) + r'\end{page}' for n in names) + r'\end{document}')
        (work / 's.tex').write_text(tex, encoding='utf-8')
        run = subprocess.run(['xelatex', '--interaction=nonstopmode', '--halt-on-error', 's.tex'],
                             cwd=work, capture_output=True, text=True, errors='replace')
        if run.returncode:
            raise RuntimeError(run.stdout[-3000:])
        sizes = {}
        with self.b.fitz.open(work / 's.pdf') as pdf:
            for i, (name, page) in enumerate(zip(names, pdf), 1):
                target = FIG / f'{self.tag}-{name}.svg'
                subprocess.run(['pdftocairo', '-svg', '-f', str(i), '-l', str(i), str(work / 's.pdf'), str(target)], check=True)
                sizes[name] = (round(page.rect.width * 4 / 3), round(page.rect.height * 4 / 3))
        return sizes

    def panel(self, name):
        """Crop a picture panel from its design sheet exactly as the PDF builder does."""
        if name in self.made:
            return self.made[name]
        sheet_key, position = self.b.PANELS[name]
        sheet_file, grid = self.b.SHEETS[sheet_key]
        with Image.open(self.b.DESIGNS / sheet_file) as sheet:
            cw, ch = sheet.width // grid, sheet.height // grid
            left, top = (position % grid) * cw, (position // grid) * ch
            inset = self.b.CROP.get(name, self.b.INSET)
            dx, dy = int(cw * inset), int(ch * inset)
            img = sheet.crop((left + dx, top + dy, left + cw - dx, top + ch - dy)).convert('RGB')
        img.thumbnail((PANEL_PX, PANEL_PX))
        img.save(FIG / f'{self.tag}-{name}.webp', 'WEBP', quality=PANEL_Q, method=6)
        self.made[name] = img.size
        return img.size

    def label_html(self, tex):
        parts = re.split(r'(\$[^$]+\$)', tex)
        # braces make one group, so MathJax does not break a short label such as E - V_0
        return ''.join(r'\({' + E(p[1:-1]) + r'}\)' if p.startswith('$') else E(p.replace(r'\%', '%')) for p in parts)

    def pic(self, name, kind):
        if name in self.b.SCHEMATICS:
            w, h = self.schematic_sizes[name]
            return f'<img class="r-sch" src="fig/{self.tag}-{name}.svg" width="{w}" height="{h}" alt="" loading="lazy">'
        w, h = self.panel(name)
        labels = ''.join(
            f'<span class="r-lb" style="left:{x * 100:.1f}%;top:{y * 100:.1f}%;color:{self.color[c]}">{self.label_html(t)}</span>'
            for x, y, t, c in self.b.LABELS.get(name, []))
        return (f'<span class="r-pic" style="--ls:{LABEL_CQW[kind]}"><img src="fig/{self.tag}-{name}.webp" '
                f'width="{w}" height="{h}" alt="" loading="lazy">{labels}</span>')

    def notes_html(self, notes):
        out, end = [], 0
        for m in re.finditer(r'^@ (cue|example|figure|point|wide) ([\w-]+) \| (.+)$', notes, re.M):
            out.append(md_html(self.md(notes[end:m.start()])))
            kind, name, prose = m.groups()
            text = md_html(self.md(prose))
            if kind == 'point':
                out.append(f'<div class="r-pt r-pt-{name}"><b>{POINT[name]}</b>{text}</div>')
            elif kind == 'wide':
                out.append(f'<figure class="r-fw">{self.pic(name, "wide")}<figcaption>{text}</figcaption></figure>')
            elif kind in ('cue', 'example'):
                tag = '<b class="r-wex">Worked example</b>' if kind == 'example' else ''
                out.append(f'<div class="r-ill r-ill-{kind}">{self.pic(name, kind)}{tag}{text}</div>')
            else:
                raise ValueError(f'@ figure is not used in these readings: {name}')
            end = m.end()
        out.append(md_html(self.md(notes[end:])))
        return ''.join(out)

    def readings_html(self):
        result = []
        for i, r in enumerate(self.readings, 1):
            n = len(r.groups)
            head = f'<p class="r-rc">{E(r.course)} · {n} question{"s" if n != 1 else ""}</p>'
            qs = ''.join(questions_html(self.questions[(r.course, g)], self.b.wording) for g in r.groups)
            body = head + '<h3>Previous-year questions</h3>' + qs + self.notes_html(r.notes)
            result.append({'id': f'{self.tag}r{i}', 't': r.title, 'day': self.label, 'html': body})
        return result


def main():
    FIG.mkdir(exist_ok=True)
    for f in FIG.iterdir():
        if f.suffix in ('.webp', '.svg'):
            f.unlink()
    readings = []
    with TemporaryDirectory(prefix='theory-html-') as tmp:
        for tag, label, folder in DAYS:
            readings += Day(tag, label, folder, Path(tmp)).readings_html()
    json.dump(readings, open(HERE / 'theory_html.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    files = sorted(FIG.iterdir())
    text = sum(len(r['html'].encode()) for r in readings)
    print(f'{len(readings)} readings, {text // 1024} KB of HTML; {len(files)} figure files, '
          f'{sum(f.stat().st_size for f in files) // 1024} KB '
          f'({sum(f.suffix == ".svg" for f in files)} SVG, {sum(f.suffix == ".webp" for f in files)} WebP)')


if __name__ == '__main__':
    main()
