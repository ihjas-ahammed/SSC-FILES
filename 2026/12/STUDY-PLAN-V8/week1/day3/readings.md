# Week 1 · Day 3

## The quantum confinement effect

@ Nanoscience and Technology: A7

### Reading

@ point prerequisite | From Day 2: a particle of mass $m$ in an infinite well of width $L$ has energies $E_n=n^2h^2/8mL^2$, $n=1,2,3,\ldots$ The smaller the well, the higher every level and the wider the gaps between levels. In a semiconductor the filled *valence band* and the empty *conduction band* are separated by the *band gap* $E_g$. A photon with energy $h\nu\ge E_g$ can lift an electron across the gap.

#### Electrons, holes and effective mass

@ cue c-hole | When an electron leaves the valence band, it leaves an empty state behind. The neighbouring electrons can move into this empty state one after another, so the empty state moves through the crystal. This moving empty state is called a **hole**. It behaves as a particle with charge $+e$.

@ cue c-effmass | Inside a crystal an electron moves through the periodic potential of the ions. Its response to a force is that of a particle with a different mass, the **effective mass** $m_e^*$. A hole has its own effective mass $m_h^*$. They are written as multiples of the free-electron mass $m_0=9.11\times10^{-31}\,\mathrm{kg}$. For example, in CdS $m_e^*\approx0.21\,m_0$ and $m_h^*\approx0.8\,m_0$.

#### Excitons

@ cue c-exciton | An **exciton** is a bound state of a photo-excited electron and the hole it leaves behind. Light with energy greater than the band gap makes the pair. The electron and hole have equal and opposite charges, so they attract each other and orbit their common centre of mass. The pair is an elementary excitation, or *quasi-particle*, of the solid. After a short time the electron and hole recombine and give off a flash of light.

@ wide wexciton | Follow the picture from the top. A photon enters the crystal. It lifts an electron into the conduction band and leaves a hole. The electron and the hole then circle each other inside the crystal.

Because the electron is bound to its hole, the exciton has slightly less energy than a free electron and a free hole. The bound state is like a hydrogen atom, with the hole in place of the proton. Two differences are important. First, the crystal screens the attraction: the force is divided by the relative permittivity (dielectric constant) $\varepsilon_r$ of the material, which is about $5$ to $12$ in most semiconductors. Second, both particles move, and each has an effective mass. So the Schrödinger equation of the exciton has a kinetic-energy term for each particle and a screened Coulomb term:

$$-\left(\frac{\hbar^2}{2m_h^*}\nabla_h^2+\frac{\hbar^2}{2m_e^*}\nabla_e^2\right)\psi-\frac{e^2}{4\pi\varepsilon_0\varepsilon_r\,|\vec r_e-\vec r_h|}\,\psi=E\psi.$$

Here $\vec r_e$ and $\vec r_h$ are the positions of the electron and the hole, and $\nabla_e^2$, $\nabla_h^2$ act on those positions.

@ cue c-reduced | When two bodies orbit each other, the motion about their centre of mass is the same as that of one body with the **reduced mass**

$$\mu^*=\left[(m_e^*)^{-1}+(m_h^*)^{-1}\right]^{-1}=\frac{m_e^*m_h^*}{m_e^*+m_h^*}.$$

The reduced mass is smaller than either mass. For CdS, $\mu^*=(0.21\times0.8)/(0.21+0.8)\,m_0=0.166\,m_0$.

#### Size of an exciton, derived

Start from the hydrogen atom of the Bohr model. Its radius and ionization energy are

$$\begin{gathered}a_0=\frac{4\pi\varepsilon_0\hbar^2}{m_0e^2}=0.0529\,\mathrm{nm},\\E_R=\frac{m_0e^4}{2(4\pi\varepsilon_0)^2\hbar^2}=13.6\,\mathrm{eV}.\end{gathered}$$

**Change two things.** Replace $\varepsilon_0$ by $\varepsilon_r\varepsilon_0$ (screening), and replace $m_0$ by $\mu^*$ (two moving bodies with effective masses). Then

$$a_B^*=\frac{4\pi\varepsilon_r\varepsilon_0\hbar^2}{\mu^*e^2}=\varepsilon_r\,\frac{m_0}{\mu^*}\,a_0,\tag{1}$$

$$E_R^*=\frac{\mu^*e^4}{2(4\pi\varepsilon_r\varepsilon_0)^2\hbar^2}=\frac{\mu^*}{m_0}\,\frac{13.6\,\mathrm{eV}}{\varepsilon_r^2}.\tag{2}$$

@ cue c-bohrradius | The radius $a_B^*$ in (1) is the **exciton Bohr radius**. It sets the natural size of an exciton in a large crystal. The energy $E_R^*$ in (2) is the *effective Rydberg energy*, the binding energy of the exciton.

@ example x-cds | For CdS take $\varepsilon_r=8.9$ and $\mu^*=0.166\,m_0$. Equation (1) gives $a_B^*=8.9\times0.0529/0.166=2.8\,\mathrm{nm}$, so the exciton is about $6\,\mathrm{nm}$ across. Equation (2) gives $E_R^*=0.166\times13.6/8.9^2=0.029\,\mathrm{eV}$. The exciton is about $50$ times larger than a hydrogen atom and is bound about $500$ times more weakly.

