"""Exam stems whose given data go in an expression box (one item per line, aligned at "=").

Key: (paper, question number). Value: a sequence of parts in printed order. A string is
sentence text; a list of (left, right) pairs is one expression box. Wording, values, units
and the papers' own spellings ("Mev", "1.2 f", "Kg") are transcribed from the local exam
HTML as printed; only the layout changes. Every question whose stem lists given values is
here (checked against all 88 paper questions).
"""

LI7 = [
    "Given the following isotopic masses",
    [(r"\({}_3\mathrm{Li}^7\)", r"7.016004"),
     (r"\({}_3\mathrm{Li}^6\)", r"6.015125"),
     (r"\({}_0n^1\)", r"1.008665.")],
    r"Calculate the binding energy of neutron in \({}_3\mathrm{Li}^7\) nucleus. "
    r"Express the result in \textit{u}, MeV and Joules.",
]

Z0_ODD = [(r"Z", r"\(\left[\dfrac{\mathrm{A}}{0.015\,\mathrm{A}^{2/3}+2}\right]\)")]
A3A4 = [(r"\(a_3\)", r"0.58 Mev"), (r"\(a_4\)", r"19.3 Mev.")]

STEMS = {
    ("C 60057", "30"): [
        r"Find out the contributions of coulomb energy and surface energy for the nucleus "
        r"\({}_{92}\mathrm U^{235}\) nucleus. Given",
        [(r"\(\left(\dfrac{1}{4\pi\varepsilon_0}\right)\)", r"\(8.9\times10^{9}\) NM\textsuperscript{2}C\textsuperscript{2}"),
         (r"\(a_3\)", r"\(-16.8\) MeV"),
         (r"\(R_0\)", r"1.2 f.")],
    ],
    ("C 80283", "26"): [
        r"Show that for a most stable isobar of a nucleus having odd mass number A, the atomic number Z is given by, "
        r"the constants in the semi empirical",
        Z0_ODD,
        r"the constants in the semi empirical mass formula",
        A3A4,
    ],
    ("PHY3C10-2019", "22"): [
        r"Show that for a most stable isobar of a nucleus having odd mass number A, the atomic number Z is given by,",
        Z0_ODD,
        r"the constants in the semiempirical mass formula",
        A3A4,
    ],
    ("C 2227", "25"): [
        r"Calculate the force and acceleration of an \(\alpha\) particle when it is at a distance of "
        r"\(6.9\times10^{-15}\) from the surface of the gold nucleus.",
        [(r"Nuclear radius", r"\(6.9\times10^{-15}\) m"),
         (r"Mass of the \(\alpha\) particle", r"\(6.7\times10^{-27}\) Kg"),
         (r"Charge of the electron", r"\(1.6\times10^{-19}\) C"),
         (r"Atomic No. of gold", r"79.")],
    ],
    ("D 120206", "14"): LI7,
    ("C 2227", "23"): LI7,
    ("D 11689", "13"): [
        r"From the known masses of \(^{15}\)O and \(^{15}\)N, compute the difference in binding energy. "
        r"Assuming this difference to arise from the difference in coulomb energy, Compute the nuclear radius of "
        r"\(^{15}\)O and \(^{15}\)N.",
        [(r"Mass of proton", r"1.00727647 a.m.u."),
         (r"Mass of neutron", r"1.0086654 a.m.u."),
         (r"Mass of \(^{15}\)O", r"15.0030654 a.m.u."),
         (r"Mass of \(^{15}\)N", r"15.004890 a.m.u.")],
    ],
    ("D 31198", "14"): [
        r"Using semi empirical mass formula, find the most stable isobar for a nucleus having A = 43. Give",
        [(r"coulomb energy coefficient \(a_c\)", r"0.583 MeV"),
         (r"asymmetry energy coefficient \(a_{\rm sym}\)", r"19.3 MeV.")],
    ],
    ("PHY3C10-2019", "20"): [
        r"Calculate the binding energy and average binding energy per nucleon of \({}_{15}\mathrm P^{31}\) of mass",
        [(r"\({}_{15}\mathrm P^{31}\)", r"30.9737634.")],
    ],
}


def stem_tex(parts):
    out = []
    for part in parts:
        if isinstance(part, str):
            out.append(r"\par " + part)
        else:
            out.append(r"\ExprBox{" + r" \\ ".join(f"{left} & {right}" for left, right in part) + "}")
    return "".join(out)[4:]
