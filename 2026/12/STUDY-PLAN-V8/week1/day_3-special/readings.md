# Week 1 · Day 3 special: XRD analysis

## Rietveld refinement

@ Nanoscience and Technology: R1, R2

### Model questions

@ question R1 essay | What is Rietveld refinement? Write the expression for the calculated intensity at one step of a powder diffraction pattern and explain each term in it. Name the parameters that are refined, and the indices used to judge the quality of the fit.

@ question R2 problem | A Rietveld refinement of an X-ray powder pattern of a mixture of anatase and rutile (both TiO$_2$) uses $N=4000$ data points and $P=40$ refined parameters. The weights are $w_i=1/y_i$, and the total of the observed counts is $\sum_i y_i=2.0\times10^{6}$. At the end of the refinement the weighted residual is $S_y=7920$.

(a) Find $R_{wp}$, $R_{\rm exp}$ and $\chi^2$, and comment on the fit.

(b) The refined scale factors are $s_A=1.2\times10^{-4}$ for anatase and $s_R=4.0\times10^{-4}$ for rutile. For anatase $Z=4$ and $V=136.3\,\text{Å}^3$; for rutile $Z=2$ and $V=62.45\,\text{Å}^3$. Both have $M=79.87\,\mathrm{g\,mol^{-1}}$. Find the weight percentage of each phase.

### Reading

@ point prerequisite | From the XRD section of the course. **(1)** Bragg's law: X-rays of wavelength $\lambda$ reflected from planes of spacing $d$ interfere constructively when $n\lambda=2d\sin\theta$, where $\theta$ is the glancing angle; usually $n=1$. **(2)** For a cubic crystal of lattice parameter $a$, the planes $(hkl)$ have $d_{hkl}=a/\sqrt{h^2+k^2+l^2}$. **(3)** The *structure factor* of the reflection $(hkl)$ is $F_{hkl}=\sum_j f_j\,e^{2\pi i(hx_j+ky_j+lz_j)}$, where the sum is over the atoms of one unit cell, $(x_j,y_j,z_j)$ are their fractional coordinates and $f_j$ is the atomic scattering factor. The intensity of the reflection is proportional to $|F_{hkl}|^2$. **(4)** The diffracted beam makes the angle $2\theta$ with the incident beam.

@ wide wbragg | Bragg reflection. The ray reflected from the lower plane travels the extra path $MP+PN=2d\sin\theta$. When this extra path is a whole number of wavelengths, the two reflected rays are in phase.

#### What a powder pattern holds

A powder sample is a large number of very small crystals (*crystallites*) that point in all directions. For each set of planes $(hkl)$, some crystallites happen to lie at the Bragg angle. Each of them sends a reflected ray at $2\theta$ from the incident beam. Together these rays make a cone around the incident beam, one cone for each set of planes.

@ wide wpowder | A beam strikes a powder. Every set of planes reflects into its own cone, with a half-angle of $2\theta$ about the beam. A detector that moves around the sample crosses the cones one after another.

The powder diffractometer turns the sample through $\theta$ and the detector through $2\theta$ at the same time. At each small step of angle (often $0.01^\circ$ to $0.02^\circ$ in $2\theta$) the detector counts the X-ray photons for a fixed time.

@ wide wdiffractometer | A powder diffractometer. X-rays from the tube strike the flat sample. The sample turns through $\theta$; the detector moves on a circle round the sample and turns through $2\theta$.

@ cue c-pattern | A **powder diffraction pattern** is the list of counts $y_i$ recorded at the steps $2\theta_i$, $i=1,2,\ldots,N$. Plotted as $y_i$ against $2\theta_i$, it is a set of peaks standing on a slowly varying background.

A pattern holds four kinds of information:

1. **Peak positions** come from Bragg's law. They give the shape and size of the unit cell (the lattice parameters).
2. **Peak intensities** come from $|F_{hkl}|^2$. They give the kinds of atoms and their positions in the unit cell.
3. **Peak shapes and widths** come from the instrument and from the sample: small crystallites and strain make peaks wider (see the next reading).
4. **The background** comes from the sample holder, the air, fluorescence and any amorphous (non-crystalline) part of the sample.

@ example x-fcc | **Atom positions control the intensities.** An fcc cell has identical atoms at (filled circles) $(0,0,0)$, $(\tfrac12,\tfrac12,0)$, $(\tfrac12,0,\tfrac12)$ and $(0,\tfrac12,\tfrac12)$. Then $F=f\left[1+e^{i\pi(h+k)}+e^{i\pi(h+l)}+e^{i\pi(k+l)}\right]$. Each exponential is $+1$ when its sum is even and $-1$ when it is odd. If $h,k,l$ are all even or all odd, every sum is even and $F=4f$. If they are mixed, for example $(100)$, two terms are $-1$ and $F=f(1+1-1-1)=0$. So an fcc powder shows $(111)$ and $(200)$ but no $(100)$ or $(110)$ peak. Move an atom, and the intensities change.

#### Why fit the whole pattern

The older method measures the area of each peak, one peak at a time, and compares it with $|F_{hkl}|^2$. This fails when peaks overlap. Overlap is common: in crystals of low symmetry many reflections fall at nearly the same angle, a mixture of phases gives peaks from each phase, and in nanocrystals every peak is broad.

@ wide woverlap | Two peaks closer than their width. The measured pattern (dark curve) is their sum, one hump with a shoulder. The area of each peak cannot be measured on its own.