**Two kinds of exciton.** The size depends on the screening.

@ cue c-wannier | A **Mott–Wannier exciton** forms in a semiconductor, where $\varepsilon_r$ is large. Screening weakens the attraction, so the electron and hole orbit far apart. The radius is much larger than the lattice spacing, so the lattice acts only through the effective masses. The binding energy is typically of the order of $0.1\,\mathrm{eV}$ or less.

@ cue c-frenkel | A **Frenkel exciton** forms when $\varepsilon_r$ is very small. The attraction is very strong, so the exciton is about as small as one unit cell, and the electron and hole sit on the same cell. The binding energy is typically about $1\,\mathrm{eV}$.

#### The quantum confinement effect

@ cue c-confine | The **quantum confinement effect** is the change in the energy levels of a material when its size becomes comparable to the size of the exciton. In a nanocrystal the electron and the hole are squeezed by the walls of the crystal. Their energy levels become discrete and the band gap increases as the crystal gets smaller.

**Why it happens.** In a large crystal the exciton has room for its natural orbit of radius $a_B^*$. The lowest $1s$ exciton of CdS is about $6\,\mathrm{nm}$ across. When a crystallite is comparable to this size, the bulk energy-level scheme is no longer valid. The walls, not the Coulomb attraction, now limit the motion. The energy-level scheme then depends on the size, shape and nature of the particle.

@ wide wgap | Compare the two band pictures. The large crystal has its bulk gap. The small crystal has the same material, but the confinement raises the electron levels and lowers the hole levels, so its gap is wider.

**The size dependence.** Solving the Schrödinger equation with the walls included gives the increase of the band gap of a spherical nanoparticle of radius $r$:

$$\begin{gathered}\Delta E=E_{g({\rm nano})}-E_{g({\rm bulk})}\\=\frac{h^2n^2}{8\mu^*r^2}-\frac{1.8e^2}{4\pi\varepsilon_0\varepsilon_r\,r}-0.248E_R^*.\end{gathered}\tag{3}$$

Here $n$ is an integer ($n=1$ for the lowest exciton; larger $n$ gives transitions to excited states). Textbooks often write the second term as $1.8e^2/\varepsilon r$ in Gaussian units; it is the same term.

**Where the first term comes from, derived.** Treat the electron and the hole as two particles, each trapped in a sphere of radius $r$. For the lowest state of a sphere, the radial wave behaves like a standing wave of a one-dimensional well of width $r$: $\psi\propto\sin(\pi\rho/r)/\rho$, which is zero at the surface $\rho=r$. So $k=\pi/r$ and

$$E_e=\frac{\hbar^2k^2}{2m_e^*}=\frac{\hbar^2\pi^2}{2m_e^*r^2}=\frac{h^2}{8m_e^*r^2},\qquad E_h=\frac{h^2}{8m_h^*r^2}.$$

Add the two confinement energies and use the reduced mass:

$$E_e+E_h=\frac{h^2}{8r^2}\left(\frac{1}{m_e^*}+\frac{1}{m_h^*}\right)=\frac{h^2}{8\mu^*r^2}.$$

This is the first term of (3) with $n=1$.

**Read the three terms.**

1. The first term is the particle-in-a-box (localization) energy of the electron and the hole. It goes as $1/r^2$ and raises the gap.
2. The second term is the Coulomb attraction between the electron and the hole. It goes as $1/r$ and lowers the gap a little.
3. The third term is a small, size-independent correction for the correlation in their motion.

For small $r$ the $1/r^2$ term is the largest, so the gap increases. For large $r$ both size terms become very small, and $E_{g({\rm nano})}$ approaches $E_{g({\rm bulk})}$.

@ example x-brus | A CdSe nanocrystal has $\mu^*=0.10\,m_0$ and $\varepsilon_r=10.6$. For $r=2\,\mathrm{nm}$: the first term is $h^2/8\mu^*r^2=0.93\,\mathrm{eV}$ and the Coulomb term is $0.12\,\mathrm{eV}$. For $r=4\,\mathrm{nm}$: $0.23\,\mathrm{eV}$ and $0.06\,\mathrm{eV}$. Doubling the radius divides the first term by $4$ and the second by $2$, so the gap increase is much smaller in the larger crystal.

#### Blue shift: what is measured

@ cue c-blueshift | A **blue shift** is a shift of an absorption edge or an emission peak to shorter wavelength, which is higher photon energy. Because the band gap of a nanocrystal increases as its size decreases, its absorption edge and its emission peak shift towards the blue.

Use $\lambda=hc/E$, or $\lambda\,(\mathrm{nm})=1240/E\,(\mathrm{eV})$. A larger gap gives a shorter wavelength.

Measured optical band gaps of p-type CuAlO$_2$ nanoparticles show the effect:

| Particle size (nm) | Band gap (eV) |
| --- | --- |
| over 90 (bulk) | 3.34 |
| 60 | 3.60 |
| 30 | 3.72 |
| 20 | 3.84 |
| 10 | 3.94 |

@ wide wedge | Transmittance of light through two samples against wavelength. Each sample is opaque at short wavelength and transparent at long wavelength; the rise is the absorption edge. The edge of the $10\,\mathrm{nm}$ particles lies at a shorter wavelength than the edge of the bulk sample.

