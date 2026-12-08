"""Vector teaching diagrams used in both Day 1 editions."""
from html import escape
from math import cos, exp, sin


BLUE = "#203b83"
RUST = "#a14832"
INK = "#233147"
SAGE = "#dae7dd"
PAPER = "#f5f6ef"


def line(x1, y1, x2, y2, color=INK, dash=""):
    pattern = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2"{pattern}/>'


def poly(points, color=BLUE, fill="none"):
    coordinates = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    return f'<polyline points="{coordinates}" stroke="{color}" stroke-width="2.7" fill="{fill}" stroke-linejoin="round"/>'


def label(x, y, value, color=INK, size=13, anchor="middle"):
    return (f'<text x="{x}" y="{y}" font-family="Arial" font-size="{size}"'
            f' font-weight="600" fill="{color}" text-anchor="{anchor}">{escape(value)}</text>')


def box(x, y, width, height, fill=SAGE, stroke=INK):
    return (f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="3"'
            f' fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')


def dot(x, y, fill=RUST):
    return f'<circle cx="{x}" cy="{y}" r="4" fill="{fill}"/>'


def arrow(x1, y1, x2, y2, color=BLUE):
    from math import atan2, cos, sin

    theta = atan2(y2 - y1, x2 - x1)
    tip = [(x2 - 8*cos(theta + offset), y2 - 8*sin(theta + offset)) for offset in (0.5, -0.5)]
    return line(x1, y1, x2, y2, color) + poly([tip[0], (x2, y2), tip[1]], color)


def axes(xlabel, ylabel):
    return arrow(32, 91, 204, 91, INK) + arrow(32, 91, 32, 12, INK) + label(202, 111, xlabel) + label(16, 20, ylabel)


def step():
    return (axes("x", "V") + poly([(34, 83), (112, 83), (112, 55), (192, 55)])
            + line(34, 33, 192, 33, RUST, "4 3") + label(180, 27, "E", RUST)
            + label(174, 49, "V₀", BLUE) + arrow(46, 67, 95, 67) + arrow(94, 73, 57, 73, RUST)
            + arrow(127, 69, 181, 69) + label(111, 110, "0"))


def barrier():
    edge = 14 * exp(-59 / 38)
    incident = [(x, 72 - 14 * cos((x - 78) / 4.2)) for x in range(22, 78)]
    evanescent = [(x, 72 - 14 * exp(-(x - 78) / 38)) for x in range(78, 137)]
    transmitted = [(x, 72 - edge * cos((x - 137) / 4.2)) for x in range(137, 204)]
    return (box(78, 28, 59, 64) + line(15, 92, 205, 92) + poly(incident + evanescent + transmitted)
            + label(108, 22, "barrier") + label(40, 109, "incident") + label(176, 109, "transmitted"))


def phase(clipped=False):
    samples = range(24, 203)
    value = lambda x: sin((x-30)/14)
    first = poly([(x, 36-12*value(x)) for x in samples])
    output = poly([(x, 80+ (max(-9, min(9, 15*value(x))) if clipped else 15*value(x))) for x in samples], RUST)
    return (line(22, 36, 204, 36, INK, "3 3") + line(22, 80, 204, 80, INK, "3 3")
            + first + output + label(48, 17, "input", BLUE) + label(54, 112, "clipped" if clipped else "output", RUST))


def load(worked=False):
    return (arrow(32, 91, 210, 91, INK) + arrow(32, 91, 32, 12, INK)
            + label(17, 34, "IC") + label(207, 80, "VCE", anchor="end")
            + poly([(33, 28), (183, 91)]) + dot(93, 53)
            + line(93, 53, 93, 90, RUST, "3 3") + line(34, 53, 93, 53, RUST, "3 3")
            + label(109, 46, "Q", RUST) + label(180, 108, "10 V" if worked else "cutoff")
            + label(65, 19, "2 mA" if worked else "saturation"))


def parallel():
    return (dot(110, 18) + line(63, 22, 158, 22) + line(63, 22, 63, 43) + line(158, 22, 158, 43)
            + box(40, 43, 46, 28) + box(135, 43, 46, 28) + label(63, 62, "RC")
            + label(158, 62, "RL") + line(63, 71, 63, 90) + line(158, 71, 158, 90)
            + line(63, 90, 158, 90) + line(103, 93, 118, 93) + label(110, 112, "AC ground"))


