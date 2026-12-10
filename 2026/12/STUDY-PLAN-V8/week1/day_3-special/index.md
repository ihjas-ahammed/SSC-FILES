# Week 1 · Day 3 special: Rietveld and Williamson–Hall analysis

CU-FYUGP Semester VI B.Sc. Physics (Honours) · Nanoscience and Technology · XRD analysis

**2 readings, 4 model questions, 16 practice questions.** The user asked for a special Day 3 textbook with two topics only: Rietveld refinement and Williamson–Hall analysis for XRD. It sits beside the regular [Day 3](../day3/index.md) and does not change the Day 3 or Day 4 plan. [Editable notes](readings.md) · [Single-column PDF](day_3-special_textbook.pdf) · [Two-column PDF](day_3-special_textbook_adapt.pdf) · [Sources and build](task.md)

## How this day differs from a regular day

- **No previous-year questions.** I searched all PYQ HTML papers under `pyq/phy/` and the Module 1 maps for "Rietveld" and "Williamson". There were no matches. So each reading opens with two original **model questions** (one essay, one problem) in place of PYQs. They are labelled as model questions in both PDFs.
- **Practice count.** The day follows the Nanoscience rule of 4 practice items per question: 2 model questions × 4 = 8 practice items per reading, 16 in total.
- **Syllabus position.** Neither topic is named in the syllabus. The nearest units are Module IV units 20–21 ("XRD and diffraction from different types of samples", "Diffraction from nanoparticles"), which use Kulkarni §§7.5.1–7.5.6. These sections give Bragg's law, the structure factor and the Scherrer equation. The two readings build on them. Ask the teacher how much is examinable.
- **Sources.** The local textbooks (Kulkarni; Chattopadhyay and Banerjee) do not cover Rietveld refinement or the Williamson–Hall method. The readings are written from the standard method papers and texts listed in [task.md](task.md), and from the Kulkarni sections for the background.

## Readings and questions

| Reading | Model questions | What the reading teaches |
| --- | --- | --- |
| Rietveld refinement | R1 essay; R2 problem | What a powder pattern holds; why whole-pattern fitting; the calculated intensity $y_{ci}$ term by term (scale, LP, multiplicity, $|F|^2$, thermal factor, profile, preferred orientation, absorption, background); Gaussian, Lorentzian, pseudo-Voigt, FWHM, Caglioti; least squares with $w_i=1/y_i$ and the normal equations; parameters and refinement order; $R_p$, $R_{wp}$, $R_{\rm exp}$, $\chi^2$; quantitative phase analysis |
| Williamson–Hall analysis | W1 essay; W2 problem | Crystallite; size broadening (Scherrer, derived); uniform and non-uniform strain; strain broadening $4\varepsilon\tan\theta$ (derived); instrumental correction; the W–H equation and plot; least-squares line fit (derived); reading the plot; common mistakes |

## Answer checks (not in the student PDFs)

All numbers were checked in Python (scratch scripts outside the repo).

### Model questions

- **R1 (essay).** Definition: whole-pattern least-squares fit of a calculated pattern to the measured pattern, changing structural and profile parameters (needs a starting model). Equation (1) of the reading with every term explained; parameter groups (global, lattice, profile, structural); $R_p$, $R_{wp}$, $R_{\rm exp}$, $\chi^2=(R_{wp}/R_{\rm exp})^2$ and the difference plot.
- **R2 (problem).** (a) $\sum w_iy_i^2=\sum y_i=2.0\times10^6$. $R_{wp}=\sqrt{7920/2.0\times10^6}=0.0629$ (6.29%); $R_{\rm exp}=\sqrt{3960/2.0\times10^6}=0.0445$ (4.45%); $\chi^2=7920/3960=2.00$. A fair fit: the misfit is about twice what counting statistics allow; check the difference plot. (b) $(ZMV)_A=43\,545$, $(ZMV)_R=9976$; $s(ZMV)$: anatase $5.225$, rutile $3.990$; $W_A=56.7\%$, $W_R=43.3\%$.
- **W1 (essay).** Size broadening $\beta_D=K\lambda/D\cos\theta$; strain broadening from differentiating Bragg's law, $\Delta\theta=-(\Delta d/d)\tan\theta$, spread $\pm\varepsilon$ gives $\beta_\varepsilon=4\varepsilon\tan\theta$; Lorentzian addition gives $\beta\cos\theta=K\lambda/D+4\varepsilon\sin\theta$; slope $\varepsilon$, intercept $K\lambda/D$. Assumptions: both profiles Lorentzian (widths add), isotropic size and strain, instrumental broadening removed, $K$ known.
- **W2 (problem).** $x=4\sin\theta$: 1.0948, 1.1835, 1.2444, 1.6123, 1.8964; $y=\beta\cos\theta$ ($10^{-3}$ rad): 5.943, 6.035, 6.121, 6.549, 6.900. Least-squares slope $\varepsilon=1.20\times10^{-3}$, intercept $c=4.628\times10^{-3}$ rad, $D=0.13865/0.004628=30.0$ nm. (b) Scherrer from (101): $\beta=6.440\times10^{-3}$ rad, $\cos18.125^\circ=0.9504$, $D=22.7$ nm, smaller because the strain part of the width is counted as size.

