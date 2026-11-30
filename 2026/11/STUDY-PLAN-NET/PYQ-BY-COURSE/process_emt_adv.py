"""Curate, clean LaTeX, and sort electromagnetic-theory-advanced.json by topic."""
import json, re, os

HERE = "/home/ihjas/Documents/GitHub/SSC-FILES/2026/11/STUDY-PLAN-NET/PYQ-BY-COURSE"

QUESTIONS = [
    # =========================================================================
    # TOPIC 1: WAVEGUIDES, TRANSMISSION LINES & FIBERS
    # =========================================================================
    {
        "topic": "Waveguides, Transmission Lines & Fibers",
        "tag": "2011 June",
        "text": r"The magnetic field of the $\text{TE}_{11}$ mode of a rectangular waveguide of dimensions $a \times b$ is given by $H_z = H_0 \cos(0.3\pi x)\cos(0.4\pi y)$, where $x$ and $y$ are in cm. The dimensions of the waveguide are:",
        "options": [
            r"A. $a = 3.33\text{ cm},\ b = 2.50\text{ cm}$",
            r"B. $a = 0.40\text{ cm},\ b = 0.30\text{ cm}$",
            r"C. $a = 0.80\text{ cm},\ b = 0.60\text{ cm}$",
            r"D. $a = 1.66\text{ cm},\ b = 1.25\text{ cm}$"
        ]
    },
    {
        "topic": "Waveguides, Transmission Lines & Fibers",
        "tag": "2013 June",
        "text": r"The conductors in a $0.75\text{ km}$ long two-wire transmission line are separated by a centre-to-centre distance of $0.2\text{ m}$. If each conductor has a diameter of $4\text{ cm}$, then the capacitance of the line is:",
        "options": [
            r"A. $8.85\ \mu\text{F}$",
            r"B. $88.5\text{ nF}$",
            r"C. $8.85\text{ pF}$",
            r"D. $8.85\text{ nF}$"
        ]
    },
    {
        "topic": "Waveguides, Transmission Lines & Fibers",
        "tag": "2015 June",
        "text": r"Consider a rectangular wave guide with transverse dimensions $2\text{ m} \times 1\text{ m}$, driven with an angular frequency $\omega = 10^9\text{ rad/s}$. Which transverse electric (TE) modes will propagate in this wave guide?",
        "options": [
            r"A. $\text{TE}_{10},\ \text{TE}_{01}\text{ and }\text{TE}_{20}$",
            r"B. $\text{TE}_{10},\ \text{TE}_{11}\text{ and }\text{TE}_{20}$",
            r"C. $\text{TE}_{01},\ \text{TE}_{10}\text{ and }\text{TE}_{11}$",
            r"D. $\text{TE}_{01},\ \text{TE}_{10}\text{ and }\text{TE}_{22}$"
        ]
    },
    {
        "topic": "Waveguides, Transmission Lines & Fibers",
        "tag": "2016 June",
        "text": r"A waveguide has a square cross-section of side $2a$. For the TM modes of wavevector $k$, the transverse electromagnetic modes are obtained in terms of a function $\psi(x,y)$ which obeys $\left[\frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} + \left(\frac{\omega^2}{c^2} - k^2\right)\right]\psi(x,y) = 0$ with the boundary condition $\psi(\pm a, y) = \psi(x, \pm a) = 0$. The frequency $\omega$ of the lowest mode is given by:",
        "options": [
            r"A. $\omega^2 = c^2\left(k^2 + \frac{4\pi^2}{a^2}\right)$",
            r"B. $\omega^2 = c^2\left(k^2 + \frac{\pi^2}{a^2}\right)$",
            r"C. $\omega^2 = c^2\left(k^2 + \frac{\pi^2}{2a^2}\right)$",
            r"D. $\omega^2 = c^2\left(k^2 + \frac{\pi^2}{4a^2}\right)$"
        ]
    },
    {
        "topic": "Waveguides, Transmission Lines & Fibers",
        "tag": "2019 December",
        "text": r"A metallic wave guide of square cross-section of side $L$ is excited by an electromagnetic wave of wave number $k$. The group velocity of the $\text{TE}_{11}$ mode is:",
        "options": [
            r"A. $\frac{c k L}{\sqrt{k^2 L^2 + \pi^2}}$",
            r"B. $\frac{c\sqrt{k^2 L^2 - 2\pi^2}}{k L}$",
            r"C. $\frac{c\sqrt{k^2 L^2 - \pi^2}}{k L}$",
            r"D. $\frac{c k L}{\sqrt{k^2 L^2 + 2\pi^2}}$"
        ]
    },
    {
        "topic": "Waveguides, Transmission Lines & Fibers",
        "tag": "2025 June",
        "text": r"A $1\text{ km}$ long optical fiber of core and clad refractive indices $1.62$ and $1.52$, respectively, is laid in a straight line. Several identical light pulses are launched simultaneously from air on the entrance of this fiber from different angles about its axis. The diameter of the fiber is small compared to its length. The maximum time difference between the pulses emerging at the other end of the fiber would be closest to:",
        "options": [
            r"A. $355\text{ ns}$",
            r"B. $317\text{ ns}$",
            r"C. $5.40\ \mu\text{s}$",
            r"D. $5.75\ \mu\text{s}$"
        ]
    },

    # =========================================================================
    # TOPIC 2: RADIATION, DIPOLES & RETARDED POTENTIALS
    # =========================================================================
    {
        "topic": "Radiation, Dipoles & Retarded Potentials",
        "tag": "2011 December",
        "text": r"The minimum energy of an electron (the rest mass of which is $0.5\text{ MeV}$) that can emit Cherenkov radiation while passing through water (of refractive index $1.5$) is approximately:",
        "options": [
            r"A. $1.0\text{ MeV}$",
            r"B. $3.0\text{ MeV}$",
            r"C. $0.6\text{ MeV}$",
            r"D. $0.5\text{ MeV}$"
        ]
    },
    {
        "topic": "Radiation, Dipoles & Retarded Potentials",
        "tag": "2014 December",
        "text": r"A non-relativistic particle of mass $m$ and charge $e$, moving with a velocity $\vec{v}$ and acceleration $\vec{a}$, emits radiation of intensity $I$. What is the intensity of the radiation emitted by a particle of mass $m/2$, charge $2e$, velocity $\vec{v}/2$ and acceleration $2\vec{a}$?",
        "options": [
            r"A. $16 I$",
            r"B. $8 I$",
            r"C. $4 I$",
            r"D. $2 I$"
        ]
    },
    {
        "topic": "Radiation, Dipoles & Retarded Potentials",
        "tag": "2015 December",
        "text": r"A dipole of moment $\vec{p}$, oscillating at frequency $\omega$, radiates spherical waves. The vector potential at large distance is $\vec{A}(\vec{r}) = \frac{\mu_0}{4\pi} i\omega \frac{e^{ikr}}{r}\vec{p}$. To order $(1/r)$, the magnetic field $\vec{B}$ at a point $\vec{r} = r\hat{n}$ is:",
        "options": [
            r"A. $-\frac{\mu_0}{4\pi}\frac{\omega^2}{c}(\hat{n}\cdot\vec{p})\,\hat{n}\,\frac{e^{ikr}}{r}$",
            r"B. $-\frac{\mu_0}{4\pi}\frac{\omega^2}{c}(\hat{n}\times\vec{p})\frac{e^{ikr}}{r}$",
            r"C. $-\frac{\mu_0}{4\pi}\omega^2 k (\hat{n}\times\vec{p})\frac{e^{ikr}}{r}$",
            r"D. $-\frac{\mu_0}{4\pi}\frac{\omega^2}{c}\,\vec{p}\,\frac{e^{ikr}}{r}$"
        ]
    },
    {
        "topic": "Radiation, Dipoles & Retarded Potentials",
        "tag": "2016 December",
        "text": r"A particle with charge $-q$ moves with uniform angular velocity $\omega$ in a circular orbit of radius $a$ in the $xy$-plane, around a fixed charge $+q$ which is at the centre of the orbit at $(0,0,0)$. Let the intensity of radiation at the point $(0,0,R)$ be $I_1$ and at $(2R,0,0)$ be $I_2$. For $R\gg a$, the ratio $I_2/I_1$ is:",
        "options": [
            r"A. $4$",
            r"B. $\frac{1}{4}$",
            r"C. $\frac{1}{8}$",
            r"D. $8$"
        ]
    },
    {
        "topic": "Radiation, Dipoles & Retarded Potentials",
        "tag": "2019 December",
        "text": r"The phase difference between two small oscillating electric dipoles, separated by a distance $d$, is $\pi$. If the wavelength of the radiation is $\lambda$, the condition for constructive interference between the two dipolar radiations at a point $P$ when $r \gg d$ (where $\theta$ is the angle with the dipole separation axis, and $n$ is an integer) is:",
        "options": [
            r"A. $d \sin\theta = \left(n + \frac{1}{2}\right)\lambda$",
            r"B. $d \sin\theta = n\lambda$",
            r"C. $d \cos\theta = n\lambda$",
            r"D. $d \cos\theta = \left(n + \frac{1}{2}\right)\lambda$"
        ]
    },
    {
        "topic": "Radiation, Dipoles & Retarded Potentials",
        "tag": "2022 September",
        "text": r"A linear diatomic molecule consists of two identical small electric dipoles with an equilibrium separation $R \gg r$. Each dipole has charges $\pm q$ of mass $m$ separated by $r$. Each dipole can execute simple harmonic motion of angular frequency $\omega$. Let $\Omega^2 = \frac{q^2}{4\pi\epsilon_0 m R^3}$. The angular frequencies of small oscillations of the diatomic molecule are:",
        "options": [
            r"A. $\sqrt{\omega^2 + \Omega^2}$ and $\sqrt{\omega^2 - \Omega^2}$",
            r"B. $\sqrt{\omega^2 + 3\Omega^2}$ and $\sqrt{\omega^2 - 3\Omega^2}$",
            r"C. $\sqrt{\omega^2 + 4\Omega^2}$ and $\sqrt{\omega^2 - 4\Omega^2}$",
            r"D. $\sqrt{\omega^2 + 2\Omega^2}$ and $\sqrt{\omega^2 - 2\Omega^2}$"
        ]
    },
    {
        "topic": "Radiation, Dipoles & Retarded Potentials",
        "tag": "2023 December",
        "text": r"A charged particle moves uniformly on the $xy$-plane along a circle of radius $a$ centred at the origin. A detector is put at a distance $d$ on the $x$-axis to detect the electromagnetic wave radiated by the particle along the $x$-direction. If $d \gg a$, the wave received by the detector is:",
        "options": [
            r"A. unpolarized",
            r"B. circularly polarized with the plane of polarization being the $yz$-plane.",
            r"C. linearly polarized along the $y$-direction.",
            r"D. linearly polarized along the $z$-direction."
        ]
    },
    {
        "topic": "Radiation, Dipoles & Retarded Potentials",
        "tag": "2024 June",
        "text": r"A radio station antenna on the earth's surface radiates $50\text{ kW}$ power isotropically. Assume the electromagnetic waves to be sinusoidal and the ground to be a perfect absorber. Neglecting any transmission loss and effects of earth's curvature, the peak value of the magnetic field (in Tesla) detected at a distance of $100\text{ km}$ is closest to:",
        "options": [
            r"A. $1.5 \times 10^{-11}\text{ T}$",
            r"B. $5.5 \times 10^{-11}\text{ T}$",
            r"C. $8.5 \times 10^{-11}\text{ T}$",
            r"D. $3.5 \times 10^{-11}\text{ T}$"
        ]
    },

    # =========================================================================
    # TOPIC 3: PLASMA ELECTRODYNAMICS, DISPERSIVE MEDIA & MHD
    # =========================================================================
    {
        "topic": "Plasma Electrodynamics, Dispersive Media & MHD",
        "tag": "2015 December",
        "text": r"The frequency dependent dielectric constant of a material is $\varepsilon(\omega) = 1 + \frac{A}{\omega_0^2 - \omega^2 - i\omega\gamma}$, where $A$ is a positive constant, $\omega_0$ the resonant frequency and $\gamma$ the damping coefficient. For an electromagnetic wave of angular frequency $\omega \ll \omega_0$ in a material with $\gamma/\omega_0 \ll 1$, which of the following is true?",
        "options": [
            r"A. There is negligible absorption of the wave",
            r"B. The wave propagation is highly dispersive",
            r"C. There is strong absorption of the electromagnetic wave",
            r"D. The group velocity and the phase velocity will have opposite sign"
        ]
    },
    {
        "topic": "Plasma Electrodynamics, Dispersive Media & MHD",
        "tag": "2022 February",
        "text": r"A perfectly conducting fluid, of permittivity $\varepsilon$ and permeability $\mu$, flows with a uniform velocity $\vec{v}$ in the presence of time-dependent electric and magnetic fields $\vec{E}$ and $\vec{B}$, respectively. If there is a finite current density in the fluid, then:",
        "options": [
            r"A. $\nabla \times (\vec{v} \times \vec{B}) = \frac{\partial\vec{B}}{\partial t}$",
            r"B. $\nabla \times (\vec{v} \times \vec{B}) = -\frac{\partial\vec{B}}{\partial t}$",
            r"C. $\nabla \times (\vec{v} \times \vec{B}) = \varepsilon\mu \frac{\partial\vec{E}}{\partial t}$",
            r"D. $\nabla \times (\vec{v} \times \vec{B}) = -\varepsilon\mu \frac{\partial\vec{E}}{\partial t}$"
        ]
    },
    {
        "topic": "Plasma Electrodynamics, Dispersive Media & MHD",
        "tag": "2022 September",
        "text": r"A perfectly conducting fluid, of permittivity $\varepsilon$ and permeability $\mu$, flows with a uniform velocity $\vec{v}$ in the presence of time-dependent electric and magnetic fields $\vec{E}$ and $\vec{B}$, respectively. If there is a finite current density in the fluid, then:",
        "options": [
            r"A. $\nabla \times (\vec{v} \times \vec{B}) = \frac{\partial\vec{B}}{\partial t}$",
            r"B. $\nabla \times (\vec{v} \times \vec{B}) = -\frac{\partial\vec{B}}{\partial t}$",
            r"C. $\nabla \times (\vec{v} \times \vec{B}) = \varepsilon\mu \frac{\partial\vec{E}}{\partial t}$",
            r"D. $\nabla \times (\vec{v} \times \vec{B}) = -\varepsilon\mu \frac{\partial\vec{E}}{\partial t}$"
        ]
    },

    # =========================================================================
    # TOPIC 4: RELATIVISTIC ELECTRODYNAMICS, 4-VECTORS & FIELD INVARIANTS
    # =========================================================================
    {
        "topic": "Relativistic Electrodynamics, 4-Vectors & Field Invariants",
        "tag": "2012 June",
        "text": r"Which of the following quantities is Lorentz invariant under proper Lorentz transformations of the electromagnetic field?",
        "options": [
            r"A. $\vec{E} \times \vec{B}$",
            r"B. $E^2 - c^2 B^2$",
            r"C. $E^2 + c^2 B^2$",
            r"D. $E^2 B^2$"
        ]
    },
    {
        "topic": "Relativistic Electrodynamics, 4-Vectors & Field Invariants",
        "tag": "2017 December",
        "text": r"In an inertial frame $S$, the magnetic vector potential in a region of space is $\vec{A} = az\,\hat{x}$ (where $a$ is a constant) and the scalar potential is zero. The electric and magnetic fields seen by an inertial observer moving with velocity $v\hat{x}$ with respect to $S$ are, respectively (where $\gamma = 1/\sqrt{1 - v^2/c^2}$):",
        "options": [
            r"A. $0$ and $\gamma a\hat{j}$",
            r"B. $-va\gamma\hat{k}$ and $\gamma a\hat{i}$",
            r"C. $v\gamma a\hat{k}$ and $v\gamma a\hat{j}$",
            r"D. $v\gamma a\hat{k}$ and $\gamma a\hat{j}$"
        ]
    },
    {
        "topic": "Relativistic Electrodynamics, 4-Vectors & Field Invariants",
        "tag": "2017 December",
        "text": r"In the rest frame $S_1$ of a point particle with electric charge $q_1$, another point particle with electric charge $q_2$ moves with speed $v$ parallel to the $x$-axis at a perpendicular distance $l$. The magnitude of the electromagnetic force felt by $q_1$ due to $q_2$ when the distance between them is minimum is (where $\gamma = 1/\sqrt{1 - v^2/c^2}$):",
        "options": [
            r"A. $\frac{1}{4\pi\epsilon_0}\frac{q_1q_2}{\gamma l^2}$",
            r"B. $\frac{1}{4\pi\epsilon_0}\frac{\gamma q_1q_2}{l^2}$",
            r"C. $\frac{1}{4\pi\epsilon_0}\frac{\gamma q_1q_2}{l^2}\left(1 + \frac{v^2}{c^2}\right)$",
            r"D. $\frac{1}{4\pi\epsilon_0}\frac{q_1q_2}{\gamma l^2}\left(1 + \frac{v^2}{c^2}\right)$"
        ]
    },
    {
        "topic": "Relativistic Electrodynamics, 4-Vectors & Field Invariants",
        "tag": "2020 November",
        "text": r"The electric field due to a uniformly charged infinite line along the $z$-axis, as observed in the rest frame $S$ of the line charge, is $\vec{E}(\vec{r}) = \frac{\lambda(x\hat{i} + y\hat{j})}{2\pi\epsilon_0(x^2 + y^2)}$. In a frame $M$ moving with a constant speed $v$ with respect to $S$ along the $z$-direction, the electric field $\vec{E}'$ has components (where $\beta = v/c$ and $\gamma = 1/\sqrt{1 - \beta^2}$):",
        "options": [
            r"A. $E'_x = E_x$ and $E'_y = E_y$",
            r"B. $E'_x = \beta\gamma E_x$ and $E'_y = \beta\gamma E_y$",
            r"C. $E'_x = E_x/\gamma$ and $E'_y = E_y/\gamma$",
            r"D. $E'_x = \gamma E_x$ and $E'_y = \gamma E_y$"
        ]
    },
    {
        "topic": "Relativistic Electrodynamics, 4-Vectors & Field Invariants",
        "tag": "2025 June",
        "text": r"In a particular inertial frame, the electric field $\vec{E}$ and magnetic field $\vec{B}$ are $\vec{E} = E_0\hat{x}$ and $\vec{B} = \frac{E_0}{2c}\hat{x}$. Which of the following statements is true?",
        "options": [
            r"A. There exists an inertial frame where $\vec{E} = 0, \vec{B} \neq 0$",
            r"B. There exists no inertial frame where either $\vec{E} = 0$ or $\vec{B} = 0$",
            r"C. There exists an inertial frame where $\vec{B} = 0, \vec{E} \neq 0$",
            r"D. There exists an inertial frame where both $\vec{E} = 0$ and $\vec{B} = 0$"
        ]
    }
]

assert len(QUESTIONS) == 22, f"Expected 22 questions, got {len(QUESTIONS)}"

for i, q in enumerate(QUESTIONS):
    s = q["text"] + " " + " ".join(q["options"])
    pua = [c for c in s if "\ue000" <= c <= "\uf8ff"]
    assert not pua, f"Q.{i+1} has PUA: {pua}"

out_json = os.path.join(HERE, "electromagnetic-theory-advanced.json")
with open(out_json, "w", encoding="utf-8") as f:
    json.dump(QUESTIONS, f, indent=2, ensure_ascii=False)

print(f"Successfully saved {len(QUESTIONS)} questions to {out_json}")