@ cue c-rietveld | **Rietveld refinement** is a method that fits a calculated pattern to the whole measured pattern, step by step, by least squares. It changes the parameters of a model of the crystal and of the peak shapes until the calculated counts match the measured counts at every step. H. M. Rietveld introduced it in 1967–69.

The method refines a model; it does not find an unknown structure from nothing. It needs a starting model: the space group, approximate lattice parameters and approximate atom positions. Because every step is used, overlapping peaks are no problem. The calculated pattern splits the overlap in the right ratio.

#### The calculated intensity

The count calculated at step $i$ is

$$y_{ci}=s\sum_K L_K\,|F_K|^2\,\phi(2\theta_i-2\theta_K)\,P_K\,A+y_{bi}.\tag{1}$$

The sum is over the reflections $K=(hkl)$ whose peaks reach step $i$, and $2\theta_K$ is the Bragg angle of reflection $K$. The terms are as follows.

@ cue c-scale | The **scale factor** $s$ multiplies the whole calculated pattern of one phase. It puts the calculated counts on the scale of the measured counts, which depend on the beam intensity, the counting time and the amount of sample. In a mixture each phase has its own scale factor.

$L_K$ contains three factors: the Lorentz factor, the polarization factor and the multiplicity.

@ cue c-lp | The **Lorentz–polarization factor** for a powder diffractometer without a monochromator is $\mathrm{LP}=\dfrac{1+\cos^2 2\theta}{\sin^2\theta\,\cos\theta}$. It makes low-angle peaks stronger than high-angle peaks.

The polarization part, $1+\cos^2 2\theta$, comes from Thomson's formula for scattering by an electron, $I_e\propto1+\cos^2\varphi$, with the scattering angle $\varphi=2\theta$. The Lorentz part, $1/(\sin^2\theta\cos\theta)$, comes from the geometry: how many crystallites are near the reflecting position, and how long each stays there as the angle changes. Its derivation is long; ask the teacher whether it is needed.

@ example x-lp | Compare $2\theta=30^\circ$ ($\theta=15^\circ$) with $2\theta=60^\circ$ ($\theta=30^\circ$). At $30^\circ$: $\mathrm{LP}=(1+\cos^2 30^\circ)/(\sin^2 15^\circ\cos 15^\circ)=1.750/(0.06699\times0.9659)=27.05$. At $60^\circ$: $\mathrm{LP}=(1+0.25)/(0.25\times0.8660)=5.774$. The ratio is $4.68$: with equal $|F|^2$, the low-angle peak is almost five times stronger.

@ cue c-multiplicity | The **multiplicity** $m_K$ is the number of different sets of planes that have the same spacing $d$ and so reflect into the same peak. In a cubic crystal the planes $\{100\}$, that is $(100),(010),(001),(\bar100),(0\bar10),(00\bar1)$, all have $d=a$, so $m=6$. For $\{110\}$, $m=12$; for $\{111\}$, $m=8$.

$|F_K|^2$ is the square of the structure factor. Through it the atom positions $(x_j,y_j,z_j)$, the atom types and the site occupancies enter the calculation.

@ cue c-thermal | The **thermal (Debye–Waller) factor** allows for the vibration of the atoms about their sites. Vibration blurs the atoms, so the scattering factor of atom $j$ is reduced: $f_j\rightarrow f_j\exp(-B_j\sin^2\theta/\lambda^2)$. $B_j$ is the *isotropic displacement parameter* (in $\text{Å}^2$). The reduction is largest at high angles.

$\phi(2\theta_i-2\theta_K)$ is the profile function, the shape of one peak (next section).

@ cue c-preferred | **Preferred orientation** occurs when the crystallites do not point in random directions. Plate-shaped or needle-shaped crystals tend to lie flat in the holder, so some planes reflect more often than in a random powder. The factor $P_K$ corrects the intensity. One common form is $P_K=\left(r^2\cos^2\alpha_K+\sin^2\alpha_K/r\right)^{-3/2}$, where $\alpha_K$ is the angle between the planes $K$ and the direction of preference, and $r$ is refined; $r=1$ means no preferred orientation.

$A$ is the absorption correction. For a thick flat sample in a $\theta$–$2\theta$ diffractometer it is the same at every angle, so it becomes part of $s$.

@ cue c-background | The **background** $y_{bi}$ is the slowly varying count under the peaks. It is fitted with a smooth function of angle, often a polynomial $y_{bi}=\sum_{m=0}^{5}B_m\,(2\theta_i/2\theta_0-1)^m$, whose coefficients $B_m$ are refined; $2\theta_0$ is a fixed reference angle.

#### Peak shape and width

@ cue c-profile | A **profile function** $\phi(x)$, with $x=2\theta_i-2\theta_K$, describes the shape of one peak. It has its maximum at $x=0$ and its area is $1$, so the area of a peak is set by the other factors of (1).

@ cue c-fwhm | The **full width at half maximum (FWHM)** $H$ of a peak is its width, in degrees of $2\theta$, measured at half of its maximum height.

Two shapes are basic. The *Gaussian* and the *Lorentzian*, each of FWHM $H$, are

$$\begin{gathered}G(x)=\frac{\sqrt{C_0}}{H\sqrt\pi}\exp\!\left(-\frac{C_0x^2}{H^2}\right),\\[2pt]L(x)=\frac{2}{\pi H}\,\frac{1}{1+4x^2/H^2}.\end{gathered}\tag{2}$$

**Find $C_0$, derived.** The Gaussian falls to half its peak value at $x=H/2$:

$$\begin{gathered}\frac{G(H/2)}{G(0)}=\exp\!\left(-\frac{C_0(H/2)^2}{H^2}\right)=e^{-C_0/4}=\frac12,\\[2pt]\frac{C_0}{4}=\ln2,\qquad C_0=4\ln2.\end{gathered}$$

**Check the Lorentzian.** At $x=H/2$: $1+4(H/2)^2/H^2=1+1=2$, so $L(H/2)=L(0)/2$. Its FWHM is also $H$.

@ wide wprofiles | A Gaussian (teal), a Lorentzian (burgundy) and a pseudo-Voigt with $\eta=0.5$ (dashed), drawn with the same height and the same FWHM $H$. The Lorentzian has long tails: at $x=H$ it is still $1/5$ of its height, while the Gaussian has fallen to $1/16$.

Measured peaks lie between the two shapes. The *pseudo-Voigt* function mixes them:

$$\mathrm{pV}(x)=\eta\,L(x)+(1-\eta)\,G(x),\qquad 0\le\eta\le1.\tag{3}$$

The mixing parameter $\eta$ is refined: $\eta=0$ is a pure Gaussian and $\eta=1$ is a pure Lorentzian.

The width $H$ changes with angle. For the instrument the change is described by the *Caglioti formula*

$$H^2=U\tan^2\theta+V\tan\theta+W,\tag{4}$$

where $U$, $V$ and $W$ are refined. So three numbers give the width of every peak in the pattern.

@ example x-caglioti | Take $U=0.020$, $V=-0.010$, $W=0.008$ (in deg$^2$). At $2\theta=40^\circ$, $\tan20^\circ=0.3640$: $H^2=0.020(0.1325)-0.010(0.3640)+0.008=0.00701$, so $H=0.084^\circ$. At $2\theta=100^\circ$, $\tan50^\circ=1.1918$: $H^2=0.020(1.4203)-0.011918+0.008=0.02449$, so $H=0.156^\circ$. The peaks get wider at high angle.

For nanocrystals the sample makes the peaks much wider than the instrument does. Many Rietveld programs add a size term $Y/\cos\theta$ and a strain term $X\tan\theta$ to the Lorentzian width. These are the same angle dependences that the Williamson–Hall method uses in the next reading.

#### Least squares: how the fit is made

@ cue c-lsq | The **least-squares** method chooses the parameters that make the weighted sum of squared differences $S_y=\sum_i w_i\,(y_i-y_{ci})^2$ as small as possible. Here $y_i$ is the observed count, $y_{ci}$ the calculated count, and $w_i$ the weight of step $i$.

**Why $w_i=1/y_i$.** Photon counts obey counting (Poisson) statistics: a count $y_i$ has variance $\sigma_i^2=y_i$. A step with a large uncertainty should count less in the fit, so each squared difference is divided by its variance: $w_i=1/\sigma_i^2=1/y_i$.

**One parameter, derived.** Suppose only the scale factor is unknown. Write $y_{ci}=s\,c_i$, where $c_i$ is the pattern calculated with $s=1$ (background already subtracted). Then $S_y=\sum_i w_i(y_i-s\,c_i)^2$. At the minimum, $dS_y/ds=0$:

$$\begin{gathered}\frac{dS_y}{ds}=-2\sum_i w_i\,c_i\,(y_i-s\,c_i)=0,\\[2pt]s\sum_i w_ic_i^2=\sum_i w_i\,y_i\,c_i,\qquad s=\frac{\sum_i w_iy_ic_i}{\sum_i w_ic_i^2}.\end{gathered}\tag{5}$$

With $w_i=1/y_i$ the numerator is $\sum_i c_i$ and the denominator is $\sum_i c_i^2/y_i$.

@ example x-scale | Three steps have calculated counts (for $s=1$) $c_i=100,\,300,\,200$ and observed counts $y_i=205,\,590,\,410$. Numerator: $\sum c_i=600$. Denominator: $100^2/205+300^2/590+200^2/410=48.78+152.54+97.56=298.88$. So $s=600/298.88=2.007$.

**Many parameters, derived.** In general $y_{ci}$ depends on $P$ parameters $p_1,\ldots,p_P$, and not linearly (positions enter through $\sin\theta$, widths through exponentials). Start from approximate values and look for small corrections $\Delta p_j$. Expand to first order (Taylor):

$$y_{ci}(p+\Delta p)\approx y_{ci}(p)+\sum_{j=1}^{P}D_{ij}\,\Delta p_j,\qquad D_{ij}=\frac{\partial y_{ci}}{\partial p_j}.$$

Put this into $S_y$ and set $\partial S_y/\partial\Delta p_k=0$ for each $k$:

$$\begin{gathered}-2\sum_i w_i\Big[y_i-y_{ci}-\sum_j D_{ij}\Delta p_j\Big]D_{ik}=0,\\[2pt]\sum_{j=1}^{P}\Big(\sum_i w_iD_{ik}D_{ij}\Big)\Delta p_j=\sum_i w_iD_{ik}\,(y_i-y_{ci}),\\[2pt]k=1,\ldots,P.\end{gathered}\tag{6}$$

These are the *normal equations*: $P$ linear equations for the $P$ corrections. Solve them, add $\Delta p_j$ to each parameter, and repeat. Stop when the corrections are much smaller than the uncertainties of the parameters; the refinement has then *converged*.

**Check with one parameter.** For $s$ alone, $D_{i1}=c_i$, and (6) reads $\Delta s\sum w_ic_i^2=\sum w_ic_i(y_i-s\,c_i)$. So $s+\Delta s=\sum w_iy_ic_i/\sum w_ic_i^2$, which is (5). For a linear parameter one step is enough.