@ example x-edge | The bulk gap $3.34\,\mathrm{eV}$ puts the absorption edge at $1240/3.34=371\,\mathrm{nm}$. The $10\,\mathrm{nm}$ particles, with $3.94\,\mathrm{eV}$, have their edge at $1240/3.94=315\,\mathrm{nm}$. The edge has moved $56\,\mathrm{nm}$ towards the blue.

@ example vials | The same effect gives quantum dots their colours. CdSe dots of different sizes, lit by ultraviolet light, glow in different colours. The largest dots glow red; as the size decreases, the emitted light moves towards blue. By choosing the size, one chooses the colour. The photoluminescence peak of CuAlO$_2$ nanoparticles also moves to higher energy, from $3.56\,\mathrm{eV}$ for $60\,\mathrm{nm}$ particles to $3.66\,\mathrm{eV}$ for $20\,\mathrm{nm}$ particles.

@ point method | To explain or discuss the quantum confinement effect: (1) define the exciton and its Bohr radius; (2) state that confinement starts when the crystal size is comparable to that radius; (3) write equation (3) and name its three terms; (4) conclude that the gap increases as the size decreases; (5) give the evidence: the blue shift of the absorption edge and the emission peak, and the size-dependent colours of quantum dots.

### Practice

1. A semiconductor has $m_e^*=0.10\,m_0$, $m_h^*=0.40\,m_0$ and $\varepsilon_r=12$. Find the reduced mass of the exciton, its Bohr radius (take $a_0=0.0529\,\mathrm{nm}$) and its binding energy (take $13.6\,\mathrm{eV}$ for hydrogen). Is it a Mott–Wannier or a Frenkel exciton? Give the reason.
2. A spherical nanocrystal has $\mu^*=0.10\,m_0$. Take $h=6.626\times10^{-34}\,\mathrm{J\,s}$, $m_0=9.11\times10^{-31}\,\mathrm{kg}$ and $1\,\mathrm{eV}=1.602\times10^{-19}\,\mathrm J$. Find the confinement term $h^2/8\mu^*r^2$ for $r=3\,\mathrm{nm}$ and for $r=6\,\mathrm{nm}$. By what factor does it change when the radius doubles?
3. The band gap of a material is $3.34\,\mathrm{eV}$ in bulk and $3.72\,\mathrm{eV}$ in $30\,\mathrm{nm}$ particles. Find the absorption-edge wavelength in each case. Name the shift and say what causes it.
4. A nanocrystal has $\mu^*=0.10\,m_0$ and $\varepsilon_r=10$. Take $e=1.602\times10^{-19}\,\mathrm C$ and $\varepsilon_0=8.854\times10^{-12}\,\mathrm{F\,m^{-1}}$, with the other constants as in question 2. Find the confinement term and the Coulomb term $1.8e^2/4\pi\varepsilon_0\varepsilon_rr$ of equation (3) for $r=2\,\mathrm{nm}$ and for $r=10\,\mathrm{nm}$. Which term controls the gap in the small crystal?

## Electron confinement: wells, wires and dots

@ Nanoscience and Technology: A8

### Reading

@ point prerequisite | From Day 2: in a nanosheet of thickness $t$ the electron energy is $E=n_z^2h^2/8mt^2+\hbar^2(k_x^2+k_y^2)/2m$. The confined direction gives a discrete term; each free direction gives a continuous term $\hbar^2k^2/2m$.

A nanostructured material has at least one of its dimensions in the range $1$ to $100\,\mathrm{nm}$. In such materials the properties must be understood with quantum mechanics, not classical mechanics.

#### When does a size confine an electron?

@ cue c-freedom | An electron is **confined** in a direction when the size of the material in that direction is so small that the motion along it is quantized: only standing waves with discrete energies fit. In a direction where the material is large, the electron is *free*: the allowed energies are so close together that they form a continuum. Each free direction is a **degree of freedom** for the electron's motion.

**A size criterion, derived.** In a well of width $L$, the gap between the two lowest levels is

$$E_2-E_1=\frac{(2^2-1^2)h^2}{8mL^2}=\frac{3h^2}{8mL^2}.$$

The electron feels the levels as separate only when this gap is larger than the thermal energy $k_BT$, where $k_B=1.38\times10^{-23}\,\mathrm{J\,K^{-1}}$ is the Boltzmann constant. Set the two equal to find the largest width that still confines:

$$\frac{3h^2}{8mL_c^2}=k_BT\quad\Longrightarrow\quad L_c=\sqrt{\frac{3h^2}{8mk_BT}}.\tag{1}$$

@ example x-critical | At $T=300\,\mathrm K$, a free electron ($m=m_0$) gives $L_c=6.6\,\mathrm{nm}$. In GaAs, where $m_e^*=0.067\,m_0$, the light effective mass gives $L_c=25.5\,\mathrm{nm}$. These lengths lie inside the $1$ to $100\,\mathrm{nm}$ range. That is why quantum effects appear in nanomaterials but not in bulk solids.

#### Confinement in one, two and three directions

