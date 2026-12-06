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