### Rietveld practice

1. $2\theta=30^\circ$: $H^2=0.008718$, $H=0.093^\circ$. $2\theta=90^\circ$: $H^2=0.014$, $H=0.118^\circ$.
2. $\sum c_i=800$; $\sum c_i^2/y_i=72.58+202.53+120.19=395.30$; $s=2.024$.
3. $R_{wp}=0.0612$ (6.12%); $R_{\rm exp}=0.0498$ (4.98%); $\chi^2=4500/2975=1.51$. Good fit.
4. At $x=H/2$ both are $1/2$. At $x=H$: Gaussian $e^{-4\ln2}=1/16=0.0625$; Lorentzian $1/5=0.20$. The Lorentzian has longer tails, 3.2 times larger.
5. $F=f[1+e^{i\pi(h+k+l)}]$: $2f$ if $h+k+l$ even, $0$ if odd. (100) 0; (110) $2f$; (111) 0; (200) $2f$; (211) $2f$. Seen: (110), (200), (211).
6. Corrected $2\theta=56.33^\circ$: $d=1.63195$ Å, $a=d\sqrt{11}=5.4126$ Å. Uncorrected: $d=1.63035$ Å, $a=5.4073$ Å.
7. $s(ZMV)$: anatase $6.532$, rutile $5.985$; $W_A=52.2\%$, $W_R=47.8\%$.
8. Global: scale factor, $B_1$, zero shift. Lattice: $a$. Profile: $U$, $\eta$. Structural: O $x$, Ti occupancy, Ti $B$. Order: scale → background → zero shift and $a$ → $U$ (with $V$, $W$) and $\eta$ → O $x$ → occupancy and $B$. Occupancy and $B$ last: small effect on intensities and strongly correlated with scale and background.

### Williamson–Hall practice

1. $2\theta=40^\circ$: $\beta_\varepsilon=2.184\times10^{-3}$ rad $=0.125^\circ$. $2\theta=80^\circ$: $5.035\times10^{-3}$ rad $=0.288^\circ$.
2. $\beta=5.236\times10^{-3}$ rad, $\cos18.1^\circ=0.9505$, $D=27.9$ nm.
3. Lorentzian $0.24^\circ$ → $D=34.4$ nm; Gaussian $0.310^\circ$ → $D=26.7$ nm. The correction rule changes the size by about 30%, so state the rule used.
4. Table: $x$ = 1.3062, 1.5075, 2.1324, 2.5010; $y$ ($10^{-3}$) = 6.846, 7.049, 7.679, 8.050. Slope $\varepsilon=1.01\times10^{-3}$, intercept $5.53\times10^{-3}$ rad, $D=25.1$ nm.
5. $D=0.13865/0.0040=34.7$ nm; $\varepsilon=2.5\times10^{-3}$. At $2\theta=60^\circ$: $\beta\cos30^\circ=0.0040+2.5\times10^{-3}\times2=0.0090$, $\beta=0.01039$ rad $=0.595^\circ$.
6. $\sin\theta=K\lambda/4\varepsilon D=0.8666$, $\theta=60.06^\circ$, $2\theta=120.1^\circ$. At $2\theta=40^\circ$: $\beta_D=7.38\times10^{-3}$ rad ($0.423^\circ$), $\beta_\varepsilon=2.91\times10^{-3}$ rad ($0.167^\circ$); size is larger.
7. $\beta\cos\theta$ ($10^{-3}$ rad): 2.310, 2.306, 2.313 at $x=$ 1.035, 1.531, 2.000. Horizontal line: no measurable strain. $D=0.13865/0.002309=60.0$ nm.
8. $\beta_D=4.232\times10^{-3}$ rad, $\beta_\varepsilon=4.201\times10^{-3}$ rad, total $8.433\times10^{-3}$ rad $=0.483^\circ$. Scherrer gives $D=20.1$ nm, half the true 40 nm, because the strain width is treated as size.

### Worked examples in the readings (checked)

fcc structure factor; LP ratio 4.68 ($27.05/5.774$); Caglioti $H=0.084^\circ$ and $0.156^\circ$; scale factor $s=2.007$; Si $(220)$ zero shift ($a=5.431$ Å corrected, $5.426$ Å uncorrected); indices $R_{wp}=5.45\%$, $R_{\rm exp}=3.52\%$, $\chi^2=2.40$; phase fractions 74.4% and 25.6%; Scherrer $D=21.0$ nm; strain $\beta_\varepsilon=0.265^\circ$; instrumental $0.439^\circ$ and $0.35^\circ$; crossing angle $2\theta=55.1^\circ$; CeO$_2$ W–H $D=12.0$ nm, $\varepsilon=2.50\times10^{-3}$. The CeO$_2$, ZnO and Ag width data are constructed from chosen $D$ and $\varepsilon$ (12 nm and $2.5\times10^{-3}$; 30 nm and $1.2\times10^{-3}$; 25 nm and $1.0\times10^{-3}$) with real peak positions, then rounded to three decimals; the fits recover the chosen values. The Rietveld plot uses a synthetic fcc pattern with Poisson noise.
