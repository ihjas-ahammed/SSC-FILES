### Questions Covered Solely by [Nanoscience and Technology – Module 1: Introduction of Nanoscale Science]
*(Using existing dependencies: Plus-Two Quantum/Modern Physics & Calculus prerequisites; zero future-module leakage from Modules 2–5 (`Nanostructures`, `Synthesis of Nanomaterials`, `Analysis Techniques`, `Applications`) or prerequisite `Materials Science`)*

#### Nanoscience and Technology Papers (`PHY6B13(E2)` / `PHY6B14(EL2)`)
* **PHY6B13 (E2) (March 2022, `C 20228`):** **Q.9**, **Q.12**, **Q.13**, **Q.15**, **Q.22**, **Q.31**
* **PHY6B14 (EL2) (March 2022, `C 20663`):** **Q.3**, **Q.5**, **Q.6**, **Q.14**, **Q.21**

#### Materials Science Papers (`PHY4E11`, `PHY5EJ302`, `PHY6B13(E3)`, `PHY6B14(EL3)`)
* **PHY4E11 (March 2020, PG `C 80721`), PHY5EJ302(1) (November 2026, `D153954`), PHY5EJ302(2) (November 2026, `D153504`), PHY6B13 (March/April 2018, `D 40054`), PHY6B13 (March 2019, `C 60060`), PHY6B13 (March 2020, `C 80286`), PHY6B13 (E3) (March 2022, `C 20229`), PHY6B14 (EL3) (March 2022, `C 20664`), PHY6B14 (EL3) (March 2025, `D 120210`), PHY6B14 (EL3) (April 2026, `D 140220`):** *None*