@ wide witerate | Refinement in cycles. The calculated curve (ribbon) starts off shifted and too low. Each cycle of (6) moves it closer, until it passes through the measured points (beads).

Because (6) uses a straight-line approximation, the starting values must be close. A poor start can stop the fit in a false minimum, or make it diverge.

#### What is refined, and in what order

| Group | Parameters | What they change |
| --- | --- | --- |
| Global | scale factor $s$, background $B_m$, zero shift $Z$ | height of the pattern, the base line, all positions |
| Lattice | $a,b,c,\alpha,\beta,\gamma$ | peak positions |
| Profile | $U,V,W$, $\eta$ | peak widths and shapes |
| Structural | atom positions $x,y,z$, occupancy, $B_j$ | peak intensities |

The *zero shift* $Z$ is an offset of the $2\theta$ scale of the instrument: every peak is recorded at $2\theta_{\rm obs}=2\theta_{\rm true}+Z$. The $(hkl)$ positions then give wrong spacings unless $Z$ is refined.

@ example x-zero | A silicon peak $(220)$ is recorded at $2\theta=47.35^\circ$ with CuK$\alpha$ ($\lambda=1.5406\,\text{Å}$). The refined zero shift is $Z=+0.05^\circ$, so the true angle is $47.30^\circ$. Then $d=\lambda/2\sin23.65^\circ=1.5406/(2\times0.40117)=1.9202\,\text{Å}$ and $a=d\sqrt8=5.431\,\text{Å}$. Without the correction, $a=5.426\,\text{Å}$.

@ point method | Refine the robust parameters first and the delicate ones last: (1) scale factor; (2) background; (3) zero shift and lattice parameters; (4) peak width $W$, then $U$, $V$ and $\eta$; (5) atom positions; (6) occupancies and thermal parameters $B_j$, and preferred orientation if needed. Occupancy and $B_j$ change the intensities only a little and are strongly linked to the scale factor and background, so refining them early makes the fit unstable.

#### Judging the fit

@ cue c-rfactor | **Agreement indices** (R-factors) are numbers that measure how well the calculated pattern fits the measured one. A smaller value means a better fit.

$$\begin{gathered}R_p=\frac{\sum_i|y_i-y_{ci}|}{\sum_i y_i},\qquad R_{wp}=\left[\frac{\sum_i w_i(y_i-y_{ci})^2}{\sum_i w_iy_i^2}\right]^{1/2},\\[4pt]R_{\rm exp}=\left[\frac{N-P}{\sum_i w_iy_i^2}\right]^{1/2},\qquad \chi^2=\frac{S_y}{N-P}.\end{gathered}\tag{7}$$

$R_p$ is the profile R-factor and $R_{wp}$ the weighted-profile R-factor. $R_{\rm exp}$ is the *expected* R-factor: the best $R_{wp}$ that the counting statistics allow, with $N$ data points and $P$ refined parameters. $\chi^2$ is the *goodness of fit*. With $w_i=1/y_i$, the denominator $\sum w_iy_i^2$ is simply $\sum y_i$, the total number of counts.

**Link between them, derived.** The numerator of $R_{wp}^2$ is $S_y$. Divide:

$$\left(\frac{R_{wp}}{R_{\rm exp}}\right)^2=\frac{S_y/\sum w_iy_i^2}{(N-P)/\sum w_iy_i^2}=\frac{S_y}{N-P}=\chi^2.$$

**Reading the numbers.** $\chi^2$ close to $1$ means that the model fits as well as the counting statistics allow. A large $\chi^2$ means a misfit: a wrong model, wrong peak shape, or a missing phase. A $\chi^2$ well below $1$ usually means too few counts, so the data cannot test the model. R-factors alone can mislead; always look at the difference curve.

@ wide wrietveld | A Rietveld plot. Points: measured counts. Line: calculated pattern. Short bars: the positions $2\theta_K$ of the reflections. Lower curve: the difference $y_i-y_{ci}$, which is flat and small when the fit is good.

@ example x-indices | A pattern has $N=5000$ points, $P=50$ parameters, $\sum y_i=4.0\times10^6$ counts and the final $S_y=1.188\times10^4$. Then $R_{wp}=\sqrt{11880/4.0\times10^6}=0.0545$ ($5.45\%$), $R_{\rm exp}=\sqrt{4950/4.0\times10^6}=0.0352$ ($3.52\%$) and $\chi^2=11880/4950=2.40$. Check: $(0.0545/0.0352)^2=2.40$.

#### What Rietveld refinement gives for nanomaterials

- **Lattice parameters** from all peaks at once, more accurate than from one peak. Small changes of the cell in nanoparticles can be measured.
- **Atom positions, occupancies and thermal parameters**, from the intensities.
- **Crystallite size and microstrain**, from the refined widths.
- **Quantitative phase analysis**: the weight fraction of each phase in a mixture, from the scale factors.

**Weight fractions, derived.** The intensity that a phase $p$ gives is proportional to $v_p/V_p^2$, where $v_p$ is the volume fraction of the phase in the sample and $V_p$ is the volume of its unit cell. This is a result of diffraction theory; ask the teacher whether its derivation is needed. So the scale factor is $s_p=C\,v_p/V_p^2$, with $C$ the same for every phase. The density of the phase is $\rho_p=Z_pM_p/(N_AV_p)$, where $Z_p$ is the number of formula units in the cell, $M_p$ the molar mass of a formula unit and $N_A$ Avogadro's number. The mass of the phase per unit volume of sample is $v_p\rho_p$:

$$v_p\rho_p=\frac{s_pV_p^2}{C}\cdot\frac{Z_pM_p}{N_AV_p}=\frac{s_p\,Z_pM_pV_p}{C\,N_A}.$$

Divide by the total over all phases; $C$ and $N_A$ cancel:

$$W_p=\frac{s_p\,(ZMV)_p}{\sum_i s_i\,(ZMV)_i}.\tag{8}$$

@ example x-phase | Anatase ($Z=4$, $V=136.3\,\text{Å}^3$) and rutile ($Z=2$, $V=62.45\,\text{Å}^3$), both $M=79.87$. Then $(ZMV)_A=4\times79.87\times136.3=43\,545$ and $(ZMV)_R=2\times79.87\times62.45=9976$. With $s_A=2.0\times10^{-4}$ and $s_R=3.0\times10^{-4}$: $s_A(ZMV)_A=8.709$ and $s_R(ZMV)_R=2.993$. So $W_A=8.709/11.702=74.4\%$ and $W_R=25.6\%$.

@ point check | A low R-factor does not prove that the model is right. Check the difference curve and the physical sense of the result: bond lengths must be reasonable, $B_j$ must be positive and an occupancy cannot exceed $1$. Refinement needs good data: small steps and enough counts at every step.

### Practice

1. The width of the peaks of a diffractometer follows the Caglioti formula $H^2=U\tan^2\theta+V\tan\theta+W$ with $U=0.012$, $V=-0.008$ and $W=0.010$ (in deg$^2$). Find the FWHM $H$ at $2\theta=30^\circ$ and at $2\theta=90^\circ$.
2. Only the scale factor $s$ of a pattern is refined. At three steps the calculated counts for $s=1$ (background removed) are $c_i=150,\,400,\,250$ and the observed counts are $y_i=310,\,790,\,520$. The weights are $w_i=1/y_i$. Find the least-squares value of $s$.
3. A refinement uses $N=3000$ data points and $P=25$ parameters, with weights $w_i=1/y_i$. The observed counts total $\sum y_i=1.2\times10^6$ and the final weighted residual is $S_y=4500$. Find $R_{wp}$, $R_{\rm exp}$ and $\chi^2$, and say whether the fit is good.
4. A Gaussian and a Lorentzian peak have the same height and the same FWHM $H$, with the shapes of equation (2). For each, find the value as a fraction of the peak height at $x=H/2$ and at $x=H$. Which shape has the longer tails, and by what factor is it larger at $x=H$?
5. A body-centred cubic (bcc) cell has identical atoms at $(0,0,0)$ and $(\tfrac12,\tfrac12,\tfrac12)$. Show that $F=f\left[1+e^{i\pi(h+k+l)}\right]$. Find $F$ for the reflections $(100)$, $(110)$, $(111)$, $(200)$ and $(211)$, and say which of them appear in the powder pattern.
6. The $(311)$ peak of cubic CeO$_2$ is recorded at $2\theta=56.39^\circ$ with $\lambda=1.5406\,\text{Å}$. The refined zero shift is $Z=+0.06^\circ$, where $2\theta_{\rm obs}=2\theta_{\rm true}+Z$. Find the lattice parameter $a$ with and without the zero-shift correction.
7. A mixture of anatase ($Z=4$, $V=136.3\,\text{Å}^3$) and rutile ($Z=2$, $V=62.45\,\text{Å}^3$), both TiO$_2$ with $M=79.87\,\mathrm{g\,mol^{-1}}$, gives refined scale factors $s_A=1.5\times10^{-4}$ and $s_R=6.0\times10^{-4}$. Find the weight percentage of each phase.
8. Sort these refinement parameters into the groups global, lattice, profile and structural: scale factor; lattice parameter $a$; $U$; the $x$ coordinate of an oxygen atom; the occupancy of a Ti site; $\eta$; background coefficient $B_1$; zero shift $Z$; thermal parameter $B$ of Ti. Then give a sensible order in which to refine them, and give the reason for putting occupancy and $B$ last.

## Williamson–Hall analysis

@ Nanoscience and Technology: W1, W2

### Model questions

@ question W1 essay | What are size broadening and strain broadening of X-ray diffraction peaks? Derive the expression for strain broadening. Explain how a Williamson–Hall plot separates the crystallite size and the microstrain, and state the assumptions of the method.

@ question W2 problem | ZnO nanoparticles are studied with CuK$\alpha$ radiation ($\lambda=0.15406\,\mathrm{nm}$). The widths (FWHM) of five peaks, after removal of the instrumental broadening, are given below. Take $K=0.9$.

| Peak | $2\theta$ (deg) | $\beta$ (deg) |
| --- | --- | --- |
| (100) | 31.77 | 0.354 |
| (002) | 34.42 | 0.362 |
| (101) | 36.25 | 0.369 |
| (102) | 47.54 | 0.410 |
| (110) | 56.60 | 0.449 |

(a) Draw the Williamson–Hall plot and find the crystallite size and the microstrain.

(b) Find the Scherrer size from the (101) peak alone. Explain why it differs from the result of (a).

### Reading

@ point prerequisite | From the previous reading: the FWHM $H$ of a peak (here written $\beta$, as in most XRD texts), the Gaussian and Lorentzian shapes, and least squares. From Bragg's law: $\lambda=2d\sin\theta$, with $\theta$ half of the angle $2\theta$ at which the peak is recorded.

#### Why peaks become wide