@ cue d-classes | Count the confined directions. **Quantum well** (thin film, nanosheet): confined in one direction, free in two, so it is a two-dimensional (2D) material. **Quantum wire** (nanowire, nanorod, nanobelt, nanotube): confined in two directions, free in one, so it is one-dimensional (1D). **Quantum dot** (nanoparticle, nanodot): confined in all three directions, free in none, so it is zero-dimensional (0D). A bulk solid is confined in no direction and is three-dimensional (3D).

@ point check | The dimension in the name counts the **free** directions, not the small ones. A thin film has one small dimension, yet it is a 2D material. Use: dimensionality $=3-$(number of confined directions).

**The energy in each class.** Take a box with $V=0$ inside and $V\to\infty$ at the walls. Each confined direction of width $d$ adds a discrete term $n^2h^2/8md^2$. Each free direction adds a continuous term $\hbar^2k^2/2m$.

$$\begin{gathered}\text{well (2D):}\quad E=\frac{h^2n_z^2}{8md^2}+\frac{\hbar^2(k_x^2+k_y^2)}{2m},\\[3pt]\text{wire (1D):}\quad E=\frac{h^2(n_y^2+n_z^2)}{8md^2}+\frac{\hbar^2k_x^2}{2m},\\[3pt]\text{dot (0D):}\quad E=\frac{h^2(n_x^2+n_y^2+n_z^2)}{8md^2}.\end{gathered}$$

**What the electron can do.** In a well it moves freely in a plane, so each value of $n_z$ starts a continuous sub-band. In a wire it moves freely along one line, and each pair $(n_y,n_z)$ starts a sub-band. In a dot no motion is free, so every energy is discrete, as in an atom. A quantum dot is therefore often called an *artificial atom*.

The ball in the groove beside the definition of confinement shows a quantum wire: the walls stop the ball on both sides, so only one direction of motion is left.

@ example x-ladder | An electron in GaAs ($m_e^*=0.067\,m_0$) is confined by walls $10\,\mathrm{nm}$ apart. One confined direction gives a lowest confinement energy $h^2/8m_e^*d^2=0.056\,\mathrm{eV}$. A wire of $10\,\mathrm{nm}\times10\,\mathrm{nm}$ has $(n_y,n_z)=(1,1)$ and gives $2\times0.056=0.11\,\mathrm{eV}$. A cubic dot of side $10\,\mathrm{nm}$ has $(1,1,1)$ and gives $3\times0.056=0.17\,\mathrm{eV}$. Each extra confined direction raises the lowest energy.

#### Examples of each class

- 0D: quantum dots such as CdSe nanocrystals, metal nanoparticles, fullerenes.
- 1D: nanowires, nanorods, nanobelts, carbon nanotubes.
- 2D: thin films, quantum wells, nanosheets such as graphene.
- 3D: bulk solids, and solids built from nanocrystals in which no single crystal is small in all directions.

@ point method | To describe the classification of nanomaterials by dimension: (1) state that a nanomaterial has at least one dimension in $1$ to $100\,\mathrm{nm}$; (2) explain confinement as quantization of the motion along a small dimension; (3) give the four classes with the number of confined and free directions and an example of each; (4) write the energy expression of each class and say which parts are discrete and which are continuous.

### Practice

1. Classify each object as 0D, 1D, 2D or 3D, and state the number of confined and free directions: (a) a film $5\,\mathrm{nm}$ thick and $1\,\mathrm{cm}$ wide; (b) a wire $20\,\mathrm{nm}$ across and $5\,\mu\mathrm m$ long; (c) a sphere $4\,\mathrm{nm}$ in diameter; (d) a copper block $1\,\mathrm{mm}$ on each side.
2. A free electron ($m_0=9.11\times10^{-31}\,\mathrm{kg}$) is confined by walls $2.0\,\mathrm{nm}$ apart. Take $h=6.626\times10^{-34}\,\mathrm{J\,s}$ and $1\,\mathrm{eV}=1.602\times10^{-19}\,\mathrm J$. Find the lowest confinement energy in a well, in a square wire and in a cubic dot of this width.
3. Using equation (1), find the critical width $L_c$ at $300\,\mathrm K$ for an electron of effective mass $0.10\,m_0$. Take $k_B=1.38\times10^{-23}\,\mathrm{J\,K^{-1}}$ and the constants of question 2. Would a film $50\,\mathrm{nm}$ thick show confinement at room temperature?
4. Write the energy of an electron in a quantum wire with square cross-section of side $d$, free along $x$. In units of $h^2/8md^2$, list the three lowest values of the confinement energy and the number of $(n_y,n_z)$ pairs that give each one.

## Gain, frequency response and bandwidth

@ Electronics II: E10, E11

### Reading

@ cue d-gains | The **gain** of an amplifier is the ratio of its output to its input. **Voltage gain** $A_v=V_{\rm out}/V_{\rm in}$, **current gain** $A_i=I_{\rm out}/I_{\rm in}$, and **power gain** $A_p=P_{\rm out}/P_{\rm in}$. Use r.m.s. values. Since $P=VI$ at each port, $A_p=A_vA_i$.

#### Frequency response and bandwidth