def response():
    return (axes("log f", "gain") + poly([(34, 86), (52, 67), (70, 45), (95, 31), (143, 31), (161, 45), (182, 71), (199, 86)])
            + line(70, 45, 70, 92, RUST, "3 3") + line(161, 45, 161, 92, RUST, "3 3")
            + line(33, 45, 161, 45, RUST, "3 3") + label(136, 19, "midband") + label(70, 109, "fL") + label(160, 109, "fH"))


def cascade():
    return (arrow(14, 60, 47, 60) + box(49, 39, 48, 42) + arrow(99, 60, 125, 60) + box(128, 39, 49, 42)
            + arrow(180, 60, 207, 60) + label(72, 65, "× 8") + label(153, 65, "× 5")
            + label(112, 108, "cascade × 40"))


def feedback(positive=False):
    return (arrow(11, 39, 42, 39) + box(43, 25, 28, 29, PAPER) + label(57, 44, "+" if positive else "−", RUST)
            + arrow(72, 39, 107, 39) + box(110, 25, 44, 29) + label(132, 44, "A")
            + arrow(156, 39, 207, 39) + dot(183, 39) + line(183, 41, 183, 84)
            + arrow(182, 84, 150, 84) + box(107, 72, 40, 24, PAPER)
            + label(127, 90, "β" if positive else "m") + line(106, 84, 57, 84) + arrow(57, 83, 57, 56)
            + label(177, 113, "return path", RUST))


def colpitts():
    coil = poly([(42+3*i, 22+9*abs(sin(i*0.52))) for i in range(44)])
    return (line(23, 22, 43, 22) + coil + line(170, 22, 194, 22) + line(23, 22, 23, 79)
            + line(194, 22, 194, 79) + line(23, 79, 62, 79) + line(75, 79, 144, 79)
            + line(157, 79, 194, 79) + "".join(line(x, 64, x, 93) for x in [62, 75, 144, 157])
            + dot(110, 79) + arrow(110, 83, 110, 111, RUST) + label(106, 17, "L")
            + label(67, 111, "C₁") + label(153, 111, "C₂"))


def equilibrium():
    return (box(13, 27, 54, 31) + box(153, 27, 54, 31) + box(83, 80, 54, 31, PAPER)
            + label(40, 48, "A") + label(179, 48, "B") + label(110, 102, "C")
            + arrow(64, 59, 96, 79) + arrow(154, 59, 123, 79) + line(68, 42, 152, 42, RUST, "4 4")
            + label(110, 34, "same T", RUST))


def piston():
    return (box(20, 34, 65, 65, PAPER) + box(135, 34, 65, 65, PAPER)
            + box(22, 57, 61, 40) + box(137, 74, 61, 23) + box(42, 40, 20, 12, INK)
            + box(154, 55, 25, 13, INK) + arrow(88, 64, 132, 64, RUST)
            + label(53, 115, "before") + label(167, 115, "after"))


def ensembles():
    return (box(66, 29, 87, 70, PAPER) + label(108, 71, "system")
            + arrow(12, 53, 63, 53) + arrow(63, 78, 12, 78, RUST) + label(44, 39, "energy", BLUE)
            + arrow(154, 53, 209, 53) + arrow(208, 78, 155, 78, RUST) + label(172, 39, "particles", RUST))


def area():
    return (axes("V", "p") + poly([(60, 90), (60, 41), (169, 41), (169, 90), (60, 90)], BLUE, SAGE)
            + arrow(85, 41, 151, 41) + label(113, 72, "work") + label(60, 110, "V₁") + label(169, 110, "V₂"))


def capacity():
    return (box(17, 27, 72, 61, PAPER) + box(130, 27, 72, 61, PAPER) + box(19, 48, 68, 37)
            + box(132, 42, 68, 43) + arrow(166, 42, 166, 17, RUST) + arrow(52, 87, 52, 70)
            + arrow(165, 87, 165, 65) + label(53, 109, "fixed V") + label(165, 109, "fixed p"))


def slopes():
    values = [0.75 + i * 0.031 for i in range(72)]
    curves = []
    for exponent, color in [(1, BLUE), (1.4, RUST)]:
        curves.append(poly([(35+74*(v-0.75), 89-46*(1.25/v)**exponent) for v in values], color))
    return (axes("V", "p") + "".join(curves) + dot(72, 43)
            + label(155, 40, "isotherm", BLUE) + label(153, 85, "adiabat", RUST))


def compression():
    return (axes("V", "p") + poly([(33+70*(v-0.75), 91-48*(1.15/v)**1.4) for v in [0.75+i*0.03 for i in range(78)]], RUST)
            + arrow(139, 76, 83, 61, RUST) + label(143, 31, "compression")
            + label(142, 49, "V falls; T rises", RUST))