A perfect, large crystal would give very sharp peaks. Measured peaks are wider for three reasons: the instrument, the small size of the crystallites, and strain in the lattice. Nanomaterials show the last two strongly.

@ cue c-crystallite | A **crystallite** is a region of a solid that is one perfect crystal, so that all of it diffracts X-rays in step (coherently). A particle can contain several crystallites with different orientations. The size found by XRD is the crystallite size; it can be smaller than the particle size seen in an electron microscope.

#### Size broadening, derived

Take a crystallite of thickness $T$ with $m+1$ planes $(hkl)$ of spacing $d$, numbered $0$ to $m$, so $T=md$. At the exact Bragg angle $\theta_B$ the rays from all planes are in phase. Now take a ray at a slightly larger angle $\theta_1$. Its path difference grows by a little at each plane; let it reach $(m+1)\lambda$ across the crystal. At a slightly smaller angle $\theta_2$, let it reach $(m-1)\lambda$. At these two angles the rays from the top half of the crystal cancel those from the bottom half, so the intensity falls to zero. These two angles mark the edges of the peak:

$$(m+1)\lambda=2T\sin\theta_1,\qquad (m-1)\lambda=2T\sin\theta_2.$$

Subtract the second from the first:

$$2\lambda=2T(\sin\theta_1-\sin\theta_2),\qquad \lambda=T(\sin\theta_1-\sin\theta_2).$$

Use $\sin A-\sin B=2\cos\frac{A+B}{2}\sin\frac{A-B}{2}$. Here $\frac{\theta_1+\theta_2}{2}=\theta_B$ and $\theta_1-\theta_2$ is small, so $\sin\frac{\theta_1-\theta_2}{2}\approx\frac{\theta_1-\theta_2}{2}$. The width of the peak on the $2\theta$ scale is $\beta=\frac12(2\theta_1-2\theta_2)=\theta_1-\theta_2$, taking half of the full spread at the base as the width at half height. So

$$\lambda=2T\cos\theta_B\cdot\frac{\beta}{2}=T\beta\cos\theta_B,\qquad T=\frac{\lambda}{\beta\cos\theta_B}.$$

A more exact treatment for real crystallite shapes puts a constant $K$ in front.

@ cue c-sizebroad | **Size broadening** is the widening of a peak because the crystallites are small. Its width is given by the *Scherrer equation*
$$\beta_D=\frac{K\lambda}{D\cos\theta},\qquad\text{or}\qquad D=\frac{K\lambda}{\beta_D\cos\theta},\tag{1}$$
where $D$ is the crystallite size, $\beta_D$ is in radians and $K$ is the *Scherrer constant*, about $0.9$ for spherical crystallites.

@ wide wsize | A large crystallite with many planes gives a tall, narrow peak. A small crystallite with few planes gives a low, wide peak. Fewer planes cannot cancel the rays a little off the Bragg angle.

@ example x-scherrer | A peak at $2\theta=38.1^\circ$ has a width of $0.40^\circ$ due to size alone; $\lambda=0.15406\,\mathrm{nm}$, $K=0.9$. Convert: $\beta=0.40\times\pi/180=6.981\times10^{-3}\,\mathrm{rad}$; $\theta=19.05^\circ$, $\cos\theta=0.9452$. Then $D=0.9\times0.15406/(6.981\times10^{-3}\times0.9452)=21.0\,\mathrm{nm}$.

#### Strain broadening, derived

@ cue c-microstrain | **Microstrain** $\varepsilon$ is a non-uniform strain: the spacing $d$ of a set of planes varies from place to place in the crystallites, about its mean value. $\varepsilon=\Delta d/d$ measures the spread. Dislocations, point defects, grain boundaries and surface stress in nanoparticles cause it.

A *uniform* strain changes every spacing by the same amount. It moves the peak but does not widen it. A *non-uniform* strain gives a range of spacings, so each part of the sample reflects at a slightly different angle. The peak widens.

@ wide wuniform | Left: all spacings stretched equally (uniform strain), so the peak shifts from its marker but stays narrow. Right: spacings unequal (non-uniform strain), so the peak stays at its marker but becomes wide.

**The angle change, derived.** Start from Bragg's law with $\lambda$ fixed, and let $d$ change by $\Delta d$:

$$\begin{gathered}2d\sin\theta=\lambda,\\[2pt]2\,\Delta d\,\sin\theta+2d\cos\theta\,\Delta\theta=0,\\[2pt]\Delta\theta=-\frac{\Delta d}{d}\tan\theta.\end{gathered}\tag{2}$$

The minus sign says that a larger spacing reflects at a smaller angle. Let the spacings spread from $d(1-\varepsilon)$ to $d(1+\varepsilon)$. By (2) the Bragg angle spreads over $2\varepsilon\tan\theta$ in $\theta$. The pattern is recorded against $2\theta$, which doubles the spread:

@ cue c-strainbroad | **Strain broadening** is the widening of a peak by microstrain. Its width, in radians of $2\theta$, is
$$\beta_\varepsilon=2\times2\varepsilon\tan\theta=4\varepsilon\tan\theta.\tag{3}$$

@ wide wstrainpeaks | Parts of the sample with spacing $d(1+\varepsilon)$, $d$ and $d(1-\varepsilon)$ give narrow peaks at slightly different angles. The measured peak is their sum, of width about $4\varepsilon\tan\theta$ in $2\theta$.

@ example x-strain | Take $\varepsilon=2.0\times10^{-3}$ at $2\theta=60^\circ$. Then $\theta=30^\circ$ and $\tan30^\circ=0.5774$, so $\beta_\varepsilon=4\times2.0\times10^{-3}\times0.5774=4.62\times10^{-3}\,\mathrm{rad}=0.265^\circ$.

