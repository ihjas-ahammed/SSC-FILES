"""The question engine of the Week 4 review.

One question = one function. It takes numbers, works out the truth of every option by code and returns
    (stem, options, hint, solution)     options: [(text, True or False), ..] for MCQ and MSQ, a number (or (value, lo, hi),
                                        or a list, or ("ordered", a, b)) for NAT
The original and its twin are the same function with other numbers. The engine orders the options so that the keys spread over
(A)-(D); <0>, <1>, .. in a solution stand for the printed letter of option 0, 1, ..; "Answer (X)" is added by the engine.
"""
import random

Q = {}          # name -> dict(kind, label, fn, args, twin)
PAPER = {}      # set number -> [dict(fn, args)]


def q(kind, label, args, twin):
    def deco(fn):
        if fn.__name__ in Q:
            raise SystemExit("two questions are called " + fn.__name__)
        Q[fn.__name__] = dict(kind=kind, label=label, fn=fn, args=args, twin=twin, name=fn.__name__)
        return fn
    return deco


def paper(k, *args):
    def deco(fn):
        PAPER.setdefault(k, []).append(dict(fn=fn, args=args, name=fn.__name__))
        return fn
    return deco


class Spread:
    """Gives the key letter that was used least so far; ties by a fixed random order."""

    def __init__(self, seed):
        self.n = dict.fromkeys("ABCD", 0)
        self.r = random.Random(seed)

    def order(self, truth, name):
        idx = list(range(4))
        if sum(truth) == 1:
            low = min(self.n.values())
            letter = self.r.choice([x for x in "ABCD" if self.n[x] == low])
            self.n[letter] += 1
            rest = [i for i in idx if not truth[i]]
            self.r.shuffle(rest)
            rest.insert("ABCD".index(letter), truth.index(True))
            return rest
        self.r.shuffle(idx)
        return idx


def number(v):
    from fractions import Fraction
    if isinstance(v, Fraction):
        v = int(v) if v.denominator == 1 else float(v)
    if isinstance(v, float):
        v = round(v, 6)
        v = int(v) if v == int(v) else v
    return str(v)


def make(kind, name, fn, args, spread):
    """-> dict(stem, opts [(letter, text)], key, hint, sol)"""
    got = fn(*args)
    if len(got) == 3:                                   # a paper question has no hint
        got = (got[0], got[1], "", got[2])
    if len(got) != 4:
        raise SystemExit("%s returns %d parts" % (name, len(got)))
    stem, opts, hint, sol = got
    stem, sol, hint = stem.strip(), " ".join(sol.split()) if "```" not in sol else sol, " ".join(hint.split())
    if kind == "NAT":
        if isinstance(opts, tuple) and opts[0] == "ordered":
            key, extra = ",".join(map(number, opts[1:])), "ordered"
        elif isinstance(opts, list):
            key, extra = ",".join(map(number, sorted(opts))), ""
        elif isinstance(opts, tuple):
            key, extra = "%s(%sto%s)" % tuple(opts if isinstance(opts[0], str) else map(number, opts)), ""
        else:
            key, extra = number(opts), ""
        return dict(stem=stem, opts=[], key=key, hint=hint, sol=sol, extra=extra)
    truth = [bool(t) for _, t in opts]
    if len(opts) != 4 or len({t for t, _ in opts}) != 4:
        raise SystemExit("%s %r: needs four different options, has %s" % (name, args, [t for t, _ in opts]))
    if kind == "MCQ" and sum(truth) != 1:
        raise SystemExit("%s %r: an MCQ with %d right options: %s" % (name, args, sum(truth), opts))
    if kind == "MSQ" and sum(truth) == 0:
        raise SystemExit("%s %r: an MSQ without a right option" % (name, args))
    order = spread.order(truth, name)
    let = {i: "ABCD"[k] for k, i in enumerate(order)}
    for i in range(4):
        sol = sol.replace("<%d>" % i, "(%s)" % let[i])
        hint = hint.replace("<%d>" % i, "(%s)" % let[i])
    key = "".join(sorted(let[i] for i in range(4) if truth[i]))
    # an MSQ explains its options in the printed order when each has its own step
    say = " Answer **%s**." % ", ".join("(%s)" % x for x in key)
    sol = sol.replace("\n\n```", say + "\n\n```", 1) if "```" in sol else sol + say
    return dict(stem=stem, opts=[(let[i], str(opts[i][0])) for i in order], key=key, hint=hint, sol=sol, extra="")