DIAGRAMS = {
    "step": (step, "Partial reflection and transmission at a potential step"),
    "barrier": (barrier, "A wave decays across a finite barrier"),
    "phase": (phase, "Input and output peaks reverse in a common-emitter stage"),
    "clipping": (lambda: phase(True), "Output peaks flatten in a clipping stage"),
    "load": (load, "The Q-point lies on the DC load line"),
    "load-example": (lambda: load(True), "Load line for a 10 V supply and 5 kilohm total resistance"),
    "parallel": (parallel, "Collector and load resistors are in parallel for AC"),
    "response": (response, "Cutoff frequencies bound the midband gain"),
    "cascade": (cascade, "Two cascaded gains multiply"),
    "feedback": (feedback, "An amplifier returns a fraction of output to its subtracting input"),
    "oscillator": (lambda: feedback(True), "The return signal adds at the oscillator input"),
    "colpitts": (colpitts, "The inductor is across two series capacitors with a feedback tap"),
    "equilibrium": (equilibrium, "Two bodies match the temperature of the same thermometer"),
    "piston": (piston, "An incremental load moves the piston down"),
    "ensembles": (ensembles, "A boundary can let energy and particles pass to a reservoir"),
    "area": (area, "Shaded pressure-volume area shows work at constant pressure"),
    "capacity": (capacity, "A moving piston permits work during fixed-pressure heating"),
    "slopes": (slopes, "At a common state the adiabat is steeper than the isotherm"),
    "compression": (compression, "Compression moves to lower volume and higher pressure"),
}


def render(name):
    draw, description = DIAGRAMS[name]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="120" viewBox="0 0 220 120"'
            f' role="img" aria-label="{escape(description, quote=True)}"><title>{escape(description)}</title>'
            f'<rect x="1" y="1" width="218" height="118" rx="8" fill="{PAPER}"/>{draw()}</svg>')


# ---- wide (440x240) labelled figures ----
def wlabel(x, y, v, color=INK, size=14, anchor="middle"):
    return label(x, y, v, color, size, anchor)


def w_match():
    left = [(x, 150 - 0.0035*(x-220)**2 - 0.55*(x-220)) for x in range(60, 221, 4)]
    right = [(x, 150 - 0.0006*(x-220)**2 - 0.55*(x-220)) for x in range(220, 381, 4)]
    return (arrow(30, 205, 420, 205, INK) + arrow(30, 205, 30, 25, INK) + wlabel(414, 224, "x") + wlabel(46, 32, "ψ")
            + poly(left) + poly(right, RUST) + line(220, 50, 220, 205, INK, "4 4") + dot(220, 150, BLUE)
            + wlabel(220, 42, "step at x = 0") + wlabel(130, 110, "curves more", BLUE, 13) + wlabel(130, 126, "sharply (ψ″ large)", BLUE, 13)
            + wlabel(330, 70, "gentler bend (ψ″ small)", RUST, 13) + wlabel(235, 190, "same ψ and ψ′ at x = 0", INK, 12, "start"))

def w_step():
    return (arrow(28, 205, 420, 205, INK) + arrow(28, 205, 28, 40, INK) + wlabel(414, 224, "x") + wlabel(30, 28, "energy", INK, 13, "start")
            + poly([(30, 190), (210, 190), (210, 120), (410, 120)]) + line(30, 62, 410, 62, RUST, "5 4")
            + wlabel(398, 54, "E", RUST) + wlabel(398, 112, "V₀", BLUE)
            + arrow(62, 190, 62, 64, RUST) + wlabel(70, 100, "kinetic energy E", RUST, 12, "start")
            + arrow(340, 120, 340, 64, RUST) + wlabel(332, 94, "kinetic E − V₀", RUST, 12, "end")
            + wlabel(120, 224, "region 1: V = 0", INK, 12) + wlabel(310, 224, "region 2: V = V₀", INK, 12)
            + arrow(80, 140, 190, 140, BLUE) + wlabel(135, 132, "incident", BLUE, 12)
            + arrow(190, 164, 80, 164, RUST) + wlabel(135, 182, "reflected", RUST, 12) 
            + arrow(235, 160, 345, 160, BLUE) + wlabel(290, 152, "transmitted", BLUE, 12))