#### Remove the instrumental broadening first

@ cue c-instbroad | **Instrumental broadening** $\beta_{\rm inst}$ is the width that the diffractometer gives even for a large, perfect, strain-free crystal. It comes from the spread of the beam, the slit widths and the two close wavelengths K$\alpha_1$ and K$\alpha_2$. It is measured with a standard powder of large, perfect crystallites, such as silicon or LaB$_6$, at the same settings.

The measured peak is the instrumental profile *convolved* (smeared) with the sample profile. The widths combine in one of two ways. Lorentzian widths add, so $\beta=\beta_{\rm obs}-\beta_{\rm inst}$. Gaussian widths add in squares, so $\beta^2=\beta_{\rm obs}^2-\beta_{\rm inst}^2$. The proof uses the convolution of the two shapes; ask the teacher whether it is needed.

@ example x-inst | A sample peak has $\beta_{\rm obs}=0.45^\circ$, and the standard gives $\beta_{\rm inst}=0.10^\circ$ at the same angle. Gaussian correction: $\beta=\sqrt{0.45^2-0.10^2}=0.439^\circ$. Lorentzian correction: $\beta=0.45-0.10=0.35^\circ$. The choice matters, so state which one you use.

#### The Williamson–Hall equation, derived

Assume that the size and strain profiles are both Lorentzian, so their widths add:

$$\beta=\beta_D+\beta_\varepsilon=\frac{K\lambda}{D\cos\theta}+4\varepsilon\tan\theta.$$

Multiply every term by $\cos\theta$, and use $\tan\theta\cos\theta=\sin\theta$:

$$\beta\cos\theta=\frac{K\lambda}{D}+\varepsilon\,(4\sin\theta).\tag{4}$$

This is the Williamson–Hall equation (G. K. Williamson and W. H. Hall, 1953). It has the form of a straight line, $y=c+mx$, with

$$y=\beta\cos\theta,\qquad x=4\sin\theta,\qquad m=\varepsilon,\qquad c=\frac{K\lambda}{D}.$$

@ cue c-whplot | A **Williamson–Hall plot** is the graph of $\beta\cos\theta$ against $4\sin\theta$ for all the peaks of a pattern. The slope of the best straight line gives the microstrain $\varepsilon$, and the intercept $c$ on the $y$-axis gives the crystallite size $D=K\lambda/c$.

**Why the two effects can be separated.** The size term varies as $1/\cos\theta$ and the strain term as $\tan\theta$. These depend on angle in different ways, so peaks at several angles can tell them apart. After multiplying by $\cos\theta$, size gives the same value for every peak (a horizontal line), and strain gives a part that grows in proportion to $\sin\theta$ (the slope).

@ example x-cross | Take $D=30\,\mathrm{nm}$, $\varepsilon=2.5\times10^{-3}$, $K\lambda=0.9\times0.15406=0.13865\,\mathrm{nm}$. The two terms are equal when $K\lambda/(D\cos\theta)=4\varepsilon\tan\theta$, that is when $\sin\theta=K\lambda/(4\varepsilon D)=0.13865/0.30=0.462$. So $\theta=27.5^\circ$ and $2\theta=55.1^\circ$. Below this angle size broadening is larger; above it strain broadening is larger.

#### Fitting the line, derived

The best line through $n$ points $(x_j,y_j)$ is found by least squares, as in Rietveld refinement. Make $S=\sum_j(y_j-c-mx_j)^2$ a minimum:

$$\begin{gathered}\frac{\partial S}{\partial c}=-2\sum_j(y_j-c-mx_j)=0,\\[2pt]\sum y_j=nc+m\sum x_j;\\[6pt]\frac{\partial S}{\partial m}=-2\sum_j x_j(y_j-c-mx_j)=0,\\[2pt]\sum x_jy_j=c\sum x_j+m\sum x_j^2.\end{gathered}$$

Take $c$ from the first equation, $c=(\sum y_j-m\sum x_j)/n$, and put it in the second. Solve for $m$:

$$m=\frac{n\sum x_jy_j-\sum x_j\sum y_j}{n\sum x_j^2-\left(\sum x_j\right)^2},\qquad c=\frac{\sum y_j-m\sum x_j}{n}.\tag{5}$$

@ point method | Williamson–Hall analysis, step by step: (1) fit each peak and read its position $2\theta$ and FWHM; (2) remove the instrumental broadening; (3) convert $\beta$ to radians ($\times\pi/180$) and halve $2\theta$ to get $\theta$; (4) compute $x=4\sin\theta$ and $y=\beta\cos\theta$ for each peak; (5) plot $y$ against $x$ and fit a straight line with (5); (6) microstrain $\varepsilon=m$, crystallite size $D=K\lambda/c$.

@ example x-wh | CeO$_2$ nanoparticles, CuK$\alpha$ ($\lambda=0.15406\,\mathrm{nm}$), $K=0.9$, widths already corrected. The table gives $x=4\sin\theta$ and $y=\beta\cos\theta$ (in units of $10^{-3}\,\mathrm{rad}$).

