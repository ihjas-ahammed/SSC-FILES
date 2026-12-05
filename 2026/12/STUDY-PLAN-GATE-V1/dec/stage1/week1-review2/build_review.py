"""Build the A4 review editions from the five local review manuscripts."""
import argparse
import json
import os
import re
import subprocess
import tempfile
from html import escape
from pathlib import Path

import pymupdf as fitz
import markdown
from lxml import html as dom

ROOT = Path(__file__).resolve().parent
SOURCES = ROOT / "review_sources"
LAYOUT = SOURCES / "layout"
TITLE = "GATE DA Week 1 Weekend Review"
FIGURES = {"Q63_PLOT": "q63_plot.svg", "Q10_CHART": "q10_chart.svg",
           "TEACHING_COINS": "four-tosses.svg", "TEACHING_KNN": "teaching_knn.svg",
           "TEACHING_ASTAR": "teaching_astar.jpg", "TEACHING_BFSDFS": "teaching_bfsdfs.jpg"}
EXAM_PAGES = [[6,14,21,38],[15,1,3,15],[5,29,40,39],[3,18,26,28],[9,41,9,36]]


def markup(source):
    formulas = []
    def math(m):
        tex = (m[1] or m[2]).strip()
        tag = "div" if m[1] is not None else "span"
        formulas.append(f'<{tag} class="formula" data-tex="{escape(tex,quote=True)}"></{tag}>')
        return f'<{tag} data-formula="{len(formulas)-1}"></{tag}>'
    source = re.sub(r"\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$", math, source)
    source = re.sub(r"(?m)([^\n])\n(- |1\. )",r"\1\n\n\2",source)
    result = markdown.markdown(source, extensions=["tables","fenced_code","sane_lists"])
    return re.sub(r'<(span|div) data-formula="(\d+)"></\1>',lambda m:formulas[int(m[2])],result)


def pic(filename, alt="", cls="figure"):
    path = "review_sources/diagrams/" + filename
    assert (ROOT/path).is_file(), path
    return f'<figure class="{cls}"><img src="{path}" alt="{escape(alt,quote=True)}"></figure>'


def format_blocks(source):
    for key, filename in FIGURES.items():
        source = source.replace("{{"+key+"}}", pic(filename,key.replace("_"," ").lower(), "figure general"))
    # Lay out a row of sketches at a time, so the plates also fit a narrow column.
    source = source.replace("{{SKETCH_GRID}}", '\n\n'.join(
        '<div class="sketchrow">'+''.join(pic(f'sketch-{n}.svg',f'Sketch {n}') for n in range(i,i+2))+'</div>'
        for i in range(1,11,2)))
    source = re.sub(r'!\[([^\n]*)\]\((review_sources/diagrams/[^()]+)\)',lambda m:pic(Path(m[2]).name,m[1]),source)
    return markup(source)


def concepts(source, cues_used):
    parts = re.split(r"(?m)(?=^\*\*Worked example )",source)
    intro = dom.fragment_fromstring(format_blocks(parts[0]),create_parent="div")
    for par in intro.xpath('./p'):
        terms = [t.text_content().lower().replace(" ","-") for t in par.xpath('.//strong')]
        cues = [p for p in sorted((SOURCES/'term-cues').iterdir()) if p.stem in terms]
        if cues:
            par.set("class","definition")
            image = dom.fragment_fromstring(''.join(f'<img src="review_sources/term-cues/{p.name}" alt="{escape(p.stem.replace("-"," "))}">' for p in cues),create_parent="div")
            image.set("class","cue")
            text=dom.Element('div')
            text.text=par.text;par.text=None
            for child in list(par):text.append(child)
            par.tag='div';par.append(image);par.append(text)
            cues_used.update(p.name for p in cues)
    output=''.join(dom.tostring(x,encoding="unicode",method="html") for x in intro)
    for part in parts[1:]:
        body, figure = format_blocks(part).rsplit('<figure',1)
        output+=f'<div class="example"><div>{body}</div><figure{figure}</div>'
    return output


