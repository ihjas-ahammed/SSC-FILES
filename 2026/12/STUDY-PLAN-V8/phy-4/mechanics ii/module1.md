### Questions Covered Solely by [Mechanics II – Module 1: Central Force Motion: The Kepler Problem]
*(Using existing dependencies: +2 Calculus & Gravitation Toolkit, Mechanics I prerequisites (Newton's laws, angular momentum, work–energy theorem, Lagrangian mechanics); zero future-module leakage from Modules 2–4 (`Hamill Ch. 11 Harmonic Motion`, `Ch. 13 Waves`, `Ch. 15 Accelerated Reference Frames`) or `Hamill §§10.10–10.12` (Orbital Mechanics / Perturbed Circular Orbit / Resonances). Source cutout: [mechanics-ii-textbook-module-1.pdf](file:///home/ihjas/Documents/GitHub/SSC-FILES/2026/12/STUDY-PLAN-V8/sem4-physics/mechanics%20ii/mechanics-ii-textbook-module-1.pdf) (`Hamill Ch. 10 §§10.1–10.9`, 30 pp., printed pp. 236–265 = cutout pp. 1–30).)*

#### Core 4th-Semester FYUGP Paper (`APH4CJ204` / `PHY4CJ204` — 1 Paper)
* **APH4CJ204 / PHY4CJ204 (April 2026, `D143639`):** **Q.1**, **Q.2**, **Q.3**, **Q.10**, **Q.11**, **Q.12**, **Q.19**

#### 2nd-Semester CBCSS Papers (`PHY2B02` / `APH2B02` / `PHY2B22` — 5 Papers)
* **PHY2B22 / PHY2B02 (April 2024, `D 103780`):** **Q.6**, **Q.9**, **Q.14**, **Q.17**, **Q.21**
* **PHY2B02 / APH2B02 (April 2023, `C 43200`):** **Q.4**, **Q.5**, **Q.16**, **Q.21**
* **PHY2B02 / APH2B02 (April 2022, 2021 Adm., `C 22101`):** **Q.4**, **Q.7**, **Q.9**, **Q.13**
* **PHY2B02 / APH2B02 (April 2022, 2020 Adm., `C 23888`):** **Q.4**, **Q.5**, **Q.16**, **Q.21**
* **PHY2B02 / APH2B02 (April 2022, 2019 Adm., `C 23887`):** **Q.18**

*(Borderline / Multi-Module Questions: **PHY2B22 Apr 2024 (`D 103780`) Q.14**, **PHY2B02 Apr 2022 (`C 23888`) Q.16**, and **PHY2B02 Apr 2022 (`C 23887`) Q.18** ask for the energy needed to put a 2000 kg satellite into an elliptic Earth orbit with perigee 1100 km and apogee 4100 km — this is included here because $E = -GMm/(2a)$ with $2a = r_p + r_a$ is fully derived in `§10.8` (`printed pp. 255–260`), though the satellite-launch framing also appears in `§10.10` (`Orbital Mechanics`, outside Module 1).)*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. APH4CJ204 / PHY4CJ204 (April 2026, `D143639`) – Q.1
*(Define central force? Show that motion is confined to a plane in central force motion.)*

* **Section 10.3 – Central Forces (`Book 1 pp. 238–242`; `Syllabus Unit 2`)**: Defines a central force $\mathbf{F}(\mathbf{r}) = f(r)\,\hat{r}$ directed along the position vector $\mathbf{r}$ from a fixed origin, and shows torque $\boldsymbol{\tau} = \mathbf{r} \times \mathbf{F} = \mathbf{0} \implies \mathbf{L} = \mathbf{r} \times \mathbf{p} = \text{const}$, so $\mathbf{r} \cdot \mathbf{L} = 0$ confines the trajectory to the plane perpendicular to $\mathbf{L}$.
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 2. APH4CJ204 / PHY4CJ204 (April 2026, `D143639`) – Q.2
*(Define Gravitational potential energy. Using the relationship between force and potential energy, obtain the expression for gravitational potential energy.)*

* **Section 10.3 – Central Forces & Section 10.5 – Energy and the Effective Potential Energy (`Book 1 pp. 238–249`; `Syllabus Units 2 & 4`)**: Since a central force is conservative ($\nabla \times \mathbf{F} = \mathbf{0}$), $U(r) = -\int_\infty^r f(r')\,dr'$. For Newton's gravitational force $f(r) = -GMm/r^2$, integrating from $\infty$ to $r$ yields $U(r) = -GMm/r$.
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 3. APH4CJ204 / PHY4CJ204 (April 2026, `D143639`) – Q.3
*(Describe Kepler's second law and its significance in understanding the equal area law of planetary motion.)*

* **Section 10.2 – Kepler's Laws, Section 10.3 – Central Forces & Section 10.9 – Kepler's Laws Revisited (`Book 1 pp. 238, 241–242, 261–264`; `Syllabus Units 1, 2, 8`)**: States the law of equal areas in equal times, $\frac{dA}{dt} = \frac{1}{2}r^2\dot{\theta} = \frac{L}{2\mu} = \text{const}$, demonstrating that Kepler's second law is a direct geometric consequence of angular momentum conservation under any central force.
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 4. APH4CJ204 / PHY4CJ204 (April 2026, `D143639`) – Q.10
*(Give the expression for effective potential for the motion of planet around sun. Give the significance of positive and negative terms in it. Draw the graph representing variation of effective potential with radial distance.)*

* **Section 10.5 – Energy and the Effective Potential Energy (`Book 1 pp. 246–250`; `Syllabus Unit 4`)**: Derives $V_{\text{eff}}(r) = \frac{L^2}{2\mu r^2} - \frac{k}{r}$ (with $k = GMm$), explaining the positive centrifugal barrier $+L^2/(2\mu r^2)$ (dominant at small $r$, preventing collapse) and the negative gravitational well $-k/r$ (dominant at large $r$, providing attraction), and sketching the $V_{\text{eff}}(r)$ curve with its minimum (circular orbit), bound ($E < 0$), and unbound ($E \ge 0$) regimes.
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 5. APH4CJ204 / PHY4CJ204 (April 2026, `D143639`) – Q.11
*(A particle is in a circular orbit under the action of an inverse cubed attractive central force given by $f(r) = -k/r^3$. Obtain an expression for the angular momentum and show that it is constant.)*

* **Section 10.3 – Central Forces & Section 10.4 – The Equation of Motion (`Book 1 pp. 238–245`; `Syllabus Units 2–3`)**: For a circular orbit of radius $r_0$, radial equation $m r_0 \dot{\theta}^2 = k/r_0^3 \implies L = m r_0^2 \dot{\theta} = \sqrt{mk}$, and since the force is central ($\tau = r \times f(r)\hat{r} = 0$), $\frac{dL}{dt} = 0$, proving $L = \sqrt{mk}$ is constant.
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 6. APH4CJ204 / PHY4CJ204 (April 2026, `D143639`) – Q.12
*(The perihelion of Halley's Comet is $88 \times 10^6\text{ km}$ and it has an eccentricity $e = 0.961$. (a) Determine the aphelion. (b) What is the speed of the comet when it is at perihelion? Given: Mass of Sun $= 1.989 \times 10^{30}\text{ kg}$.)*

* **Section 10.8 – The Equation of an Ellipse & Section 10.5 – Energy (`Book 1 pp. 246–249, 255–260`; `Syllabus Units 4 & 7`)**: Uses $r_p = a(1 - e)$ and $r_a = a(1 + e) = r_p \frac{1+e}{1-e} \approx 4.42 \times 10^9\text{ km}$, and energy conservation $\frac{1}{2}v_p^2 - \frac{GM}{r_p} = -\frac{GM}{2a}$ (giving $v_p = \sqrt{\frac{GM(1+e)}{r_p}} \approx 54.4\text{ km/s}$).
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 7. APH4CJ204 / PHY4CJ204 (April 2026, `D143639`) – Q.19
*(State Kepler's laws of planetary motion. Prove second and third law.)*

* **Section 10.2 – Kepler's Laws & Section 10.9 – Kepler's Laws Revisited (`Book 1 pp. 238, 261–264`; `Syllabus Units 1 & 8`)**: States all three laws; proves the second law from $\frac{dA}{dt} = \frac{L}{2\mu} = \text{const}$ and the third law by integrating $\int_0^T dt = \frac{2\mu}{L} \pi a b$ with $b = a\sqrt{1-e^2}$ and $\alpha = \frac{L^2}{\mu k} = a(1-e^2)$ to obtain $T^2 = \frac{4\pi^2}{G(M+m)}a^3$.
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 8. PHY2B22 / PHY2B02 (April 2024, `D 103780`) – Q.6
*(Explain the terms: (a) Apogee; and (b) Perigee.)*

* **Section 10.8 – The Equation of an Ellipse (`Book 1 pp. 255–260`; `Syllabus Unit 7`)**: Defines **perigee** ($r_{\min} = a(1 - e)$, closest approach to Earth) and **apogee** ($r_{\max} = a(1 + e)$, farthest point from Earth) on an elliptical orbit with Earth at one focus.
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 9. PHY2B22 / PHY2B02 (April 2024, `D 103780`) – Q.9
*(What is a central force? Show that the motion of a particle under central force is always confined to a single plane.)*

* **Section 10.3 – Central Forces (`Book 1 pp. 238–242`; `Syllabus Unit 2`)**: Defines $\mathbf{F}(\mathbf{r}) = f(r)\hat{r}$ and proves $\mathbf{L} = \text{const} \implies \mathbf{r} \cdot \mathbf{L} = 0$ (planar orbit).
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 10. PHY2B22 / PHY2B02 (April 2024, `D 103780`) – Q.14
*(A satellite $m = 2000\text{ kg}$ is in elliptic orbit about the Earth. At perigee it has an altitude of $1100\text{ km}$ and at apogee its altitude is $4100\text{ km}$. Calculate the energy needed to put the satellite into orbit by neglecting losses due to friction.)*

* **Section 10.5 – Energy & Section 10.8 – The Equation of an Ellipse (`Book 1 pp. 246–249, 255–260`; `Syllabus Units 4 & 7`)**: With $R_E \approx 6370\text{ km}$, $r_p = R_E + 1100\text{ km}$, $r_a = R_E + 4100\text{ km}$, semi-major axis $a = (r_p + r_a)/2 = 8970\text{ km}$. Total orbital energy is $E_{\text{orb}} = -\frac{GM_E m}{2a}$, and initial energy on Earth's surface (neglecting Earth's rotation) is $E_0 = -\frac{GM_E m}{R_E}$, so energy required is $\Delta E = E_{\text{orb}} - E_0 = GM_E m\left(\frac{1}{R_E} - \frac{1}{2a}\right) \approx 8.07 \times 10^{10}\text{ J}$.
* *(Self-contained in Mechanics II – Module 1; overlaps with `§10.10` Orbital Mechanics framing)*

---

#### 11. PHY2B22 / PHY2B02 (April 2024, `D 103780`) – Q.17
*(Titan, mean orbital radius $1.22 \times 10^9\text{ m}$, orbital period $15.95\text{ days}$; Hyperion orbits at $1.48 \times 10^9\text{ m}$. Use Kepler's third law to predict Hyperion's orbital period in days.)*

* **Section 10.2 – Kepler's Laws & Section 10.9 – Kepler's Laws Revisited (`Book 1 pp. 238, 261–264`; `Syllabus Units 1 & 8`)**: Applies $T_2 = T_1 (r_2/r_1)^{3/2} = 15.95 \times (1.48/1.22)^{3/2} \approx 21.3\text{ days}$.
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 12. PHY2B22 / PHY2B02 (April 2024, `D 103780`) – Q.21
*(State and prove Kepler's laws of planetary motion. Prove third law.)*

* **Section 10.2 – Kepler's Laws, Section 10.7 – Equation of the Orbit & Section 10.9 – Kepler's Laws Revisited (`Book 1 pp. 238, 251–264`; `Syllabus Units 1, 6, 8`)**: States all three laws; derives the conic-section orbit $r(\theta) = \frac{\alpha}{1 + e\cos\theta}$ for $E < 0$ (ellipse, Law 1), constant areal velocity $\frac{dA}{dt} = \frac{L}{2\mu}$ (Law 2), and $T^2 = \frac{4\pi^2}{G(M+m)}a^3$ (Law 3).
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 13. PHY2B02 / APH2B02 (April 2023, `C 43200`) – Q.4
*(State law of equal areas. How is it related to angular momentum?)*

* **Section 10.2 – Kepler's Laws & Section 10.3 – Central Forces (`Book 1 pp. 238, 241–242`; `Syllabus Units 1–2`)**: States Kepler's second law and shows $\frac{dA}{dt} = \frac{1}{2}r^2\dot{\theta} = \frac{L}{2\mu}$.
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 14. PHY2B02 / APH2B02 (April 2023, `C 43200`) – Q.5
*(Define central force motion and list any two features of central force motion.)*

* **Section 10.3 – Central Forces (`Book 1 pp. 238–242`; `Syllabus Unit 2`)**: Defines $\mathbf{F}(\mathbf{r}) = f(r)\hat{r}$ and lists key features: (1) angular momentum $\mathbf{L}$ is conserved, (2) motion is confined to a fixed plane, (3) areal velocity is constant, (4) central forces are conservative.
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 15. PHY2B02 / APH2B02 (April 2023, `C 43200`) – Q.16
*(Define central force. Give some examples of central forces.)*

* **Section 10.3 – Central Forces (`Book 1 pp. 238–242`; `Syllabus Unit 2`)**: Defines central force $\mathbf{F} = f(r)\hat{r}$ and gives examples: Newtonian gravitational force ($-GMm/r^2\,\hat{r}$), Coulomb electrostatic force ($q_1 q_2/(4\pi\varepsilon_0 r^2)\,\hat{r}$), and isotropic harmonic oscillator restoring force ($-kr\,\hat{r}$).
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 16. PHY2B02 / APH2B02 (April 2023, `C 43200`) – Q.21
*(Explain central force motion as a one body problem. Derive the general solution.)*

* **Section 10.4 – The Equation of Motion, Section 10.6 – Solving the Radial Equation of Motion & Section 10.7 – The Equation of the Orbit (`Book 1 pp. 243–245, 250–254`; `Syllabus Units 3, 5, 6`)**: Separates center-of-mass and relative coordinates $\mathbf{r} = \mathbf{r}_1 - \mathbf{r}_2$ using reduced mass $\mu = \frac{m_1 m_2}{m_1 + m_2}$, obtains the radial equation $\mu(\ddot{r} - r\dot{\theta}^2) = f(r)$, substitutes $u = 1/r$ to get $\frac{d^2u}{d\theta^2} + u = -\frac{\mu}{L^2 u^2} f(1/u)$, and solves for $f(r) = -k/r^2$ to obtain $r(\theta) = \frac{\alpha}{1 + e\cos(\theta - \theta_0)}$.
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 17. PHY2B02 / APH2B02 (April 2022, 2021 Adm., `C 22101`) – Q.4
*(Explain the terms: (a) Apogee, and (b) Perigee.)*

* **Section 10.8 – The Equation of an Ellipse (`Book 1 pp. 255–260`; `Syllabus Unit 7`)**: Defines apogee $r_a = a(1+e)$ and perigee $r_p = a(1-e)$.
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 18. PHY2B02 / APH2B02 (April 2022, 2021 Adm., `C 22101`) – Q.7
*(Define central force motion and list any two features of central force motion.)*

* **Section 10.3 – Central Forces (`Book 1 pp. 238–242`; `Syllabus Unit 2`)**: Defines central force and lists conserved $\mathbf{L}$, planar trajectory, constant areal velocity, and conservative potential.
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 19. PHY2B02 / APH2B02 (April 2022, 2021 Adm., `C 22101`) – Q.9
*(Two particles are interacting under a central force. Explain how a two-body problem can be reduced to a one-body problem.)*

* **Section 10.4 – The Equation of Motion (`Book 1 pp. 243–245`; `Syllabus Unit 3`)**: Introduces center-of-mass vector $\mathbf{R} = \frac{m_1 \mathbf{r}_1 + m_2 \mathbf{r}_2}{m_1 + m_2}$ (moving at constant velocity) and relative vector $\mathbf{r} = \mathbf{r}_1 - \mathbf{r}_2$, reducing the Lagrangian/equation of motion to $\mu \ddot{\mathbf{r}} = \mathbf{F}(\mathbf{r})$ with reduced mass $\mu = \frac{m_1 m_2}{m_1 + m_2}$.
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 20. PHY2B02 / APH2B02 (April 2022, 2021 Adm., `C 22101`) – Q.13
*(State and prove Kepler's third law.)*

* **Section 10.2 – Kepler's Laws & Section 10.9 – Kepler's Laws Revisited (`Book 1 pp. 238, 261–264`; `Syllabus Units 1 & 8`)**: States $T^2 \propto a^3$ and proves $T^2 = \frac{4\pi^2}{G(M+m)}a^3$ via ellipse area $\pi ab$ and constant areal velocity $\frac{L}{2\mu}$.
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 21. PHY2B02 / APH2B02 (April 2022, 2020 Adm., `C 23888`) – Q.4
*(Explain the terms: (a) Apogee; and (b) Perigee.)*

* **Section 10.8 – The Equation of an Ellipse (`Book 1 pp. 255–260`; `Syllabus Unit 7`)**: Defines apogee $r_a = a(1+e)$ and perigee $r_p = a(1-e)$.
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 22. PHY2B02 / APH2B02 (April 2022, 2020 Adm., `C 23888`) – Q.5
*(What is a central force? Show that the motion of a particle under central force is always confined to a single plane.)*

* **Section 10.3 – Central Forces (`Book 1 pp. 238–242`; `Syllabus Unit 2`)**: Defines central force and proves $\mathbf{L} = \text{const} \implies \mathbf{r}\cdot\mathbf{L} = 0$.
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 23. PHY2B02 / APH2B02 (April 2022, 2020 Adm., `C 23888`) – Q.16
*(Satellite $m = 2000\text{ kg}$ in elliptic orbit: perigee altitude $1100\text{ km}$, apogee altitude $4100\text{ km}$. Calculate energy needed to put it into orbit.)*

* **Section 10.5 – Energy & Section 10.8 – The Equation of an Ellipse (`Book 1 pp. 246–249, 255–260`; `Syllabus Units 4 & 7`)**: Computes $\Delta E = GM_E m\left(\frac{1}{R_E} - \frac{1}{r_p + r_a}\right) \approx 8.07 \times 10^{10}\text{ J}$.
* *(Self-contained in Mechanics II – Module 1; overlaps with `§10.10` Orbital Mechanics framing)*

---

#### 24. PHY2B02 / APH2B02 (April 2022, 2020 Adm., `C 23888`) – Q.21
*(State and prove Kepler's laws of planetary motion. Show that the areal velocity of a planet around the sun is constant.)*

* **Section 10.2 – Kepler's Laws, Section 10.3 – Central Forces & Section 10.9 – Kepler's Laws Revisited (`Book 1 pp. 238, 241–242, 261–264`; `Syllabus Units 1, 2, 8`)**: States all three laws, proves $\frac{dA}{dt} = \frac{L}{2\mu} = \text{const}$, and derives $T^2 = \frac{4\pi^2}{G(M+m)}a^3$.
* *(Self-contained in Mechanics II – Module 1)* No external module dependencies required.

---

#### 25. PHY2B02 / APH2B02 (April 2022, 2019 Adm., `C 23887`) – Q.18
*(Satellite $m = 2000\text{ kg}$ in elliptic orbit: perigee altitude $1100\text{ km}$, apogee altitude $4100\text{ km}$. Calculate energy needed to put it into orbit.)*

* **Section 10.5 – Energy & Section 10.8 – The Equation of an Ellipse (`Book 1 pp. 246–249, 255–260`; `Syllabus Units 4 & 7`)**: Computes $\Delta E = GM_E m\left(\frac{1}{R_E} - \frac{1}{r_p + r_a}\right) \approx 8.07 \times 10^{10}\text{ J}$.
* *(Self-contained in Mechanics II – Module 1; overlaps with `§10.10` Orbital Mechanics framing)*
