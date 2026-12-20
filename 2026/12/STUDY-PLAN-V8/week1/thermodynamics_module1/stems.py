"""Exam stems whose given data go in an expression box (one item per line, aligned at "=").

Key: (paper, question number). Value: a sequence of parts in printed order. A string is
sentence text; a list of (left, right) pairs is one expression box. Wording, values and units
are transcribed from the local exam HTML as printed; only the layout changes. Every question
of the 127 whose stem lists two or more given values is here. One change: D 12653 Q.17 reads
"lg of water" in the local HTML, a transcription of "1 g"; it is printed as "1 g" (see the index).
"""

STEMS = {
    ("C 20658", "16"): [
        r"The pressure of 10 g of copper is increased at ice point from 0 to 1000 times the "
        r"atmospheric pressure. Calculate the work done. Given",
        [(r"density of copper", r"8930 kgm\textsuperscript{\ensuremath{-}3}"),
         (r"isothermal compressibility", r"\(7.16\times10^{-12}\) Pa\textsuperscript{\ensuremath{-}1}.")],
    ],
    ("C 40625", "17"): [
        r"A mass of mercury at standard atmospheric pressure and a temperature of 25\,\ensuremath{{}^\circ}C "
        r"is kept at constant volume. If the temperature is raised to 27\ensuremath{{}^\circ}C, what will be "
        r"the final pressure ? For mercury,",
        [(r"volume expansivity", r"\(1.81\times10^{-4}\) K\textsuperscript{\ensuremath{-}1}"),
         (r"isothermal compressibility", r"\(4.01\times10^{-11}\) Pa\textsuperscript{\ensuremath{-}1}.")],
    ],
    ("D 12653", "17"): [
        r"1 g of water at 100\ensuremath{{}^\circ}C is boiled at a pressure of 1 atm to steam at the same "
        r"temperature. If",
        [(r"specific latent heat of steam", r"\(226\times10^{4}\) J/kg"),
         (r"specific volume of water at 100\ensuremath{{}^\circ}C", r"1 cm\textsuperscript{3}/g"),
         (r"specific volume of steam at 100\ensuremath{{}^\circ}C", r"1671 cm\textsuperscript{3}/g,")],
        r"determine the work done and increase in internal energy in the process.",
    ],
    ("C 80281", "26"): [
        r"A quantity of air at 27\ensuremath{{}^\circ}C is suddenly compressed to half its original volume. "
        r"Find the final pressure and temperature. (Given",
        [(r"\textit{y}", r"1.4"), (r"2\textsuperscript{1.4}", r"2.64).")],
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