@ cue response | The **frequency response** of an amplifier is the curve of its voltage gain (or power gain) against signal frequency. It shows how the gain responds to changes in frequency. Gain varies with frequency because the reactances of the capacitors in the circuit change with frequency.

@ wide wresponse | Read the curve in three regions. At low frequency the gain falls, because the coupling and bypass capacitors have large reactance. In the midband the gain is nearly constant at its maximum. At high frequency the gain falls again, because small junction and stray capacitances have small reactance and divert the signal. The dashed line is at $0.707$ of the maximum.

@ cue d-bandwidth | The **bandwidth** is the range of frequencies over which the voltage gain is equal to or greater than $70.7\%$ of the maximum gain. The two limits are the **lower cut-off frequency** $f_1$ and the **upper cut-off frequency** $f_2$, and $BW=f_2-f_1$.

**Why $70.7\%$ is the "3 dB" and "half-power" point.** At a cut-off, $A_v=A_{\max}/\sqrt2=0.707A_{\max}$. The fall in decibels is

$$20\log_{10}\frac{A_{\max}}{0.707A_{\max}}=20\log_{10}\sqrt2=3.01\,\mathrm{dB}.$$

Power goes as voltage squared, so the power at a cut-off is $(0.707)^2=0.5$ of the midband power. The cut-offs are therefore also called the $3\,\mathrm{dB}$ frequencies or the half-power frequencies.

The decibel gain of an amplifier is $10\log_{10}(P_{\rm out}/P_{\rm in})$ for power, or $20\log_{10}(V_{\rm out}/V_{\rm in})$ for voltage across equal resistances. The centre frequency $f_0$, where the gain is greatest, is the geometric mean of the cut-offs, $f_0=\sqrt{f_1f_2}$. For distortionless amplification, the signal frequencies must lie inside the bandwidth.

@ example x-response | An amplifier has a maximum voltage gain of $200$. The gain falls to $0.707\times200=141.4$ at $30\,\mathrm{Hz}$ and at $18\,\mathrm{kHz}$. So $f_1=30\,\mathrm{Hz}$, $f_2=18\,\mathrm{kHz}$ and $BW=18\,000-30=17\,970\,\mathrm{Hz}$. The centre frequency is $f_0=\sqrt{30\times18\,000}\approx735\,\mathrm{Hz}$.

#### Why 3 dB and not 1 dB

The cut-off is chosen at **half power**, a point with a clear physical meaning. Half power is a change of $10\log_{10}(1/2)=-3.01\,\mathrm{dB}$. A $1\,\mathrm{dB}$ drop leaves $10^{-0.1}=0.794$ of the power, a fall of only about $21\%$. The ear hardly notices a change of about $1\,\mathrm{dB}$, so it would be too strict a limit. A drop of $3\,\mathrm{dB}$ is a clearly noticeable change, and it corresponds to the simple values $P/2$ and $V/\sqrt2$.

### Practice

1. An amplifier has a maximum voltage gain of $500$. The gain falls to $353.5$ at $40\,\mathrm{Hz}$ and at $25\,\mathrm{kHz}$. State what the frequency response is, and find the cut-off frequencies, the bandwidth and the maximum gain in decibels.
2. Find the fraction of midband power that remains when the gain is down by (a) $1\,\mathrm{dB}$, (b) $3\,\mathrm{dB}$ and (c) $6\,\mathrm{dB}$. Say which one defines the cut-off frequency and why.

## The RC-coupled amplifier

@ Electronics II: E3

### Reading

@ cue rccouple | In **RC (resistance–capacitance) coupling**, a coupling capacitor $C_C$ takes the output of one stage to the base of the next, where it meets the bias resistors. It is the most popular coupling.

@ wide wrc2 | Draw this one. Follow the signal from the left: input capacitor $C_{\rm in}$, first transistor, its collector load $R_C$, the coupling capacitor $C_C$, second transistor, output capacitor, output. Each stage has its own $R_1$, $R_2$, $R_E$ and $C_E$.

@ point prerequisite | From Electronics I: in a common-emitter (CE) stage the signal enters at the base and leaves at the collector, and the emitter is common to both. The base current $I_B$ controls the collector current, $I_C\approx\beta I_B$, where $\beta$ (typically $50$ to $300$) is the current gain. The collector voltage is $V_C=V_{CC}-I_CR_C$, so a change $\Delta I_B$ gives $\Delta V_C=-\beta R_C\,\Delta I_B$. The minus sign is the phase inversion.

**The parts.** $R_1$, $R_2$ and $R_E$ bias each transistor and stabilise its operating point. $R_C$ is the collector load. $C_E$ gives the signal a low-reactance path past $R_E$; without it much of the gain would be lost. $C_C$ passes a.c. and blocks d.c., so one stage does not shift the operating point of the other.

#### Working

**One CE stage.** On the positive half-cycle the base–emitter voltage rises. The base current rises, so the collector current rises (it is about $\beta$ times larger). The drop across $R_C$ rises, so the collector voltage falls. The output is a larger, inverted copy of the input.

**Two stages.** The amplified signal across the first $R_C$ passes through $C_C$ to the second base. The second transistor amplifies it again. Two inversions give an output in phase with the input. An even number of CE stages gives no inversion; an odd number inverts.

