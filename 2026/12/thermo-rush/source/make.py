#!/usr/bin/env python3
"""Merge the content files into content.json and build the app.

Usage:  python3 make.py            -> content.json and ../index.html
        python3 make.py --pdf      -> also ../Thermo_Module_1_QA.pdf (needs LaTeX, see qa_pdf.py)
"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figures
from content.dsl import QA
from content import bank_1, bank_2, topics

CONFIG = {
    'title': 'Thermo Rush', 'logo': 'ΔU', 'logoNote': '', 'key': 'thermoRush.phy6cj304.m1.v1', 'boss': 'Caloric',
    'intro': 'I’m Dee, half hot and half cold. We have {n} ideas and 58 exam questions, and one day. Set your exam time, then press the red button.',
    'search': 'A one-day exam-eve study game for PHY6CJ 304 Thermodynamics, Module 1 (zeroth law and first law). Theory cards with figures, recall lessons, and long answers that unlock step by step. Every question from the question bank is included.',
    'cram': True, 'math': 'katex', 'offline': True, 'codes': {'S': 'A', 'P': 'B', 'E': 'C'},
    'pace': 120 / 70, 'total': 70,
    'pattern': {'S': 'In the exam: 10 asked, ceiling 24 marks.', 'P': 'In the exam: 8 asked, ceiling 36 marks.', 'E': 'In the exam: answer one, 10 marks.'},
    'pdf': 'Thermo_Module_1_QA.pdf',
    'ranks': [[0, '0 K, absolute zero'], [150, '4 K, liquid helium'], [450, '195 K, dry ice'], [900, '273.16 K, triple point'], [1500, '373 K, boiling water'], [2300, '1337 K, molten gold'], [3400, '5772 K, Sun’s surface']],
    'badges': {'first': {'s': 'ΔT', 'n': 'First spark'}, 'chain': {'s': '5×', 'n': 'Warming up'}, 'crit': {'s': '10×', 'n': 'Boiling point'}, 'light': {'s': '4 s', 'n': 'Flash point'},
               'magic': {'s': 'μ=0', 'n': 'Frictionless'}, 'bare': {'s': 'Au', 'n': 'Pure gold'}, 'ignite': {'s': '1500', 'n': 'Ignition'}, 'half': {'s': '⇄', 'n': 'Fully reversible', 'd': '80% on a long answer from memory'}},
    'words': {'ok': ['Right!', 'Nailed it!', 'Locked in!', 'Spot on!'], 'miss': 'Not yet'},
}


def content():
    order = {'S': 0, 'P': 1, 'E': 2}
    qa = {k: QA[k] for k in sorted(QA, key=lambda c: (order[c[0]], int(c[1:])))}
    used = {c.get('f') for c in topics.CARDS + topics.CONCEPTS + list(qa.values())}
    figs = {k: v['s'] for k, v in figures.F.items() if k in used}
    missing = used - set(figs) - {None}
    assert not missing, f'figures not drawn: {missing}'
    cards = [{k: v for k, v in c.items() if v is not None} for c in topics.CARDS]
    return {'config': CONFIG, 'units': topics.UNITS, 'concepts': topics.CONCEPTS, 'cards': cards, 'figs': figs, 'qa': qa, 'match': topics.MATCH}


if __name__ == '__main__':
    out = os.path.join(HERE, 'content.json')
    json.dump(content(), open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('content.json written')
    # The engine: engine/ inside this project, or a skill checkout named in GAMIFY_DUO.
    eng = os.environ.get('GAMIFY_DUO') or os.path.join(HERE, 'engine')
    subprocess.run(['node', os.path.join(eng, 'scripts', 'validate.js'), out], check=True)
    subprocess.run([sys.executable, os.path.join(eng, 'scripts', 'build.py'), out, os.path.join(HERE, '..', 'index.html')], check=True)
    if '--pdf' in sys.argv:
        subprocess.run([sys.executable, os.path.join(HERE, 'qa_pdf.py')], check=True)