def book():
    lessons, keys = [], []
    cues=set(); questions=followups=flagged=examples=0
    for day in range(1,6):
        sections = re.split(r"(?m)^# ",(SOURCES/f'day{day}.md').read_text())[1:]
        for i, section in enumerate(sections):
            first, exam, similar, concept, practice = re.split(r"(?m)^## (?:Exam Question & Solution|Similar GATE-Style Question|Concept Review|Practice Review) *\n",section)
            num, title = first.splitlines()[0].split(" ",1)
            discipline, examref = re.search(r"Discipline:\*\* (.*?) · \*\*Source:\*\* (.+)",first).groups()
            paperpage=EXAM_PAGES[day-1][i]
            lesson_id = "reading-"+num
            header=f'<div class="readhead" id="{lesson_id}"><div class="over">Day {day} &nbsp;/&nbsp; {escape(discipline)}</div><h1><span>{num}</span> {escape(title)}</h1></div>'
            body = header+f'<h2>Exam question <small>{escape(examref)} · PDF p. {paperpage} · restated</small></h2>'+format_blocks(exam)
            prompt, answer = similar.split("**Answer check:**")
            body+=f'<h2 class="tryhead">Similar GATE-style question <a class="keyref" href="#key-{num}">Check</a></h2>'+format_blocks(prompt)
            body+='<h2>Concept review</h2>'+concepts(concept,cues)
            body+='<h2>Practice review</h2>'
            keys_html=f'<h2 class="keyhead" id="key-{num}">{num} &nbsp;{escape(title)}</h2><p class="answer"><b>GATE-style question</b> &nbsp;{markup(answer).removeprefix("<p>").removesuffix("</p>")}</p>'
            examples+=concept.count("**Worked example ")
            for q in re.split(r"(?m)^### Q",practice)[1:]:
                qid, qbody=q.split('\n',1)
                solved, independent=qbody.split("**Try independently:**")
                prompt, solution=solved.split("**Solution.**")
                prompt=prompt.strip().removeprefix("**Prompt.**").strip()
                body+=f'<h3 class="qhead">Q{qid} &nbsp; <span>Practice problem</span></h3>'+format_blocks(prompt)
                body+=format_blocks('**Solution.** '+solution.strip())
                body+='<h4>Try independently</h4>'
                follow = re.findall(r'(?m)^- \*\*([\d.]+)\*\* (.+?) \|\| (.+)$',independent)
                assert len(follow) in (1,4) and all(k==f'{qid}.{idx}' for idx,(k,_,_) in enumerate(follow,1)),(num,qid)
                flagged+=len(follow)==4;questions+=1;followups+=len(follow)
                for label, prob, check in follow:
                    body+=f'<div class="drill"><b>{label}</b><div>{markup(prob)}</div></div>'
                    keys_html+=f'<div class="drill answer"><b>{label}</b><div>{markup(check)}</div></div>'
            lessons.append(dict(num=num,title=title,body=body,id=lesson_id))
            keys.append(keys_html)
    assert (questions,flagged,followups,examples)==(86,39,203,68)
    assert cues=={p.name for p in (SOURCES/'term-cues').iterdir()},cues
    return lessons,keys