**Loading.** The input resistance $R_{\rm in}$ of the second stage is in parallel with the first $R_C$. So the first stage works into a smaller load $R_C\parallel R_{\rm in}$, and its gain falls. The last stage is not loaded this way. The total gain is the product of the **loaded** gains.

@ example x-cascade3 | One stage alone has a voltage gain of $60$ with $R_C=500\,\Omega$. Each stage has $R_{\rm in}=1\,\mathrm{k\Omega}$. The first stage load becomes $500\times1000/1500=333\,\Omega$, so its gain is $60\times333/500=40$. The second keeps $60$. The total is about $2400$, not $60^2=3600$.

#### Frequency response of the RC-coupled amplifier

@ wide wresponse | The gain is flat in the middle, from about $50\,\mathrm{Hz}$ to $20\,\mathrm{kHz}$, and falls at both ends.

**Low frequencies (below about 50 Hz).** The reactance of $C_C$ is high, so only part of the signal reaches the next stage. $C_E$ also has a high reactance, so it cannot bypass $R_E$ well. Both lower the gain.

**High frequencies (above about 20 kHz).** $C_C$ is a short circuit, so the loading by the next stage is at its full value. The small base–emitter junction capacitance now has a low reactance; it raises the base current and lowers $\beta$. The gain falls.

**Mid frequencies.** The effects of the capacitors are small and nearly balance, so the gain is almost constant.

#### Merits, limits and uses

**Merits:** excellent frequency response over the audio range; low cost, since it needs only resistors and capacitors; small size and light weight.

**Limits:** low voltage and power gain because of loading; it can become noisy with age, especially in moist climates; poor impedance matching, so little power reaches a low-resistance loudspeaker.

**Use:** voltage amplification, for example in the first stages of a public-address system. It is rarely used in the final power stage.

@ point method | A question on "the working of a CE amplifier and its frequency response" needs: the one-stage circuit, the inverted-output argument above, then the response curve with the three regions.

### Practice

1. Each stage of a two-stage RC-coupled amplifier has $R_C=2\,\mathrm{k\Omega}$ and input resistance $1\,\mathrm{k\Omega}$. A stage alone has a voltage gain of $80$. Find the gain of each stage and the overall gain. Then explain why the gain falls at very low and at very high frequencies.

## Temperature scale, reservoirs and isobaric change

@ Thermodynamics: T9, T10, T11

### Reading

#### The ideal-gas temperature scale

@ cue c-gasscale | A **constant-volume gas thermometer** holds a gas at fixed volume and measures its pressure. From $p=(Nk_B/V)\,T$, the pressure is proportional to $T$.

@ wide wthermometer | The bulb of gas sits in the bath whose temperature is wanted. The mercury manometer keeps the volume fixed and reads the pressure.

The fixed point is the *triple point of water*, where ice, liquid water and vapour coexist. Its temperature is defined as $T_{\rm tp}=273.16\,\mathrm K$. If the gas pressure is $p_{\rm tp}$ there and $p$ in the bath, then $T/T_{\rm tp}=p/p_{\rm tp}$.

@ cue c-gasscale | Real gases differ a little from an ideal gas. The differences vanish when less gas is used in the bulb. So the **ideal-gas temperature scale** is defined by the limit

$$T=273.16\,\mathrm K\times\lim_{p_{\rm tp}\to0}\frac{p}{p_{\rm tp}}.$$

In this limit every gas gives the same reading.

@ wide wgaslines | Pressure against temperature for three amounts of gas at fixed volume. The straight lines have different slopes, but all of them point to zero pressure at the same temperature: absolute zero, $0\,\mathrm K$.

#### Reservoirs

@ cue c-reservoir | A **reservoir** is a body so large that it can give or take heat without a noticeable change in its temperature. A lake, the atmosphere and a large water bath are examples.

**Why its temperature holds.** From $\Delta T=Q/C$, a very large heat capacity $C$ gives a very small $\Delta T$ for any ordinary $Q$.

#### Isobaric processes

@ cue c-isobar | An **isobaric process** is a change of state at constant pressure. The quantity that stays constant is the pressure $p$.

@ wide wisobar | A piston carries a fixed weight and moves freely. Heating the gas raises the piston, while the weight keeps the pressure the same.

For an ideal gas at constant $p$ and fixed $n$, $V/T=nR/p$ is constant, so

$$\frac{V_1}{T_1}=\frac{V_2}{T_2}.$$

On a $p$–$V$ diagram an isobaric process is a straight line parallel to the $V$ axis. (An isochoric process keeps $V$ constant; an isothermal process keeps $T$ constant.)

@ example x-isobar | A gas at constant pressure occupies $2.0\,\mathrm L$ at $300\,\mathrm K$. At $450\,\mathrm K$ its volume is $2.0\times450/300=3.0\,\mathrm L$.

### Practice