def w_barrier():
    edge = 16 * exp(-80 / 52)
    inc = [(x, 120 - 16*cos((x-30)/5.5)) for x in range(30, 150)]
    dec = [(x, 120 - 16*exp(-(x-150)/52)*1.0) for x in range(150, 230)]
    out = [(x, 120 - edge*cos((x-230)/5.5)) for x in range(230, 410)]
    return (box(150, 40, 80, 150, "#e7ecf6") + line(20, 190, 420, 190, INK)
            + poly(inc + dec + out) + line(20, 120, 420, 120, RUST, "3 4") + wlabel(190, 34, "V₀", BLUE)
            + wlabel(90, 215, "region I", INK) + wlabel(190, 215, "region II", INK) + wlabel(320, 215, "region III", INK)
            + wlabel(90, 80, "oscillates", BLUE, 12) + wlabel(190, 172, "decays", RUST, 12) + wlabel(320, 80, "oscillates, smaller", BLUE, 12)
            + line(150, 198, 230, 198, INK) + wlabel(190, 232, "width d", INK, 12) + wlabel(402, 112, "E", RUST, 12))


def w_stm():
    return (box(160, 40, 40, 20, "#d5d9e6") + line(180, 40, 180, 14, INK) + poly([(160, 60), (200, 60), (181, 105)], "#6c7a99", "#8d99b8")
            + box(130, 130, 170, 30, "#8b95a8") + dot(181, 118, RUST) + line(181, 108, 181, 128, RUST, "2 3")
            + wlabel(212, 50, "tip", INK, 14, "start") + wlabel(215, 150, "sample", PAPER, 14)
            + line(206, 106, 206, 130, INK) + wlabel(214, 122, "gap d", INK, 13, "start")
            + line(180, 14, 110, 14, INK) + line(110, 14, 110, 70, INK) + line(110, 100, 110, 145, INK) + line(110, 145, 130, 145, INK)
            + box(98, 70, 24, 30, PAPER) + wlabel(110, 90, "V", RUST, 14) + wlabel(92, 88, "bias", INK, 12, "end")
            + wlabel(40, 200, "current I tunnels across the gap", RUST, 12, "start")
            + arrow(320, 205, 424, 205, INK) + arrow(320, 205, 320, 60, INK) + wlabel(420, 224, "d") + wlabel(314, 54, "I", INK, 14, "end")
            + poly([(322 + t*3.8, 70 + 125*(1-exp(-t/8))) for t in range(0, 27)], RUST) + wlabel(372, 100, "I falls fast", RUST, 12, "start"))

def w_npn():
    return (box(50, 80, 90, 70, "#dbe3f3") + box(140, 80, 36, 70, "#f3dfd5") + box(176, 80, 90, 70, "#dbe3f3")
            + wlabel(95, 120, "N", INK, 18) + wlabel(158, 120, "P", INK, 18) + wlabel(221, 120, "N", INK, 18)
            + line(95, 80, 95, 40) + line(158, 80, 158, 40) + line(221, 80, 221, 40)
            + wlabel(95, 32, "E emitter", RUST, 13) + wlabel(158, 32, "B base", RUST, 13) + wlabel(221, 32, "C collector", RUST, 13)
            + line(140, 150, 140, 168, INK, "3 3") + line(176, 150, 176, 168, INK, "3 3")
            + wlabel(130, 184, "junction 1", INK, 12, "end") + wlabel(186, 184, "junction 2", INK, 12, "start")
            + arrow(285, 130, 285, 90, BLUE) + wlabel(295, 114, "I_C", BLUE, 13, "start")
            + wlabel(290, 40, "I_E = I_C + I_B", INK, 13, "start") + wlabel(30, 206, "Cutoff: both junctions reverse biased.", INK, 12, "start") + wlabel(30, 222, "Active: junction 1 forward, junction 2 reverse.", INK, 12, "start") + wlabel(30, 238, "Saturation: both junctions forward biased.", INK, 12, "start"))

def w_ce():
    return (wlabel(272, 28, "+V_CC", RUST, 13, "start") + line(260, 34, 260, 56) + box(246, 56, 28, 50, SAGE) + wlabel(284, 86, "R_C", INK, 13, "start")
            + line(260, 106, 260, 132) + dot(260, 120) + line(260, 120, 330, 120) + wlabel(332, 116, "output v_o", RUST, 13, "start")
            + line(215, 140, 215, 180, INK) + line(215, 152, 260, 132) + line(215, 168, 260, 188) + arrow(240, 178, 252, 183.5, INK) + line(260, 188, 260, 205) + wlabel(270, 196, "E", RUST, 12, "start") + wlabel(270, 142, "C", RUST, 12, "start")
            + line(150, 160, 215, 160) + wlabel(184, 150, "B", RUST, 12)
            + line(100, 160, 120, 160) + line(120, 146, 120, 174) + line(130, 146, 130, 174) + line(130, 160, 150, 160)
            + wlabel(125, 192, "C_in", INK, 12) + wlabel(60, 150, "input v_i", BLUE, 13) + line(60, 160, 100, 160)
            + line(60, 160, 60, 205) + line(40, 205, 380, 205) + wlabel(310, 226, "common reference (emitter side)", INK, 12))