*(Borderline / Multi-Module Questions: **PHY6B13(E2) Q.2** asks for the quantum tunnelling mechanism in STM (`Book 1 §5.3.6(c)`, p. 95 & Fig. 5.21), while full STM operation and modes belong to **Module 4** (`Unit 19`); **PHY6B13(E2) Q.6** and **PHY6B14(EL2) Q.17** cover Atomic Force Microscopy (briefly illustrated in `Book 1 §5.2(2)` Fig. 5.2(b) and Ref. [2], p. 107), which formally belongs to **Module 4** (`Unit 19`); **PHY6B13(E2) Q.19** asks for dimensional classification of nanomaterials (`0D, 1D, 2D` confinement appear in `Book 1 §5.3.6(d)–(f)` and `Book 2 §1.5`, while full `0D–3D` nanostructure classification belongs to **Module 2** `Unit 7`); **PHY6B14(EL2) Q.12** ("molecular machine") touches Eric Drexler's frictionless molecular wheels/rotary motors in `Book 1 §5.2(3)`, while molecular machines as functional nanostructures extend beyond Module 1; **PHY5EJ302(2) Q.6** ("nanocrystalline solids" and advantages) relates to quantum-confinement bandgap tuning in `Book 1 §5.3.6(i)` Table 5.2 but is framed under `Materials Science`.)*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. PHY6B13 (E2) (March 2022, `C 20228`) – Q.9
*(True/False: A quantum particle will be fully reflected even if it has enough energy to propagate past a step potential $V_0$.)*

* **Book 1 §5.3.6(b) Applications of Schrödinger Equation — Potential step: Reflection and tunnelling: Quantum leak** *(Syllabus Unit 2, pp. 90–91, Eqs. (5.54)–(5.61) — proves that for $E > V_0$, transmission coefficient $T = \frac{4 k_1 k_2}{(k_1 + k_2)^2} > 0$ and reflection coefficient $R = \left(\frac{k_1 - k_2}{k_1 + k_2}\right)^2 < 1$ with $T + R = 1$, so the particle is only **partially** reflected, making the statement **False**.)*
* *(Connected Unexamined Module 1 Topic — Book 1 §5.3.5 Schrödinger Equation)* Matching boundary conditions at $x = 0$ requires $\psi(x)$ to be continuous, single-valued, and have a continuous first derivative $d\psi/dx$ across finite potential steps (Fig. 5.14).
* *(Self-contained in Nanoscience and Technology – Module 1)* No external module dependencies required.

#### 2. PHY6B13 (E2) (March 2022, `C 20228`) – Q.12
*(Explain tunnelling current.)*

* **Book 1 §5.3.6(c) Applications of Schrödinger Equation — Specific case of tunnelling: Penetration of barrier** *(Syllabus Unit 2, pp. 94–95, Eqs. (5.70)–(5.72) & Fig. 5.21 — explains how particles with $E < V_0$ penetrate a finite potential barrier of width $d$ with transmission probability $T \approx \frac{16 E (V_0 - E)}{V_0^2} e^{-2 k_3 d}$, producing an exponentially distance-dependent electric tunnelling current under an applied bias across a narrow gap.)*
* *(Self-contained in Nanoscience and Technology – Module 1)* No external module dependencies required.

#### 3. PHY6B13 (E2) (March 2022, `C 20228`) – Q.13
*(Define zero-dimensional nanostructures.)*

* **Book 1 §5.3.6(d) Applications of Schrödinger Equation — Potential box: Trapped particle in 3D: Nanodot** *(Syllabus Unit 2, pp. 95–97 — defines 3D-confined quantum dots / nanoparticles of nanometric dimensions ($1$–$100\text{ nm}$ along all three axes) having discrete energy levels $E_{n_x, n_y, n_z}$.)*
* **Book 2 §1.5 Electron Confinement** & **§1.5.2 Density of States — Density of States for a Zero Dimensional (0-D) Solid** *(Syllabus Units 3–4, pp. 21, 24 — characterizes 0D materials as systems confined in all three dimensions with zero translational freedom and delta-function density of states $D(E) = \sum_{\varepsilon_i}\delta(E - \varepsilon_i)$.)*
* *(Connected Unexamined Module 1 Topic — Book 1 §5.3.6(d) 3D Nanodot Eigenvalues & Degeneracy)* Explicitly gives $\psi_{n_x,n_y,n_z} = (2/L)^{3/2}\sin(n_x\pi x/L)\sin(n_y\pi y/L)\sin(n_z\pi z/L)$ and $E_{n_x,n_y,n_z} = \frac{h^2}{8mL^2}(n_x^2 + n_y^2 + n_z^2)$ (e.g., 3-fold degeneracy of the first excited level $E_{211} = E_{121} = E_{112}$).
* *(Self-contained in Nanoscience and Technology – Module 1)* No external module dependencies required.

#### 4. PHY6B13 (E2) (March 2022, `C 20228`) – Q.15
*(Name two applications of the Schrödinger equation.)*

* **Book 1 §5.3.6 Applications of Schrödinger Equation** *(Syllabus Unit 2, pp. 88–103 — solves for quantized energies and wavefunctions in (a) 1D infinite potential well, (b)–(c) potential step and finite-barrier quantum tunnelling, (d)–(f) 3D nanodots, 2D nanosheets, and 1D nanowires, (g) hydrogenic atoms, and (h) excitons.)*
* *(Connected Unexamined Module 1 Topic — Book 1 §5.3.5 Schrödinger Equation)* Derives both the 1D/3D time-dependent Schrödinger equation $-\frac{\hbar^2}{2m}\nabla^2\Psi + U\Psi = i\hbar\frac{\partial\Psi}{\partial t}$ and time-independent form $-\frac{\hbar^2}{2m}\frac{d^2\psi}{dx^2} + U\psi = E\psi$ from Maxwell-like wave equations and de Broglie relations.
* *(Self-contained in Nanoscience and Technology – Module 1)* No external module dependencies required.

#### 5. PHY6B13 (E2) (March 2022, `C 20228`) – Q.22
*(Explain the quantum confinement effect in nanomaterials.)*

* **Book 1 §5.3.6(i) Applications of Schrödinger Equation — Quantum confinement effect in nanomaterials** *(Syllabus Unit 3, pp. 103–105, Eq. (5.88), Table 5.2, & Figs. 5.30–5.31 — explains that when crystallite size $r$ shrinks to the exciton Bohr radius, continuous bulk bands split into discrete levels and the bandgap widens ($\Delta E = \frac{h^2 n^2}{8\mu r^2} - \frac{1.8 e^2}{\epsilon r} - 0.248 E_R^*$), producing a blue-shift in optical absorption and photoluminescence.)*
* **Book 2 §1.5 Electron Confinement** *(Syllabus Unit 3, pp. 21–26 — connects 3D/2D/1D spatial confinement to quantized energy levels and modified densities of states.)*
* *(Connected Unexamined Module 1 Topic — Book 1 §5.1 Introduction & §5.2 Size-Effects in Smaller Systems: Pre-Quantum)* Contrasts quantum confinement against classical pre-quantum scaling: increased pendulum frequency $\nu = \frac{1}{2\pi}\sqrt{g/l}$, reduced thermal time constant $\tau_{\text{th}} = lCV/(k_{\text{Th}}a)$, and disappearance of friction in nested CNTs and bacterial flagella rotary motors.
* *(Connected Unexamined Module 1 Topic — Book 1 §5.3.6(h) Excitons & Ref. [14] Effective Mass)* Defines photo-excited Coulomb-bound electron-hole pairs (delocalized Mott-Wannier excitons in high-$\epsilon$ semiconductors vs. tightly bound Frenkel excitons), reduced mass $\mu = [(m_e^*)^{-1} + (m_h^*)^{-1}]^{-1}$, and semiconductor effective mass $m^* = \hbar^2(d^2E/dk^2)^{-1}$.
* *(Self-contained in Nanoscience and Technology – Module 1)* No external module dependencies required.

#### 6. PHY6B13 (E2) (March 2022, `C 20228`) – Q.31
*(Derive an energy expression for an electron trapped in a nanosheet.)*

* **Book 1 §5.3.6(e) Applications of Schrödinger Equation — Electron trapped in 2D plane: Nanosheet** *(Syllabus Unit 2, pp. 97–98, Eqs. (5.77)–(5.78) & Fig. 5.24 — separates the 3D Schrödinger equation for confinement along $Z$ ($0 < z < t$, $V = \infty$ outside) and free plane-wave motion along $X$ and $Y$, deriving $\psi_n(x, y, z) = \left(\frac{2}{t}\right)^{1/2} \sin\!\left(\frac{n_z \pi z}{t}\right) e^{i k_x x} e^{i k_y y}$ and total energy $E_n = \left[\frac{h^2}{8 m t^2}\right] n_z^2 + \frac{\hbar^2 k_x^2}{2m} + \frac{\hbar^2 k_y^2}{2m}$.)*
* *(Connected Unexamined Module 1 Topic — Book 1 §5.3.6(f) Electrons moving in one-dimension: Nanowire/rod/belt)* Confining the electron along *two* transverse axes ($Y$ and $Z$ of thickness $t$, free only along $X$) gives $\psi_n = \left(\frac{2}{t}\right)\sin\!\left(\frac{n_y\pi y}{t}\right)\sin\!\left(\frac{n_z\pi z}{t}\right)e^{ik_x x}$ and $E_n = \left(\frac{h^2}{8md^2}\right)(n_y^2 + n_z^2) + \frac{\hbar^2 k_x^2}{2m}$.
* *(General Physics/Math Dependency)* Separation of variables in 3D Cartesian partial differential equations.

#### 7. PHY6B14 (EL2) (March 2022, `C 20663`) – Q.3
*(Plot the density of states versus energy curve of a quantum well.)*

* **Book 2 §1.5 Electron Confinement** & **§1.5.2 Density of States — Density of States in a Two Dimensional (2-D) Potential Box, Thin Film** *(Syllabus Unit 5, pp. 21, 25, Eq. (1.47) & Fig. 1.11 — identifies a quantum well / thin film as 1D-confined (2D free motion) with piecewise-constant staircase density of states $D(E) = \sum_{\varepsilon_i < E} 1$, jumping by a constant step at each sub-band threshold $\varepsilon_i$.)*
* *(Connected Unexamined Module 1 Topic — Book 2 §1.5.2 Density of States for 1D Wire and 3D Bulk Box)* Directly contrasts the 2D staircase DOS against 1D wire van Hove singularities $D(E) = \sum_{\varepsilon_i<E}(E-\varepsilon_i)^{-1/2}$ (Fig. 1.10) and 3D bulk box $D(E) \propto E^{1/2}$ (Fig. 1.12), as well as 0D discrete $\delta$-peaks (Fig. 1.9).
* *(Self-contained in Nanoscience and Technology – Module 1)* No external module dependencies required.

#### 8. PHY6B14 (EL2) (March 2022, `C 20663`) – Q.5
*(Explain what is meant by quantum mechanical tunneling.)*

* **Book 1 §5.3.6(b) Potential step: Reflection and tunnelling: Quantum leak** & **§5.3.6(c) Specific case of tunnelling: Penetration of barrier** *(Syllabus Unit 2, pp. 92–95, Eqs. (5.62)–(5.72) & Fig. 5.20 — defines tunnelling as the non-zero probability of a quantum particle with energy $E < V_0$ penetrating and transmitting through a classically forbidden finite potential barrier via an exponentially decaying wavefunction $e^{-k_3 x}$ inside the barrier.)*
* *(Connected Unexamined Module 1 Topic — Book 1 §5.3.2 Wave-particle Duality: de Broglie Wavelength)* Tunnelling and standing-wave ripples stem from matter-wave duality ($\lambda = h/p$), established alongside Young's double-slit, Planck's $E = nh\nu$, photoelectric effect ($h\nu = \phi + \text{KE}_{\max}$), and Davisson-Germer electron diffraction (Fig. 5.10).
* *(Self-contained in Nanoscience and Technology – Module 1)* No external module dependencies required.

#### 9. PHY6B14 (EL2) (March 2022, `C 20663`) – Q.6
*(State the basic assumptions in the Bohr model of the hydrogen atom.)*

* **Book 1 §5.3.1 Bohr's Model of Hydrogen Atom** *(Syllabus Unit 1, pp. 76–77, Eqs. (5.7)–(5.14) — states the semi-classical assumptions: (1) an electron orbits the nucleus of charge $+Ze$ under Coulomb attraction balancing centripetal force; (2) orbital angular momentum is quantized as $L = m_e v r = n h/(2\pi)$ yielding stable non-radiating stationary orbits of radius $r_n = n^2 a_0/Z$ and energy $E_n = -13.6\,Z^2/n^2\text{ eV}$; and (3) discrete radiation $\Delta E = h\nu = E_f - E_i$ is emitted or absorbed during transitions between allowed orbits.)*
* *(Connected Unexamined Module 1 Topic — Book 1 §5.3.2 de Broglie Standing Waves & §5.3.6(g) One-electron atoms: The hydrogen atom)* Connects Bohr orbits to integer de Broglie wavelengths $2\pi r = n\lambda$ (Fig. 5.9) and generalizes to the 3D spherical-polar Schrödinger wavefunction $\Psi_{n,l,m_l}(r,\theta,\phi) = R_{n,l}(r)\Theta_{l,m_l}(\theta)\Phi_{m_l}(\phi)$ with quantum numbers $n, l, m_l$ and $2p$ orbital surface plots (Table 5.1, Fig. 5.28).
* *(Self-contained in Nanoscience and Technology – Module 1)* No external module dependencies required.

#### 10. PHY6B14 (EL2) (March 2022, `C 20663`) – Q.14
*(Discuss the quantum confinement effects in nanomaterials.)*

* **Book 1 §5.3.6(i) Quantum confinement effect in nanomaterials** *(Syllabus Unit 3, pp. 103–105, Eq. (5.88), Table 5.2, & Figs. 5.30–5.31 — explains spatial restriction of carriers/excitons when particle dimensions approach the exciton Bohr radius, leading to discrete energy quantization, increased effective bandgap ($\Delta E \propto 1/r^2$), and optical blue-shift in absorption/photoluminescence spectra.)*
* **Book 2 §1.5 Electron Confinement** & **§1.5.2 Density of States** *(Syllabus Units 3–6, pp. 21–26 — contrasts bulk $E^{1/2}$ DOS against 2D step, 1D $E^{-1/2}$ peaks, and 0D discrete delta-function DOS.)*
* *(Connected Unexamined Module 1 Topic — Book 1 §5.3.6(h) Excitons & §5.3.6(i) Brus Bandgap Shift)* Incorporates Mott-Wannier vs. Frenkel excitons and the quantitative Brus-type bandgap shift $\Delta E = \frac{h^2 n^2}{8\mu r^2} - \frac{1.8 e^2}{\epsilon r} - 0.248 E_R^*$ explaining blue-shifted PL peaks (`Fig. 5.31`).
* *(Self-contained in Nanoscience and Technology – Module 1)* No external module dependencies required.

#### 11. PHY6B14 (EL2) (March 2022, `C 20663`) – Q.21
*(Explain an infinite square well potential and obtain the eigenfunctions and eigenvalues of a particle confined to an infinite square well.)*

* **Book 1 §5.3.6(a) Infinite potential well: A confined particle in 1D** *(Syllabus Unit 2, pp. 88–90, Eqs. (5.44)–(5.51) & Figs. 5.15–5.16 — sets $U(x) = 0$ for $0 < x < L$ and $U = \infty$ outside, applies boundary conditions $\psi(0) = \psi(L) = 0$ to $\frac{d^2\psi}{dx^2} + k^2\psi = 0$, and normalizes $\int_0^L |\psi|^2 dx = 1$ to derive $\psi_n(x) = \sqrt{\frac{2}{L}}\sin\!\left(\frac{n\pi x}{L}\right)$ and $E_n = \frac{n^2 h^2}{8 m L^2}$ ($n = 1, 2, 3, \dots$).) *
* **Book 2 §1.5.1 Particle in a Box** *(Syllabus Unit 2, pp. 22–23, Eqs. (1.35)–(1.41) & Figs. 1.7–1.8 — derives the same quantized eigenfunctions and eigenvalues and explains why $n = 0$ is excluded.)*
* *(Connected Unexamined Module 1 Topic — Book 1 §5.3.3 Wave Function, §5.3.4 Heisenberg Uncertainty & Wave Packet, & §5.3.6(a) Two-Particle Wavefunction)* Uses probability density $|\psi|^2$ normalization ($\int |\psi|^2 d\tau = 1$), explains nonzero ground-state kinetic energy $E_1 > 0$ via $\Delta x \Delta p \ge \hbar/2$ (and wave-packet phase vs. group velocity $v_{\text{ph}} = \omega/k = c^2/v$, $v_g = d\omega/dk = v$), and extends to two non-interacting particles $\Psi_{n_1 n_2} = \psi_{n_1}(x_1)\psi_{n_2}(x_2)$.
* *(General Physics/Math Dependency)* Second-order linear ordinary differential equations and definite integral $\int_0^L \sin^2(n\pi x/L)\,dx = L/2$.