1. A constant-volume gas thermometer reads $1.50\times10^4\,\mathrm{Pa}$ at the triple point of water and $2.05\times10^4\,\mathrm{Pa}$ in a bath. Find the bath temperature on this gas's scale. Say what limit turns it into the ideal-gas scale.
2. A nail of heat capacity $5.0\,\mathrm{J\,K^{-1}}$ cools from $600\,\mathrm K$ in a pond of heat capacity $1.0\times10^9\,\mathrm{J\,K^{-1}}$ at $300\,\mathrm K$. Estimate the temperature rise of the pond and say why the pond is a reservoir.
3. One mole of ideal gas has $V=0.025\,\mathrm{m^3}$ at $300\,\mathrm K$. It is heated isobarically to $450\,\mathrm K$. Name the quantity held constant, find its value, and find the new volume ($R=8.314\,\mathrm{J\,mol^{-1}\,K^{-1}}$).

## Microstates and ensembles

@ Thermodynamics: T12, T13

### Reading

@ cue coins | A **microstate** is a complete specification of the system at the microscopic level, such as which way up every coin lies, or the position and momentum of every molecule. A **macrostate** is a specification by a few measured quantities only, such as the number of heads, or the pressure and temperature of a gas. Many microstates belong to one macrostate.

@ wide wcoins | A box of $100$ coins after a long shake. Each coin is heads or tails, so there are $2^{100}\approx1.27\times10^{30}$ microstates. We only count the heads: that count is the macrostate.

@ cue multiplicity | The **multiplicity** $\Omega$ of a macrostate is the number of microstates that belong to it. For $N$ coins with $n$ heads, choose which $n$ of the $N$ coins are heads:

$$\Omega(n)=\frac{N!}{n!\,(N-n)!}.$$

**Equal probabilities.** In an isolated system that has reached equilibrium, every accessible microstate is taken to be equally likely. Then the probability of a macrostate is $\Omega/(\text{total microstates})$. For $100$ coins, $\Omega(50)=1.01\times10^{29}$, while $\Omega(100)=1$. A $50$–$50$ split has probability $0.080$. All heads has probability about $8\times10^{-31}$. The equilibrium macrostate is the one with the largest multiplicity. For large $N$ the peak in $\Omega$ is so sharp that the system is almost always found very near it.

@ wide wmultiplicity | Bars of $\Omega(n)$ against the number of heads $n$. The bars peak sharply in the middle and fall to almost nothing at the ends.

#### Ensembles

@ cue d-ensemble | An **ensemble** is a large collection of imaginary copies of a system, all with the same macroscopic constraints but in different microstates. Averages over the ensemble give the measured values.

@ cue ensembles | There are three standard ensembles. Choose one by asking what the boundary of each copy lets through. **Microcanonical:** isolated; energy $E$, volume $V$ and particle number $N$ are fixed. **Canonical:** exchanges energy only; $T$, $V$ and $N$ are fixed. **Grand canonical:** exchanges energy and particles; $T$, $V$ and the chemical potential $\mu$ are fixed.

The *chemical potential* $\mu$ governs the flow of particles, in the way that temperature governs the flow of heat.

@ cue canonical | A **canonical ensemble** is an ensemble of copies that each have fixed particle number $N$ and fixed volume $V$, and are each in thermal contact with a large heat reservoir at temperature $T$. Energy can pass to and from the reservoir, so the energy of a copy can fluctuate, while $T$ is fixed by the reservoir.

**Why the Boltzmann factor appears, derived.** Let the system plus reservoir be isolated with total energy $E_t$. If the system is in microstate $i$ with energy $E_i$, the reservoir has $E_t-E_i$. All microstates of the whole are equally likely, so $P_i$ is proportional to the number of reservoir microstates, $\Omega_R(E_t-E_i)$. The reservoir is large, so $E_i\ll E_t$. Expand the logarithm and use the statistical definition of temperature, $1/k_BT=\partial\ln\Omega_R/\partial E$:

$$\begin{gathered}\ln\Omega_R(E_t-E_i)\approx\ln\Omega_R(E_t)-\frac{E_i}{k_BT}\\\Longrightarrow\quad P_i\propto e^{-E_i/k_BT}.\end{gathered}$$

Here $k_B=1.38\times10^{-23}\,\mathrm{J\,K^{-1}}$ is the Boltzmann constant.

@ cue d-partition | The **partition function** $Z=\sum_ie^{-E_i/k_BT}$ is the sum of the Boltzmann factors over all microstates. It makes the probabilities add up to one: $P_i=e^{-E_i/k_BT}/Z$. If a level has $g_i$ microstates with the same energy, it contributes $g_ie^{-E_i/k_BT}$.

The mean energy of the canonical ensemble is

$$\langle E\rangle=\sum_iE_iP_i=\frac{1}{Z}\sum_iE_ie^{-E_i/k_BT}.$$

In the microcanonical ensemble every accessible microstate has the same probability. In the canonical ensemble a state of higher energy is less probable. In the grand canonical ensemble the factor is $e^{-(E_i-\mu N_i)/k_BT}$.

@ example canonical | A system has two microstates with energies $0$ and $\varepsilon$, where $\varepsilon=k_BT\ln2$. Then $e^{-\varepsilon/k_BT}=1/2$, so $Z=1+\tfrac12=\tfrac32$. The probabilities are $P_0=1/Z=2/3$ and $P_1=(1/2)/Z=1/3$. The mean energy is $\langle E\rangle=0\times\tfrac23+\varepsilon\times\tfrac13=\varepsilon/3$.

### Practice

