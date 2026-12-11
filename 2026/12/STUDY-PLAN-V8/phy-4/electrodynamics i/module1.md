### Questions Covered Solely by [Electrodynamics I – Module 1: Vector Analysis]
*(Using existing dependencies: +2 Vector & Calculus Toolkit and General Physics foundations; zero future-module leakage from Modules 2–4 (`Griffiths Ch. 2 Electrostatics`, `Ch. 5 Magnetostatics`, `Murugeshan Ch. 6 & 10 Electrical Measurements`) or `Griffiths §§1.5–1.6` (Dirac delta & Helmholtz theorem). Source cutout: [electrodynamics-i-textbook-module-1.pdf](file:///home/ihjas/Documents/GitHub/SSC-FILES/2026/12/STUDY-PLAN-V8/sem4-physics/electrodynamics%20i/electrodynamics-i-textbook-module-1.pdf) (`Griffiths Ch. 1 §§1.1–1.4`, 42 pp., PDF page = printed page).)*

#### Core 4th-Semester FYUGP Paper (`APH4CJ203` / `PHY4CJ203` — 1 Paper)
* **APH4CJ203 / PHY4CJ203 (April 2026, `D143638`):** **Q.1**, **Q.2**, **Q.3**, **Q.11**

#### 3rd/4th-Semester CBCSS Papers (`PHY3B03` / `APH3B03`, `PHY4B04` / `APY4B04` — 5 Papers)
* **PHY3B03 / APH3B03 (November 2025, `D 131488`):** **Q.1**, **Q.4**, **Q.8**, **Q.12**, **Q.13**, **Q.14**
* **PHY3B03 / APH3B03 (November 2022, `D 31828`):** **Q.1**, **Q.13**, **Q.20**
* **PHY3B03 / APH3B03 (November 2021, `D 12039`):** **Q.13**, **Q.20**
* **PHY4B04 / APY4B04 (April 2020, `C 80923`):** *None*
* **PHY4B04 / APY4B04 (April 2018, `D 41960`):** *None*

*(Borderline / Multi-Module Questions: **PHY3B03 Nov 2021 (`D 12039`) Q.14** asks whether $\mathbf{E} = k[xy\hat{x} + 2yz\hat{y} + 3xz\hat{z}]$ is a possible electrostatic field — computing $\nabla \times \mathbf{E}$ uses Module 1 (`§1.2.5`), while the criterion $\nabla \times \mathbf{E} = \mathbf{0}$ belongs to **Module 2** (`§2.2.4`). Similarly, **PHY4B04 Apr 2020 (`C 80923`) Q.3, Q.26, Q.30, Q.31** and **PHY3B03 Nov 2022 (`D 31828`) Q.15** apply Module 1 gradient (`§1.2.2`), curl (`§1.2.5`), and spherical divergence (`§1.4.1`) operators directly to electrostatic potential $V$, vector potential $\mathbf{A}$, and Gauss's law $\nabla \cdot \mathbf{E} = \rho/\varepsilon_0$ from **Modules 2–3**.)*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. APH4CJ203 / PHY4CJ203 (April 2026, `D143638`) – Q.1
*(State and explain the fundamental theorem for divergences. Give its geometrical interpretation.)*

* **Section 1.3.4 – The Fundamental Theorem for Divergences (`Book 1 pp. 31–32`; `Syllabus Unit 3`)**: States Gauss's/Ostrogradsky's divergence theorem $\int_{\mathcal{V}} (\nabla \cdot \mathbf{v})\,d\tau = \oint_{\mathcal{S}} \mathbf{v} \cdot d\mathbf{a}$, interpreting the volume integral of local sources/sinks as the net outward flux through the closed bounding surface $\mathcal{S}$.
* *(Self-contained in Electrodynamics I – Module 1)* No external module dependencies required.

---

#### 2. APH4CJ203 / PHY4CJ203 (April 2026, `D143638`) – Q.2
*(Using a suitable example, show that the curl of a vector is a vector quantity.)*

* **Section 1.2.5 – The Curl (`Book 1 pp. 18–20`; `Syllabus Unit 2`)**: Defines $\nabla \times \mathbf{v}$ via the determinant of unit vectors $(\hat{x}, \hat{y}, \hat{z})$, partial derivatives, and components $(v_x, v_y, v_z)$, showing with a concrete field (e.g. $\mathbf{v} = -y\hat{x} + x\hat{y} \implies \nabla \times \mathbf{v} = 2\hat{z}$) that the curl has both magnitude and axial direction (normal to the plane of circulation).
* *(Connected Unexamined Module 1 Topic — Product Rules, `Book 1 §1.2.6 pp. 20–22`)*: Unexamined sibling differential identities in Unit 2 — the six product rules for $\nabla(fg)$, $\nabla(\mathbf{A}\cdot\mathbf{B})$, $\nabla\cdot(f\mathbf{A})$, $\nabla\cdot(\mathbf{A}\times\mathbf{B})$, $\nabla\times(f\mathbf{A})$, and $\nabla\times(\mathbf{A}\times\mathbf{B})$.
* *(Self-contained in Electrodynamics I – Module 1)* No external module dependencies required.

---

#### 3. APH4CJ203 / PHY4CJ203 (April 2026, `D143638`) – Q.3
*(State and explain Stokes' theorem. Give its geometrical interpretation.)*

* **Section 1.3.5 – The Fundamental Theorem for Curls (`Book 1 pp. 33–35`; `Syllabus Unit 3`)**: States Stokes' theorem $\int_{\mathcal{S}} (\nabla \times \mathbf{v}) \cdot d\mathbf{a} = \oint_{\mathcal{P}} \mathbf{v} \cdot d\mathbf{l}$, interpreting the surface integral of local "swirl" as the net circulation around the boundary loop $\mathcal{P}$ (oriented by the right-hand rule), independent of the choice of spanning surface $\mathcal{S}$.
* *(Self-contained in Electrodynamics I – Module 1)* No external module dependencies required.

---

#### 4. APH4CJ203 / PHY4CJ203 (April 2026, `D143638`) – Q.11
*(Find the position of the top of the hill $h(x,y) = 10(2xy - 3x^2 - 4y^2 - 18x - 28y + 12)$ and its height using differential calculus.)*

* **Section 1.2.2 – Gradient (`Book 1 pp. 13–15`, `Problem 1.12`; `Syllabus Unit 2`)**: Applies $\nabla h = \frac{\partial h}{\partial x}\hat{x} + \frac{\partial h}{\partial y}\hat{y} = \mathbf{0}$ (setting $2y - 6x - 18 = 0$ and $2x - 8y - 28 = 0$) to locate the summit at $(x, y) = (-\frac{50}{11}, -\frac{51}{11}) \approx (-4.55, -4.64)$ with height $h = \frac{12960}{11} \approx 1178.2\text{ ft}$ *(note: `Griffiths Problem 1.12` prints $+28y$, giving $(-2, 3)$ and $h = 720\text{ ft}$, whereas the QP prints $-28y$)*.
* *(Self-contained in Electrodynamics I – Module 1)* No external module dependencies required.

---

#### 5. PHY3B03 / APH3B03 (November 2025, `D 131488`) – Q.1
*(What is BAC-CAB rule?)*

* **Section 1.1.3 – Triple Products (`Book 1 pp. 7–8`; `Syllabus Unit 1`)**: States the vector triple product identity $\mathbf{A} \times (\mathbf{B} \times \mathbf{C}) = \mathbf{B}(\mathbf{A} \cdot \mathbf{C}) - \mathbf{C}(\mathbf{A} \cdot \mathbf{B})$, explaining its role in simplifying nested cross products and second-derivative vector identities (`§1.2.7`).
* *(Connected Unexamined Module 1 Topic — Separation Vector, `Book 1 §1.1.4 pp. 8–9`)*: Unexamined Unit 1 topic defining $\boldsymbol{\mathscr{r}} = \mathbf{r} - \mathbf{r}'$, its magnitude $\mathscr{r}$, and unit vector $\hat{\boldsymbol{\mathscr{r}}} = \boldsymbol{\mathscr{r}}/\mathscr{r}$.
* *(Self-contained in Electrodynamics I – Module 1)* No external module dependencies required.

---

#### 6. PHY3B03 / APH3B03 (November 2025, `D 131488`) – Q.4
*(What do you mean by curl-less field?)*

* **Section 1.2.5 – The Curl & Section 1.3.5 – The Fundamental Theorem for Curls (`Book 1 pp. 18–20, 33–35`; `Syllabus Units 2–3`)**: Defines a curl-less (irrotational / conservative) vector field as one satisfying $\nabla \times \mathbf{v} = \mathbf{0}$ everywhere, which by Stokes' theorem implies zero closed-loop circulation $\oint \mathbf{v} \cdot d\mathbf{l} = 0$, path-independent line integrals, and expressibility as a gradient $\mathbf{v} = -\nabla V$ (`§1.3.3`).
* *(Self-contained in Electrodynamics I – Module 1)* No external module dependencies required.

---

#### 7. PHY3B03 / APH3B03 (November 2025, `D 131488`) – Q.8
*(Write the unit vectors in spherical coordinate system in terms of Cartesian system.)*

* **Section 1.4.1 – Spherical Coordinates (`Book 1 pp. 37–41`; `Syllabus Unit 4`)**: Expresses $(\hat{r}, \hat{\theta}, \hat{\phi})$ in terms of $(\hat{x}, \hat{y}, \hat{z})$:
  $$\hat{r} = \sin\theta\cos\phi\,\hat{x} + \sin\theta\sin\phi\,\hat{y} + \cos\theta\,\hat{z}, \quad \hat{\theta} = \cos\theta\cos\phi\,\hat{x} + \cos\theta\sin\phi\,\hat{y} - \sin\theta\,\hat{z}, \quad \hat{\phi} = -\sin\phi\,\hat{x} + \cos\phi\,\hat{y}.$$
* *(Connected Unexamined Module 1 Topic — Cylindrical Coordinates, `Book 1 §1.4.2 pp. 42–43`)*: Unexamined Unit 4 sibling system $(s, \phi, z)$ with $\hat{s} = \cos\phi\,\hat{x} + \sin\phi\,\hat{y}$, $\hat{\phi} = -\sin\phi\,\hat{x} + \cos\phi\,\hat{y}$, $\hat{z} = \hat{z}$, infinitesimal displacement $d\mathbf{l} = ds\,\hat{s} + s\,d\phi\,\hat{\phi} + dz\,\hat{z}$, and volume element $d\tau = s\,ds\,d\phi\,dz$.
* *(Self-contained in Electrodynamics I – Module 1)* No external module dependencies required.

---

#### 8. PHY3B03 / APH3B03 (November 2025, `D 131488`) – Q.12
*(Discuss the fundamental theorem for gradients.)*

* **Section 1.3.3 – The Fundamental Theorem for Gradients (`Book 1 pp. 29–31`; `Syllabus Unit 3`)**: States $\int_{\mathbf{a}}^{\mathbf{b}} (\nabla T) \cdot d\mathbf{l} = T(\mathbf{b}) - T(\mathbf{a})$ and its two corollaries: (1) line integrals of gradients are path-independent, and (2) $\oint (\nabla T) \cdot d\mathbf{l} = 0$ around any closed loop.
* *(Connected Unexamined Module 1 Topic — Line, Surface & Volume Integrals & Integration by Parts, `Book 1 §§1.3.1, 1.3.6 pp. 24–28, 35–37`)*: Defines $d\mathbf{l}$, $d\mathbf{a}$, $d\tau$ and shows how product rules + fundamental theorems yield 3D integration by parts.
* *(Self-contained in Electrodynamics I – Module 1)* No external module dependencies required.

---

#### 9. PHY3B03 / APH3B03 (November 2025, `D 131488`) – Q.13
*(Find the gradient of $r = \sqrt{x^2 + y^2 + z^2}$.)*

* **Section 1.2.2 – Gradient (`Book 1 pp. 13–15`, `Example 1.3`; `Syllabus Unit 2`)**: Computes $\frac{\partial r}{\partial x} = \frac{x}{\sqrt{x^2+y^2+z^2}} = \frac{x}{r}$ (and similarly for $y, z$) to obtain $\nabla r = \frac{x\hat{x} + y\hat{y} + z\hat{z}}{r} = \frac{\mathbf{r}}{r} = \hat{r}$.
* *(Self-contained in Electrodynamics I – Module 1)* No external module dependencies required.

---

#### 10. PHY3B03 / APH3B03 (November 2025, `D 131488`) – Q.14
*(Discuss the fundamental theorem for gradient, divergence and curl.)*

* **Sections 1.3.3–1.3.5 – Fundamental Theorems for Gradients, Divergences, and Curls (`Book 1 pp. 29–35`; `Syllabus Unit 3`)**: Presents all three generalizations of the 1D Fundamental Theorem of Calculus (`§1.3.2`): $\int_{\mathbf{a}}^{\mathbf{b}} (\nabla T)\cdot d\mathbf{l} = T(\mathbf{b}) - T(\mathbf{a})$, $\int_{\mathcal{V}} (\nabla \cdot \mathbf{v})\,d\tau = \oint_{\mathcal{S}} \mathbf{v}\cdot d\mathbf{a}$, and $\int_{\mathcal{S}} (\nabla \times \mathbf{v})\cdot d\mathbf{a} = \oint_{\mathcal{P}} \mathbf{v}\cdot d\mathbf{l}$.
* *(Self-contained in Electrodynamics I – Module 1)* No external module dependencies required.

---

#### 11. PHY3B03 / APH3B03 (November 2022, `D 31828`) – Q.1
*(What do you mean by the Laplacian of a scalar? Is it a scalar or a vector?)*

* **Section 1.2.7 – Second Derivatives (`Book 1 pp. 22–24`; `Syllabus Unit 2`)**: Defines the Laplacian of a scalar $T$ as the divergence of its gradient, $\nabla^2 T \equiv \nabla \cdot (\nabla T) = \frac{\partial^2 T}{\partial x^2} + \frac{\partial^2 T}{\partial y^2} + \frac{\partial^2 T}{\partial z^2}$, which is a **scalar** quantity.
* *(Self-contained in Electrodynamics I – Module 1)* No external module dependencies required.

---

#### 12. PHY3B03 / APH3B03 (November 2022, `D 31828`) – Q.13
*(Prove that the curl of the gradient of a function is zero.)*

* **Section 1.2.7 – Second Derivatives (`Book 1 pp. 22–24`; `Syllabus Unit 2`)**: Evaluates $\nabla \times (\nabla T)$ in Cartesian components using Clairaut's theorem (equality of mixed partial derivatives $\frac{\partial^2 T}{\partial y \partial z} = \frac{\partial^2 T}{\partial z \partial y}$, etc.) to prove $\nabla \times (\nabla T) = \mathbf{0}$ identically.
* *(Self-contained in Electrodynamics I – Module 1)* No external module dependencies required.

---

#### 13. PHY3B03 / APH3B03 (November 2022, `D 31828`) – Q.20
*(What do you mean by the curl of a vector function? Explain its geometrical interpretation. Explain Stokes' theorem and give its geometrical interpretation.)*

* **Section 1.2.5 – The Curl & Section 1.3.5 – The Fundamental Theorem for Curls (`Book 1 pp. 18–20, 33–35`; `Syllabus Units 2–3`)**: Explains $\nabla \times \mathbf{v}$ as a measure of local rotation/swirl per unit area and derives/interprets Stokes' theorem $\int_{\mathcal{S}} (\nabla \times \mathbf{v}) \cdot d\mathbf{a} = \oint_{\mathcal{P}} \mathbf{v} \cdot d\mathbf{l}$.
* *(Self-contained in Electrodynamics I – Module 1)* No external module dependencies required.

---

#### 14. PHY3B03 / APH3B03 (November 2021, `D 12039`) – Q.13
*(Prove that the divergence of the curl of a vector is always zero.)*

* **Section 1.2.7 – Second Derivatives (`Book 1 pp. 22–24`; `Syllabus Unit 2`)**: Expands $\nabla \cdot (\nabla \times \mathbf{v}) = \frac{\partial}{\partial x}(\frac{\partial v_z}{\partial y} - \frac{\partial v_y}{\partial z}) + \frac{\partial}{\partial y}(\frac{\partial v_x}{\partial z} - \frac{\partial v_z}{\partial x}) + \frac{\partial}{\partial z}(\frac{\partial v_y}{\partial x} - \frac{\partial v_x}{\partial y}) = 0$ by symmetry of mixed second partial derivatives.
* *(Self-contained in Electrodynamics I – Module 1)* No external module dependencies required.

---

#### 15. PHY3B03 / APH3B03 (November 2021, `D 12039`) – Q.20
*(Discuss the divergence of a vector function and give its geometrical interpretation. Explain Green's theorem and illustrate it geometrically.)*

* **Section 1.2.4 – The Divergence & Section 1.3.4 – The Fundamental Theorem for Divergences (`Book 1 pp. 17–18, 31–32`; `Syllabus Units 2–3`)**: Explains $\nabla \cdot \mathbf{v}$ as outward flux per unit volume (measure of how much a vector field spreads out/diverges from a point) and connects Green's theorem in the plane ($\oint_{\mathcal{P}} (P\,dx + Q\,dy) = \iint_{\mathcal{S}} (\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y})\,dx\,dy$) as the 2D specialization of Stokes' / Gauss's theorem (`§§1.3.4–1.3.5`).
* *(Self-contained in Electrodynamics I – Module 1)* No external module dependencies required.
