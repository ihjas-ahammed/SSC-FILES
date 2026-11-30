"""Curate, clean LaTeX, and sort classical-mechanics-advanced.json by topic."""
import json, re, os

HERE = "/home/ihjas/Documents/GitHub/SSC-FILES/2026/11/STUDY-PLAN-NET/PYQ-BY-COURSE"

QUESTIONS = [
    # =========================================================================
    # TOPIC 1: PHASE SPACE DYNAMICS & STABILITY ANALYSIS
    # =========================================================================
    {
        "topic": "Phase Space Dynamics & Stability Analysis",
        "tag": "2011 December",
        "text": r"The trajectory on the $z-p_z$ plane (phase-space trajectory) of a ball bouncing perfectly elastically off a hard surface at $z = 0$ is given approximately by (neglecting air resistance and friction):",
        "options": [
            r"A. A parabolic curve in the region $z \ge 0$, bounded by the vertical segment from $-p_0$ to $+p_0$ along $z = 0$",
            r"B. A complete closed ellipse symmetric about the origin $(z=0, p_z=0)$",
            r"C. A circular loop confined exclusively to the region $z \le 0$",
            r"D. A horizontal line segment moving back and forth between $-p_0$ and $+p_0$"
        ]
    },
    {
        "topic": "Phase Space Dynamics & Stability Analysis",
        "tag": "2012 June",
        "text": r"Consider the motion of a classical particle in a one-dimensional double-well potential $V(x) = \frac{1}{4}(x^2 - 2)^2$. If the particle is displaced infinitesimally from the minimum on the positive $x$-axis (and friction is neglected), then:",
        "options": [
            r"A. the particle will execute simple harmonic motion in the right well with an angular frequency $\omega = \sqrt{2}$",
            r"B. the particle will execute simple harmonic motion in the right well with an angular frequency $\omega = 2$",
            r"C. the particle will switch between the right and left wells",
            r"D. the particle will approach the bottom of the right well and settle there"
        ]
    },
    {
        "topic": "Phase Space Dynamics & Stability Analysis",
        "tag": "2014 June",
        "text": r"The time evolution of a one-dimensional dynamical system is described by $\frac{dx}{dt} = x(1 - x^2)$. The fixed points of this system and their stability nature are:",
        "options": [
            r"A. $x = 0$ is stable, and $x = \pm 1$ are unstable",
            r"B. $x = 0$ is unstable, and $x = \pm 1$ are stable",
            r"C. $x = 0, 1$ are stable, and $x = -1$ is unstable",
            r"D. $x = 0, -1$ are stable, and $x = 1$ is unstable"
        ]
    },
    {
        "topic": "Phase Space Dynamics & Stability Analysis",
        "tag": "2015 December",
        "text": r"For a dynamical system governed by the equation $\frac{dx}{dt} = 2\sqrt{1 - x^2}$, with the initial condition $x(0) = 0$, the solution $x(t)$ for all future times $t > 0$ is:",
        "options": [
            r"A. $\sin 2t$",
            r"B. $\tanh 2t$",
            r"C. $\sin 2t$ for $0 < t < \pi/4$, and $1$ for $t \ge \pi/4$",
            r"D. $\sin 2t$ for $0 < t < \pi/4$, and $-1$ for $t \ge \pi/4$"
        ]
    },
    {
        "topic": "Phase Space Dynamics & Stability Analysis",
        "tag": "2017 December",
        "text": r"A particle moves in one dimension in a potential $V(x) = -k^2 x^4 + \omega^2 x^2$, where $k$ and $\omega$ are positive constants. The fixed points on the $x$-axis and their nature are:",
        "options": [
            r"A. $x = 0$ is an unstable fixed point, and $x = \pm \frac{\omega}{k\sqrt{2}}$ are stable fixed points",
            r"B. $x = 0$ is a stable fixed point, and $x = \pm \frac{\omega}{k\sqrt{2}}$ are unstable fixed points",
            r"C. $x = 0$ is a stable fixed point, and $x = \pm \frac{\omega}{k}$ are unstable fixed points",
            r"D. $x = 0$ is an unstable fixed point, and $x = \pm \frac{\omega}{k}$ are stable fixed points"
        ]
    },
    {
        "topic": "Phase Space Dynamics & Stability Analysis",
        "tag": "2019 December",
        "text": r"The fixed points of the time evolution of a one-variable dynamical system described by $\frac{dx}{dt} = 1 - e^{-x}$ are:",
        "options": [
            r"A. $x = 0$ is a stable fixed point",
            r"B. $x = 0$ is an unstable fixed point",
            r"C. $x = 1$ is a stable fixed point",
            r"D. $x = 1$ is an unstable fixed point"
        ]
    },

    # =========================================================================
    # TOPIC 2: POISSON BRACKETS & CANONICAL INVARIANTS
    # =========================================================================
    {
        "topic": "Poisson Brackets & Canonical Invariants",
        "tag": "2012 June",
        "text": r"The Poisson bracket $\{r, p\}$ between the radial distance $r = |\vec{r}|$ and the magnitude of momentum $p = |\vec{p}|$ in three dimensions has the value:",
        "options": [
            r"A. $rp$",
            r"B. $\hat{r}\cdot\hat{p}$",
            r"C. $3$",
            r"D. $1$"
        ]
    },
    {
        "topic": "Poisson Brackets & Canonical Invariants",
        "tag": "2013 December",
        "text": r"Let $A, B$ and $C$ be functions of phase space variables (coordinates and momenta of a dynamical system). The Jacobi identity states that $\{A, \{B, C\}\} + \{B, \{C, A\}\} + \{C, \{A, B\}\} = 0$. If $\{A, B\} = 0$ and $\{A, C\} = 0$, then:",
        "options": [
            r"A. $\{B, C\}$ is an integral of motion if $A$ is the Hamiltonian",
            r"B. $\{A, \{B, C\}\} = 0$",
            r"C. $\{B, C\}$ must be equal to zero identically",
            r"D. $B$ and $C$ must be constants of motion"
        ]
    },
    {
        "topic": "Poisson Brackets & Canonical Invariants",
        "tag": "2014 December",
        "text": r"The expression $\sum_{i,j,k=1}^3 \epsilon_{ijk} \{x_i, \{p_j, L_k\}\}$ (where $\epsilon_{ijk}$ is the Levi-Civita symbol, $\vec{x}, \vec{p}, \vec{L}$ are the position, momentum and angular momentum respectively, and $\{A, B\}$ represents the Poisson bracket of $A$ and $B$) simplifies to:",
        "options": [
            r"A. $0$",
            r"B. $6$",
            r"C. $(\vec{x}\times\vec{p})\cdot\vec{L}$",
            r"D. $\vec{x}\times\vec{p}$"
        ]
    },
    {
        "topic": "Poisson Brackets & Canonical Invariants",
        "tag": "2014 June",
        "text": r"The coordinates and momenta $x_i, p_i$ ($i = 1, 2, 3$) of a particle satisfy the canonical Poisson bracket relations $\{x_i, p_j\} = \delta_{ij}$. The value of the Poisson bracket $\{(\vec{a}\cdot\vec{x}), (\vec{b}\cdot\vec{p})\}$, where $\vec{a}$ and $\vec{b}$ are constant vectors, is:",
        "options": [
            r"A. $\vec{a}\cdot\vec{b}$",
            r"B. $|\vec{a}||\vec{b}|$",
            r"C. $\vec{a}\times\vec{b}$",
            r"D. $(\vec{a}\cdot\vec{p})(\vec{b}\cdot\vec{x})$"
        ]
    },

    # =========================================================================
    # TOPIC 3: CANONICAL TRANSFORMATIONS & GENERATING FUNCTIONS
    # =========================================================================
    {
        "topic": "Canonical Transformations & Generating Functions",
        "tag": "2014 December",
        "text": r"A mechanical system is described by the Hamiltonian $H(q, p) = \frac{p^2}{2m} + \frac{1}{2}m\omega^2 q^2$. As a result of the canonical transformation generated by $F(q, Q) = -\frac{Q}{q}$, the Hamiltonian in the new coordinate $Q$ and momentum $P$ becomes:",
        "options": [
            r"A. $\frac{1}{2m} Q^2 P^2 + \frac{m\omega^2}{2} Q^2$",
            r"B. $\frac{1}{2m} Q^2 P^2 + \frac{m\omega^2}{2} P^2$",
            r"C. $\frac{1}{2m} P^2 + \frac{m\omega^2}{2} Q^2$",
            r"D. $\frac{1}{2m} Q^4 P^2 + \frac{m\omega^2}{2} P^{-2}$"
        ]
    },
    {
        "topic": "Canonical Transformations & Generating Functions",
        "tag": "2014 June",
        "text": r"A canonical transformation relates the old coordinates $(q, p)$ to the new ones $(Q, P)$ by $Q = q^\alpha p$ and $P = q^\beta$. The values of $\alpha$ and $\beta$ for which this transformation is canonical are:",
        "options": [
            r"A. $\alpha = -1, \beta = 0$",
            r"B. $\alpha = 0, \beta = -1$",
            r"C. $\alpha = 1, \beta = -1$",
            r"D. $\alpha = -1, \beta = 1$"
        ]
    },
    {
        "topic": "Canonical Transformations & Generating Functions",
        "tag": "2015 December",
        "text": r"A canonical transformation $(p,q)\to(P,Q)$ is performed on the Hamiltonian $H = \frac{p^2}{2m} + \frac{1}{2}m\omega^2 q^2$ using the generating function $F_1(q, Q) = \frac{1}{2}m\omega q^2 \cot Q$. The transformed Hamiltonian is:",
        "options": [
            r"A. $\omega P$",
            r"B. $\frac{1}{2}\omega P$",
            r"C. $\omega P \cos Q$",
            r"D. $\omega P \sin Q$"
        ]
    },
    {
        "topic": "Canonical Transformations & Generating Functions",
        "tag": "2015 June",
        "text": r"Let $q$ and $p$ be the canonical coordinate and momentum of a dynamical system. The transformation $Q = p + i\alpha q$ and $P = \frac{p - i\alpha q}{2i\alpha}$ is canonical if the constant $\alpha$ is:",
        "options": [
            r"A. any non-zero real number",
            r"B. any non-zero purely imaginary number",
            r"C. equal to $1$ only",
            r"D. equal to $i$ only"
        ]
    },
    {
        "topic": "Canonical Transformations & Generating Functions",
        "tag": "2016 June",
        "text": r"A canonical transformation $(q,p)\to(Q,P)$ is made through the generating function $F(q, P) = q^2 P$. On the phase trajectory of the system, if $q(t) = e^{\gamma t}$, then the time dependence of the new momentum $P(t)$ is given by:",
        "options": [
            r"A. $P(t) = P(0) e^{-2\gamma t}$",
            r"B. $P(t) = P(0) e^{2\gamma t}$",
            r"C. $P(t) = P(0) e^{-\gamma t}$",
            r"D. $P(t) = P(0) e^{\gamma t}$"
        ]
    },
    {
        "topic": "Canonical Transformations & Generating Functions",
        "tag": "2017 December",
        "text": r"Let $(x,p)$ be the generalised coordinate and momentum of a Hamiltonian system. For what value of the constant $\alpha$ does the transformation $X = x \cos\alpha + p \sin\alpha$, $P = -x \sin\alpha + p \cos\alpha$ represent a canonical transformation?",
        "options": [
            r"A. For any real value of $\alpha$",
            r"B. Only for $\alpha = 0, \pi$",
            r"C. Only for $\alpha = \pi/2, 3\pi/2$",
            r"D. Only for $\alpha = 2n\pi$, where $n$ is an integer"
        ]
    },
    {
        "topic": "Canonical Transformations & Generating Functions",
        "tag": "2019 December",
        "text": r"The generator of the infinitesimal canonical transformation $q \to q' = (1 + \epsilon) q$ and $p \to p' = (1 - \epsilon) p$ (where $\epsilon \ll 1$) is proportional to:",
        "options": [
            r"A. $qp$",
            r"B. $q/p$",
            r"C. $q^2 - p^2$",
            r"D. $q^2 + p^2$"
        ]
    },
    {
        "topic": "Canonical Transformations & Generating Functions",
        "tag": "2023 December",
        "text": r"For the transformation $x \to X = \frac{x^\alpha}{p}$, $p \to P = \beta x^2 p$ between conjugate pairs of a coordinate and its momentum to be canonical, the constants $\alpha$ and $\beta$ must satisfy:",
        "options": [
            r"A. $1 + \frac{1}{2}\alpha\beta = 0$",
            r"B. $1 - \frac{1}{2}\alpha\beta = 0$",
            r"C. $1 + 2\alpha\beta = 0$",
            r"D. $1 - 2\alpha\beta = 0$"
        ]
    },

    # =========================================================================
    # TOPIC 4: HAMILTONIAN SYSTEMS, SYMMETRIES & INVARIANTS
    # =========================================================================
    {
        "topic": "Hamiltonian Systems, Symmetries & Invariants",
        "tag": "2011 June",
        "text": r"The Hamiltonian of a particle of unit mass moving in the $xy$-plane is given by $H = x p_x - y p_y - \frac{1}{2} x^2 + \frac{1}{2} y^2$ in suitable units. The initial values are $(x(0), y(0)) = (1, 1)$ and $(p_x(0), p_y(0)) = \left(\frac{1}{2}, -\frac{1}{2}\right)$. During the motion, the curves traced out by the particle in the $xy$-plane and the $p_x p_y$-plane are:",
        "options": [
            r"A. Both straight lines",
            r"B. A straight line and a hyperbola respectively",
            r"C. A hyperbola and an ellipse, respectively",
            r"D. Both hyperbolas"
        ]
    },
    {
        "topic": "Hamiltonian Systems, Symmetries & Invariants",
        "tag": "2013 June",
        "text": r"A system is governed by the Hamiltonian $H = \frac{1}{2}(p_x - ay)^2 + \frac{1}{2}(p_y - bx)^2$, where $a$ and $b$ are constants. For what values of $a$ and $b$ will the quantities $(p_x - 3y)$ and $(p_y + 2x)$ both be conserved?",
        "options": [
            r"A. $a = -3, b = 2$",
            r"B. $a = 3, b = -2$",
            r"C. $a = 2, b = -3$",
            r"D. $a = -2, b = 3$"
        ]
    },
    {
        "topic": "Hamiltonian Systems, Symmetries & Invariants",
        "tag": "2016 June",
        "text": r"The Lagrangian of a system moving in three dimensions is $L = \frac{1}{2}m\dot{x}_1^2 + m\dot{x}_2^2 + \frac{1}{2}m\dot{x}_3^2 - V(x_1^2 + x_3^2)$. Which of the following quantities is a constant of motion?",
        "options": [
            r"A. $x_1 \dot{x}_3 - x_3 \dot{x}_1$",
            r"B. $x_1 \dot{x}_2 - x_2 \dot{x}_1$",
            r"C. $x_2 \dot{x}_3 - x_3 \dot{x}_2$",
            r"D. $x_1 \dot{x}_1 + x_3 \dot{x}_3$"
        ]
    },
    {
        "topic": "Hamiltonian Systems, Symmetries & Invariants",
        "tag": "2019 December",
        "text": r"The Hamiltonian of a system with two degrees of freedom is $H = q_1 p_1 - q_2 p_2 + a q_1^2 + b q_2^2$, where $a$ and $b$ are non-zero constants. Which of the following is a constant of motion?",
        "options": [
            r"A. $(p_1 - a q_1)(p_2 - b q_2)$",
            r"B. $(p_1 + a q_1)(p_2 + b q_2)$",
            r"C. $(p_1 - a q_1)(p_2 + b q_2)$",
            r"D. $(p_1 + a q_1)(p_2 - b q_2)$"
        ]
    }
]

assert len(QUESTIONS) == 22, f"Expected 22 questions, got {len(QUESTIONS)}"

# Check for any remaining PUA
for i, q in enumerate(QUESTIONS):
    s = q["text"] + " " + " ".join(q["options"])
    pua = [c for c in s if "\ue000" <= c <= "\uf8ff"]
    assert not pua, f"Q.{i+1} has PUA: {pua}"

out_json = os.path.join(HERE, "classical-mechanics-advanced.json")
with open(out_json, "w", encoding="utf-8") as f:
    json.dump(QUESTIONS, f, indent=2, ensure_ascii=False)

print(f"Successfully saved {len(QUESTIONS)} questions to {out_json}")