def render(args):
    lessons, keys=book()
    pages=''.join(f'<article data-id="{r["id"]}" data-label="{escape(r["num"]+"  "+r["title"])}">{r["body"]}</article>' for r in lessons)
    pages+='<article data-id="checks" data-label="Answer checks"><div class="readhead" id="checks"><div class="over">Practice companion</div><h1>Answer checks</h1></div>'+''.join(keys)+'</article>'
    contents=''
    for day in range(1,6):
        contents+=f'<section><h3>Day {day}</h3>'
        for r in lessons[(day-1)*4:day*4]:
            contents+=f'<a href="#{r["id"]}"><b>{r["num"]}</b><span>{escape(r["title"])}</span><i></i></a>'
        contents+='</section>'
    contents+='<a class="keylink" href="#checks"><span>Answer checks</span><i></i></a>'
    scratch_parent=ROOT/'.review-build'
    scratch_parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=scratch_parent) as folder:
        folder=Path(folder); env=os.environ.copy()
        short_temp = Path(f"/proc/{os.getpid()}/cwd") / folder.relative_to(ROOT) if Path.cwd()==ROOT else folder
        env.update(TMPDIR=str(short_temp),XDG_CACHE_HOME=str(folder/'cache'),XDG_CONFIG_HOME=str(folder/'config'))
        for two in (False,True):
            filename='review_textbook'+('_adapt' if two else '')
            html=folder/(filename+'.html')
            html.write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><base href="{ROOT.as_uri()}/"><title>{TITLE}</title>
<link rel="stylesheet" href="{(args.katex/'katex.min.css').resolve().as_uri()}"><script src="{(args.katex/'katex.min.js').resolve().as_uri()}"></script>
<style>{(LAYOUT/'print.css').read_text()}</style></head><body class="{'two' if two else 'one'}">
<main><section class="sheet cover"><div class="covertext"><div>DATA SCIENCE AND ARTIFICIAL INTELLIGENCE</div><h1>GATE DA<br>Week 1 Weekend Review</h1><p>Worked examples and practice</p></div></section>
<section class="sheet contents" id="contents"><div class="running"><b>GATE DA</b> &nbsp; / &nbsp; WEEK 1</div><div class="contentsbody"><div class="over">Weekend review</div><h1>Contents</h1><div class="toc">{contents}</div><p class="guide">Each reading opens with a past GATE question and its worked solution. Try the similar question on your own. For the independent practice, use the reading number and the drill label to find its check at the back.</p></div><footer><span>GATE DA Week 1 Weekend Review</span><b>2</b></footer></section></main>
<div id="store">{pages}</div></body></html>''')
            pdf=folder/(filename+'.pdf')
            mapping=folder/(filename+'.json')
            subprocess.run(['node',str(LAYOUT/'print.cjs'),str(args.playwright.resolve()),str(args.chrome),str(folder/'browser'),html.as_uri(),str(pdf),str(mapping)],env=env,check=True)
            nav=json.loads(mapping.read_text())
            with fitz.open(pdf) as doc:
                assert len(doc)==nav['pages']
                outline=[[1,'Contents',2]]
                for r in lessons:
                    p=nav['starts'][r['id']]
                    if r['num'].endswith('.1'):outline.append([1,'Day '+r['num'][0],p])
                    outline.append([2,r['num']+'  '+r['title'],p])
                outline.append([1,'Answer checks',nav['starts']['checks']])
                for r in lessons:outline.append([2,r['num']+'  '+r['title'],nav['starts']['key-'+r['num']]])
                doc.set_toc(outline)
                # Chromium exports file-URL anchors as external links. Replace them
                # with PDF destinations so navigation works away from the build folder.
                for page in doc:
                    for link in page.get_links():
                        href=link.get('file',link.get('uri',''))
                        if '#' not in href:
                            continue
                        target=href.rsplit('#',1)[1]
                        dest,x,y=nav['positions'][target]
                        page.update_link(dict(kind=fitz.LINK_GOTO,xref=link['xref'],
                                              page=dest-1,to=fitz.Point(x,y),
                                              **{'from':link['from']}))
                doc.set_metadata({**doc.metadata,'title':TITLE,'subject':'Week 1 readings, worked solutions and independent practice'})
                output=ROOT/(filename+'.pdf')
                doc.save(output,garbage=4,deflate=True,use_objstms=1)
                print(f'{output.name}: {len(doc)} pages; {output.stat().st_size:,} bytes',flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--katex',type=Path,required=True)
    parser.add_argument('--playwright',type=Path,required=True)
    parser.add_argument('--chrome',type=Path,default=Path('/usr/bin/google-chrome-stable'))
    render(parser.parse_args())