def w_ce_wave():
    ib = [(x, 50 - 18*sin((x-40)/22)) for x in range(40, 400, 3)]
    vo = [(x, 170 + 28*sin((x-40)/22)) for x in range(40, 400, 3)]
    bad = [(x, 170 + max(-12, min(28, 28*sin((x-40)/22)))) for x in range(40, 400, 3)]
    return (line(40, 50, 410, 50, INK, "3 3") + line(40, 170, 410, 170, INK, "3 3") + poly(ib) + poly(vo, RUST)
            + wlabel(40, 20, "base current i_b rises →", BLUE, 12, "start") + wlabel(40, 215, "collector voltage falls when i_b rises (inverted, larger)", RUST, 12, "start")
            + line(40, 50, 40, 170, INK, "2 4"))


def w_bias():
    return (wlabel(212, 24, "+V_CC", RUST, 13, "start") + line(120, 30, 260, 30) + line(120, 30, 120, 50) + box(106, 50, 28, 40, SAGE) + wlabel(146, 74, "R₁", INK, 13, "start")
            + line(120, 90, 120, 120) + dot(120, 105) + box(106, 120, 28, 40, SAGE) + wlabel(146, 144, "R₂", INK, 13, "start")
            + line(120, 160, 120, 205) + line(50, 105, 120, 105) + wlabel(40, 98, "input", BLUE, 12, "start") + wlabel(98, 100, "V_B", INK, 12, "end")
            + line(260, 30, 260, 50) + box(246, 50, 28, 40, SAGE) + wlabel(284, 74, "R_C", INK, 13, "start")
            + line(260, 90, 260, 115) + line(120, 105, 215, 105) + line(215, 90, 215, 125, INK) + line(215, 100, 260, 115) + line(215, 115, 260, 130) + line(260, 130, 260, 150)
            + box(246, 150, 28, 40, SAGE) + wlabel(284, 174, "R_E", INK, 13, "start") + line(260, 190, 260, 205)
            + line(100, 205, 290, 205) + line(260, 100, 330, 100) + wlabel(332, 96, "output", RUST, 12, "start"))

def w_leak():
    return (box(110, 80, 60, 60, "#dbe3f3") + box(170, 80, 20, 60, "#f3dfd5") + box(190, 80, 60, 60, "#dbe3f3")
            + wlabel(140, 118, "N", INK, 16) + wlabel(180, 118, "P", INK, 16) + wlabel(220, 118, "N", INK, 16)
            + wlabel(140, 70, "emitter OPEN", RUST, 13) + wlabel(220, 70, "collector", INK, 13)
            + arrow(300, 160, 250, 160, RUST) + wlabel(310, 165, "I_CBO", RUST, 13, "start") + line(250, 140, 250, 160, RUST)
            + wlabel(30, 210, "I_C = αI_E + I_CBO,  I_E = I_C + I_B", INK, 13, "start"))

WIDE = {
    "match": (w_match, "Two curves share height and slope at a step but bend differently on either side"),
    "wstep": (w_step, "Kinetic energies and waves at an upward potential step"),
    "wbarrier": (w_barrier, "A wave oscillates, decays through a barrier, and oscillates again"),
    "wstm": (w_stm, "Scanning tunnelling microscope tip, sample, gap, bias and current versus gap"),
    "npn": (w_npn, "NPN transistor structure with emitter base collector and two junctions"),
    "ce": (w_ce, "Common-emitter circuit with input, output, collector resistor and supply"),
    "cewave": (w_ce_wave, "Base current and collector voltage waveforms are mirror images"),
    "bias": (w_bias, "Voltage-divider bias circuit with emitter resistor"),
    "leak": (w_leak, "Leakage current with the emitter open"),
}


def render_wide(name):
    draw, description = WIDE[name]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="440" height="240" viewBox="0 0 440 240"'
            f' role="img" aria-label="{escape(description, quote=True)}"><title>{escape(description)}</title>'
            f'<rect x="1" y="1" width="438" height="238" rx="8" fill="{PAPER}"/>{draw()}</svg>')
