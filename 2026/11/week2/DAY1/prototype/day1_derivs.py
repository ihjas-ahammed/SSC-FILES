"""Animated derivations for the Week 2 Day 1 page (SSC-V7 derivation player format).
make_day1.py imports DERIVS from here and writes it as window.DERIVS."""

def ask(q, options, answer, why):
    return {"q": q, "options": options, "answer": answer, "why": why}

DERIVS = {
  "hcflcm": {
    "title": r"Why \(\text{HCF}\times\text{LCM}=\) product of the two numbers",
    "marks": "short-cut 03",
    "result": r"\text{HCF}\times\text{LCM}=a\times b",
    "steps": [
      {"tex": r"a=h\,p,\qquad b=h\,q,\qquad \text{HCF}(p,q)=1", "phase": "Take out the HCF",
       "move": {"type": "define", "label": r"Write both numbers with their HCF \(h\) taken out"}},
      {"tex": r"\text{LCM}(a,b)=h\,p\,q",
       "move": {"type": "identity", "label": "Every prime factor once, at its highest power"},
       "ask": ask(r"Why is the LCM \(h\,p\,q\) and not \(h\cdot h\,p\,q\)?",
                  [r"\(h\) is common to both numbers, so it is needed once; \(p\) and \(q\) share no factor",
                   r"because \(p\) and \(q\) are primes", r"because the LCM is always less than \(a\)", r"because \(h=1\)"], 0,
                  r"A common multiple must contain \(hp\) and \(hq\). Since \(p\) and \(q\) have no common factor, the smallest such number is \(h\,p\,q\).")},
      {"tex": r"\text{HCF}\times\text{LCM}=h\cdot h\,p\,q", "phase": "Multiply",
       "move": {"type": "multiply", "by": "h", "label": r"Multiply by the HCF \(h\)"}},
      {"tex": r"\text{HCF}\times\text{LCM}=(h\,p)(h\,q)", "move": {"type": "rearrange", "label": "Regroup the four factors"}},
      {"tex": r"\text{HCF}\times\text{LCM}=a\times b", "move": {"type": "substitute", "label": r"\(hp=a\) and \(hq=b\)"}},
      {"tex": r"\text{other}=\frac{\text{HCF}\times\text{LCM}}{\text{first}}=\frac{63\times1260}{315}=252", "phase": "Use it (Illustration 14)",
       "move": {"type": "evaluate", "label": "HCF 63, LCM 1260, one number 315"},
       "ask": ask("HCF 63, LCM 1260, one number 315. What is the other number?", ["252", "315", "20", "1323"], 0,
                  r"\(63\times1260=79380\) and \(79380\div315=252\).")}
    ]
  },
  "remk": {
    "title": r"Least number with remainders \(a,b,c\) when \(x-a=y-b=z-c=k\)",
    "marks": "short-cut 07",
    "result": r"N=\text{LCM}(x,y,z)-k",
    "steps": [
      {"tex": r"N=36q_1+25=48q_2+37=64q_3+53", "phase": "Illustration 18",
       "move": {"type": "define", "label": "Divisors 36, 48, 64 leave remainders 25, 37, 53"}},
      {"tex": r"36-25=48-37=64-53=11=k", "move": {"type": "identity", "label": "Each divisor minus its remainder"}},
      {"tex": r"N+11=36(q_1+1)=48(q_2+1)=64(q_3+1)",
       "move": {"type": "add", "by": "11", "label": r"Add \(k=11\) to every form"},
       "ask": ask("What must be added to N so that it becomes divisible by all three divisors?",
                  ["11 (divisor − remainder, the same for each)", "25", "the LCM", "the HCF"], 0,
                  r"\(36q_1+25+11=36q_1+36=36(q_1+1)\), and the same for 48 and 64.")},
      {"tex": r"N+11=\text{LCM}(36,48,64)=2^6\cdot3^2=576", "phase": "Least value",
       "move": {"type": "identity", "label": "Least common multiple gives the least N"}},
      {"tex": r"N=576-11=565", "move": {"type": "subtract", "by": "11"},
       "ask": ask("So the least number is", ["565", "587", "576", "553"], 0, r"\(565=36\cdot15+25=48\cdot11+37=64\cdot8+53\).")}
    ]
  },
  "cosine": {
    "title": r"The angle between two vectors: \(\cos\theta=\dfrac{v\cdot w}{\|v\|\,\|w\|}\)",
    "marks": "§1.2",
    "result": r"\cos\theta=\frac{v\cdot w}{\|v\|\|w\|}",
    "steps": [
      {"tex": r"\|v-w\|^2=\|v\|^2+\|w\|^2-2\|v\|\|w\|\cos\theta", "phase": "Law of cosines",
       "move": {"type": "identity", "label": r"Triangle with sides \(v\), \(w\) and \(v-w\)"}},
      {"tex": r"(v-w)\cdot(v-w)=\|v\|^2+\|w\|^2-2\|v\|\|w\|\cos\theta",
       "move": {"type": "substitute", "label": r"Length squared is a dot product: \(\|u\|^2=u\cdot u\)"},
       "ask": ask(r"How do you write \(\|v-w\|^2\) without the length sign?",
                  [r"\((v-w)\cdot(v-w)\)", r"\(\|v\|^2-\|w\|^2\)", r"\(v\cdot w\)", r"\(\|v\|-\|w\|\)"], 0,
                  r"For any vector \(u\), \(\|u\|^2=u\cdot u\). Here \(u=v-w\).")},
      {"tex": r"v\cdot v-2\,v\cdot w+w\cdot w=\|v\|^2+\|w\|^2-2\|v\|\|w\|\cos\theta", "move": {"type": "expand"}},
      {"tex": r"-2\,v\cdot w=-2\|v\|\|w\|\cos\theta",
       "move": {"type": "cancel", "label": r"Cancel \(v\cdot v=\|v\|^2\) and \(w\cdot w=\|w\|^2\)"}},
      {"tex": r"v\cdot w=\|v\|\|w\|\cos\theta", "move": {"type": "divide", "by": "-2"}},
      {"tex": r"\cos\theta=\frac{v\cdot w}{\|v\|\|w\|}", "phase": "Angle formula", "move": {"type": "divide", "by": r"\|v\|\|w\|"}},
      {"tex": r"|v\cdot w|\le\|v\|\|w\|", "move": {"type": "identity", "label": r"Schwarz inequality, because \(|\cos\theta|\le1\)"},
       "ask": ask(r"Why can \(|v\cdot w|\) never be more than \(\|v\|\|w\|\)?",
                  [r"because \(|\cos\theta|\le1\)", "because dot products are positive", "because the vectors are unit vectors", "because of the triangle inequality only"], 0,
                  r"\(v\cdot w=\|v\|\|w\|\cos\theta\) and the cosine lies between \(-1\) and \(1\). Equality holds when \(w=cv\).")},
      {"tex": r"v=(3,4),\ w=(4,3):\quad\cos\theta=\frac{24}{5\cdot5}=\frac{24}{25}", "phase": "Worked Example 1.2 A",
       "move": {"type": "evaluate", "label": r"\(v\cdot w=12+12=24\), \(\|v\|=\|w\|=5\)"}}
    ]
  },
  "lu": {
    "title": r"Elimination is factorization: \(A=LU\)",
    "marks": "§2.6",
    "result": r"A=LU,\ \det A=4",
    "steps": [
      {"tex": r"A=\begin{bmatrix}2&1&0\\1&2&1\\0&1&2\end{bmatrix}", "phase": "Example 1 of §2.6", "move": {"type": "define", "label": "Start"}},
      {"tex": r"\begin{bmatrix}2&1&0\\0&\tfrac32&1\\0&1&2\end{bmatrix}",
       "move": {"type": "subtract", "label": r"Row 2 \(-\tfrac12\) row 1, so \(\ell_{21}=\tfrac12\)"},
       "ask": ask(r"Which multiplier \(\ell_{21}\) clears the entry 1 below the pivot 2?", [r"\(\tfrac12\)", r"\(2\)", r"\(1\)", r"\(-\tfrac12\)"], 0,
                  r"\(\ell_{21}=\dfrac{\text{entry to clear}}{\text{pivot}}=\dfrac12\).")},
      {"tex": r"\ell_{31}=0", "move": {"type": "identity", "label": r"Entry \((3,1)\) is already zero"}},
      {"tex": r"U=\begin{bmatrix}2&1&0\\0&\tfrac32&1\\0&0&\tfrac43\end{bmatrix}",
       "move": {"type": "subtract", "label": r"Row 3 \(-\tfrac23\) row 2, so \(\ell_{32}=\tfrac23\)"},
       "ask": ask(r"The second pivot is \(\tfrac32\). Which multiplier clears the 1 below it?", [r"\(\tfrac23\)", r"\(\tfrac32\)", r"\(1\)", r"\(\tfrac13\)"], 0,
                  r"\(1\div\tfrac32=\tfrac23\). The new pivot is \(2-\tfrac23\cdot1=\tfrac43\).")},
      {"tex": r"L=\begin{bmatrix}1&0&0\\\tfrac12&1&0\\0&\tfrac23&1\end{bmatrix}", "phase": "Collect L",
       "move": {"type": "identity", "label": r"Each multiplier \(\ell_{ij}\) goes straight into position \((i,j)\)"}},
      {"tex": r"A=\begin{bmatrix}1&0&0\\\tfrac12&1&0\\0&\tfrac23&1\end{bmatrix}\begin{bmatrix}2&1&0\\0&\tfrac32&1\\0&0&\tfrac43\end{bmatrix}", "move": {"type": "combine", "label": r"\(A=LU\)"}},
      {"tex": r"\det A=2\cdot\tfrac32\cdot\tfrac43=4", "phase": "Bonus",
       "move": {"type": "evaluate", "label": "det = product of the pivots (no row exchange)"}}
    ]
  },
  "det2": {
    "title": r"\(2\times2\) determinant from elimination",
    "marks": "§5.1",
    "result": r"\det A=ad-bc",
    "steps": [
      {"tex": r"A=\begin{bmatrix}a&b\\c&d\end{bmatrix},\quad a\ne0", "move": {"type": "define", "label": "Start"}},
      {"tex": r"\begin{bmatrix}a&b\\0&d-\tfrac{c}{a}b\end{bmatrix}",
       "move": {"type": "subtract", "label": r"Row 2 \(-\tfrac{c}{a}\) row 1"},
       "ask": ask("Does subtracting a multiple of one row from another change the determinant?",
                  ["no (property 5)", "yes, it changes sign", "yes, it multiplies det by c/a", "only when a is negative"], 0,
                  "Property 5: subtracting a multiple of one row from another row leaves det A unchanged.")},
      {"tex": r"\det A=a\left(d-\frac{c\,b}{a}\right)", "move": {"type": "identity", "label": "Triangular: det = product of the diagonal (the pivots)"}},
      {"tex": r"\det A=ad-bc", "move": {"type": "expand"}}
    ]
  }
}
