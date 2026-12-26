"""Tiny helpers the content files use. Everything is collected into the module-level tables below."""
QA = {}        # code -> question record, in the order the content files add them


def st(m, r, p, a, o, h, n=None):
    """One step of a long answer: marks, unlocked line, small question, right answer, wrong answers, clue.
    With n=[min, max] the answer is typed as a number instead of picked."""
    s = {'m': m, 'r': r, 'p': p, 'a': a, 'h': h}
    if n:
        s['n'] = n
    else:
        s['o'] = o
    return s


def S(num, unit, q, points, fig=None):
    """A Part A question: three points, one mark each."""
    code = f'S{num}'
    assert code not in QA, code
    QA[code] = {'u': unit, 'q': q, 'pts': [{'m': 1, 'r': r} for r in points]}
    if fig:
        QA[code]['f'] = fig


def L(code, unit, q, steps, fig=None, covers=None, first=False):
    """A Part B (P..) or Part C (E..) question, unlocked step by step.
    first=True shows the figure from the start; otherwise it opens with the last line, because it gives answers away."""
    assert code not in QA, code
    QA[code] = {'u': unit, 'q': q, 'pts': steps}
    if fig:
        QA[code]['f'] = fig
    if first:
        QA[code]['ff'] = 1
    if covers:
        QA[code]['cov'] = covers


def same(num, unit, q, other, note):
    """A Part A question the paper repeats word for word: the PDF prints a short answer and points to the first one."""
    code = f'S{num}'
    QA[code] = {'u': unit, 'q': q, 'pts': QA[other]['pts'], 'same': other, 'note': note}
    if 'f' in QA[other]:
        QA[code]['f'] = QA[other]['f']