| $2\theta$ (deg) | $\beta$ (deg) | $\beta$ ($10^{-3}$ rad) | $\cos\theta$ | $x=4\sin\theta$ | $y$ ($10^{-3}$) |
| --- | --- | --- | --- | --- | --- |
| 28.55 | 0.829 | 14.469 | 0.9691 | 0.9863 | 14.022 |
| 33.08 | 0.861 | 15.027 | 0.9586 | 1.1387 | 14.405 |
| 47.48 | 0.975 | 17.017 | 0.9154 | 1.6103 | 15.577 |
| 56.33 | 1.058 | 18.466 | 0.8816 | 1.8880 | 16.279 |
| 69.40 | 1.202 | 20.979 | 0.8221 | 2.2771 | 17.248 |

**Sums** ($n=5$, $y$ in units of $10^{-3}$): $\sum x=7.9006$, $\sum y=77.531$, $\sum x^2=13.6127$, $\sum xy=125.329$.

**Slope:** $m=\dfrac{5(125.329)-7.9006(77.531)}{5(13.6127)-7.9006^2}=\dfrac{14.105}{5.6449}=2.499$, in units of $10^{-3}$. So $\varepsilon=2.50\times10^{-3}$.

**Intercept:** $c=(77.531-2.499\times7.9006)/5=11.558$, so $c=11.56\times10^{-3}\,\mathrm{rad}$.

**Size:** $D=K\lambda/c=0.13865/0.011558=12.0\,\mathrm{nm}$.

**Quick check** with the first and last points: $m=(17.248-14.022)/(2.2771-0.9863)=2.499$. The points lie on the line.

@ wide wwh | The Williamson–Hall plot of the CeO$_2$ example. The intercept gives $D=12.0\,\mathrm{nm}$ and the slope gives $\varepsilon=2.50\times10^{-3}$.

#### Reading the plot

- **Positive slope:** microstrain is present; the slope is $\varepsilon$.
- **Zero slope:** the points lie on a horizontal line, so the broadening is due to size alone. The Scherrer equation then gives the same $D$ for every peak.
- **Negative slope:** a spread of spacings cannot give it. Many papers report it as compressive strain; check the instrumental correction and the peak fits first.
- **Points far from a line:** the size or the strain is different along different crystal directions (anisotropic broadening). One straight line is then only an average.

The Scherrer equation applied to one peak puts all the broadening down to size. If strain is present, the size comes out too small, and more so at high angles.

@ point check | Common mistakes: using $2\theta$ in place of $\theta$; using $\beta$ in degrees in place of radians; forgetting to remove the instrumental broadening; using different units for $\lambda$ and $D$; mixing FWHM with the integral breadth (peak area divided by height), which needs a different $K$. Other forms exist: if both profiles are taken as Gaussian, $\beta^2\cos^2\theta=(K\lambda/D)^2+16\varepsilon^2\sin^2\theta$; with Young's modulus $E$, a uniform-stress form uses $\varepsilon=\sigma/E$. Ask the teacher whether these forms are needed.

### Practice

1. A nanocrystalline powder has microstrain $\varepsilon=1.5\times10^{-3}$. Find the strain broadening $\beta_\varepsilon$, in radians and in degrees, of peaks at $2\theta=40^\circ$ and $2\theta=80^\circ$.
2. A peak at $2\theta=36.2^\circ$ has a corrected width $\beta=0.30^\circ$, due to size alone. Find the crystallite size, with $\lambda=0.15406\,\mathrm{nm}$ and $K=0.9$.
3. A peak at $2\theta=31.8^\circ$ has $\beta_{\rm obs}=0.32^\circ$, and the standard gives $\beta_{\rm inst}=0.08^\circ$. Find the corrected width by the Lorentzian rule and by the Gaussian rule. Find the Scherrer size for each ($\lambda=0.15406\,\mathrm{nm}$, $K=0.9$), and say what the difference shows.
4. Silver nanoparticles are studied with $\lambda=0.15406\,\mathrm{nm}$. The corrected widths are: $(111)$ $2\theta=38.12^\circ$, $\beta=0.415^\circ$; $(200)$ $44.28^\circ$, $0.436^\circ$; $(220)$ $64.43^\circ$, $0.520^\circ$; $(311)$ $77.40^\circ$, $0.591^\circ$. Take $K=0.9$. Make the Williamson–Hall table, fit the line, and find the crystallite size and the microstrain.
5. A Williamson–Hall plot ($\lambda=0.15406\,\mathrm{nm}$, $K=0.9$) has intercept $c=4.0\times10^{-3}\,\mathrm{rad}$ and slope $m=2.5\times10^{-3}$. Find the crystallite size and the microstrain. Then predict the FWHM, in degrees, of a peak at $2\theta=60^\circ$.
6. Crystallites of size $D=20\,\mathrm{nm}$ have microstrain $\varepsilon=2.0\times10^{-3}$ ($\lambda=0.15406\,\mathrm{nm}$, $K=0.9$). At what $2\theta$ are the size and strain broadenings equal? Which is larger for a peak at $2\theta=40^\circ$? Give both widths.
7. Three corrected peaks of a sample ($\lambda=0.15406\,\mathrm{nm}$, $K=0.9$) are: $2\theta=30.0^\circ$, $\beta=0.137^\circ$; $45.0^\circ$, $0.143^\circ$; $60.0^\circ$, $0.153^\circ$. Compute $\beta\cos\theta$ for each. What does the Williamson–Hall plot show about the strain? Find the crystallite size.
8. Crystallites of size $40\,\mathrm{nm}$ have microstrain $1.5\times10^{-3}$ ($\lambda=0.15406\,\mathrm{nm}$, $K=0.9$). Find the total width $\beta$ (in degrees) of a peak at $2\theta=70^\circ$, taking the widths to add. A student puts this width into the Scherrer equation. What size do they get, and why is it wrong?