1. Four coins are tossed. List the macrostates by the number of heads, give the multiplicity of each, and find the probability of exactly two heads. Use this to distinguish microstates from macrostates.
2. Name the ensemble for (a) a rigid sealed insulated vessel, (b) a sealed rigid vial in a water bath and (c) an open region of gas inside a large room. State the fixed quantities in each.

## The binding-energy curve and nuclear stability

@ Nuclear and Particle Physics: U3

### Reading

@ point prerequisite | From Day 2: the *binding energy* $B$ of a nucleus is the energy needed to separate it into its free protons and neutrons. It equals the mass defect times $c^2$: $B=(ZM_H+Nm_n-M)c^2$, with atomic masses. The binding energy per nucleon is $B/A$.

#### The binding-energy curve

@ wide wbecurve | Binding energy per nucleon (vertical) against mass number $A$ (horizontal). Sketch exactly this shape: a steep rise, a broad maximum, and a slow fall. Mark $8.8\,\mathrm{MeV}$ near $A\approx56$ and $7.6\,\mathrm{MeV}$ at $A=238$.

**Salient features.**

1. Apart from a few nuclei, the points lie on a smooth curve.
2. For light nuclei ($A<12$), $B/A$ is small and rises quickly.
3. There are sharp peaks at $^4\mathrm{He}$, $^{12}\mathrm C$ and $^{16}\mathrm O$. These are more stable than their neighbours.
4. There is a flat maximum of about $8.8\,\mathrm{MeV}$ around $A\approx50$ to $60$ (the iron region). The average from $A=50$ to $140$ is about $8.5\,\mathrm{MeV}$.
5. Beyond $A\approx140$ the value falls slowly, to $7.6\,\mathrm{MeV}$ at $A=238$.

#### Binding energy and stability

@ cue c-stability | A nucleus with a larger **binding energy per nucleon** is more **stable**: more energy per particle is needed to take it apart. Total binding energy is not the test, because it grows with the number of nucleons.

**Why the curve rises and falls (picture).** The nuclear force has a short range, so each nucleon attracts only its neighbours. In a small nucleus many nucleons are on the surface with few neighbours, so $B/A$ is low. In a large nucleus the long-range repulsion between all the protons grows, so $B/A$ falls again.

**Fusion.** Two light nuclei join into a heavier one with a larger $B/A$, and energy is released.

**Fission.** A heavy nucleus splits into two middle-sized ones with a larger $B/A$, and energy is released.

$$\text{energy released}=B_{\rm final}-B_{\rm initial}.$$

@ example x-becurve | Joining two deuterons ($B/A=1.11\,\mathrm{MeV}$) into $^4\mathrm{He}$ ($B/A=7.07\,\mathrm{MeV}$) releases $4(7.07-1.11)=23.8\,\mathrm{MeV}$.

### Practice

1. Sketch the binding-energy curve and mark its main features. A nucleus with $A=240$ and $B/A=7.6\,\mathrm{MeV}$ splits into two nuclei with $A=120$ and $B/A=8.5\,\mathrm{MeV}$. Find the energy released and say why this nucleus is less stable than its fragments.

## Neutron and proton separation energies

@ Nuclear and Particle Physics: U4

### Reading

@ cue c-separation | The **neutron separation energy** $S_n$ is the minimum energy needed to remove the last neutron from a nucleus. The **proton separation energy** $S_p$ is the same for the last proton. $S_n$ is also called the binding energy of that neutron.

**Neutron, derived.** Start: $M(A,Z)$. End: the atom $M(A-1,Z)$ plus a free neutron. The energy that must be supplied is the gain in rest energy:

$$S_n=\big[M(A-1,Z)+m_n-M(A,Z)\big]c^2.$$

**Proton.** Removing a proton leaves element $Z-1$. The proton and one electron together make a hydrogen atom:

$$S_p=\big[M(A-1,Z-1)+M_H-M(A,Z)\big]c^2.$$

**In terms of binding energy.** Since $B=(ZM_H+Nm_n-M)c^2$, the free-particle masses cancel and

$$\begin{gathered}S_n=B(A,Z)-B(A-1,Z),\\S_p=B(A,Z)-B(A-1,Z-1).\end{gathered}$$

The neutron separation energy is not the same as $B/A$. $B/A$ is an average over all nucleons; $S_n$ belongs to the last one.

#### Units

$1\,\mathrm u=931.5\,\mathrm{MeV}$ and $1\,\mathrm{MeV}=1.602\times10^{-13}\,\mathrm J$. To give an answer in u, MeV and joules, find the mass difference first, multiply by $931.5$, then by $1.602\times10^{-13}$.

@ example x-separate | For $^{13}_6\mathrm C$ ($M=13.003355\,\mathrm u$) the last neutron leaves $^{12}\mathrm C$ ($12\,\mathrm u$). $S_n=12+1.008665-13.003355=0.005310\,\mathrm u=4.95\,\mathrm{MeV}=7.92\times10^{-13}\,\mathrm J$.

### Practice

1. The atomic masses are $^{16}_8\mathrm O=15.994915\,\mathrm u$ and $^{15}_7\mathrm N=15.000109\,\mathrm u$; $M_H=1.007825\,\mathrm u$. Define the proton separation energy and find it for $^{16}\mathrm O$ in u, MeV and joules.
