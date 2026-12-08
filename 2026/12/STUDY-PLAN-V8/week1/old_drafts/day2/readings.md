# Week 1 · Day 2

## Confined particles: the box, the nanodot, and uses of the Schrödinger equation

@ Nanoscience and Technology: 3, 4

### Reading

#### The wavefunction and its rules

@ cue d-wavefn | The **wavefunction** $\psi(x)$ describes a quantum particle. The quantity $|\psi|^2\,dx$ is the probability of finding the particle between $x$ and $x+dx$. An acceptable wavefunction is single-valued and continuous. Where the potential is finite, its slope $d\psi/dx$ is also continuous.

For a particle of mass $m$ and total energy $E$ in a potential energy $V(x)$, the time-independent Schrödinger equation in one dimension is

$$-\frac{\hbar^2}{2m}\frac{d^2\psi}{dx^2}+V(x)\,\psi=E\,\psi,\qquad \hbar=\frac{h}{2\pi},$$

where $h=6.626\times10^{-34}\,\mathrm{J\,s}$ is the Planck constant. The solutions that obey the rules above give the allowed energies.

#### The infinite potential well (a particle in a 1D box)

@ cue well | An **infinite potential well** of width $L$ has $V=0$ for $0<x<L$ and $V\to\infty$ for $x\le0$ and $x\ge L$. The particle needs infinite energy to leave, so $\psi=0$ outside the well. Only the standing waves that fit exactly between the walls are allowed.

@ wide wwell | Look at the picture first. The two walls are infinitely high. The particle moves freely between them. Each allowed state is a standing wave with zero height at both walls. The lowest state has one hump, the next has two, and the third has three. The level heights rise as $1:4:9$; the drawing compresses the spacing so all three fit.

**Set up the equation.** Inside the well $V=0$, so

$$\frac{d^2\psi}{dx^2}=-k^2\psi,\qquad k=\frac{\sqrt{2mE}}{\hbar}.$$

**General solution.** Two functions have a second derivative equal to $-k^2$ times themselves, $\sin kx$ and $\cos kx$. So

$$\psi(x)=A\sin kx+B\cos kx.\tag{1}$$

**Boundary at $x=0$.** The wavefunction is continuous and is zero outside, so $\psi(0)=0$. In (1), $\sin0=0$ and $\cos0=1$, so $B=0$.

**Boundary at $x=L$.** Again $\psi(L)=0$, so $A\sin kL=0$. If $A=0$ the particle is nowhere, so $A\ne0$ and

$$\sin kL=0\quad\Longrightarrow\quad kL=n\pi,\qquad n=1,2,3,\ldots\tag{2}$$

The value $n=0$ gives $\psi=0$ everywhere, which is not allowed. Negative $n$ only changes the sign of $\psi$, so it gives the same states.

**Allowed energies.** Put $k=n\pi/L$ from (2) into $E=\hbar^2k^2/2m$:

$$E_n=\frac{\hbar^2}{2m}\left(\frac{n\pi}{L}\right)^2=\frac{n^2\pi^2\hbar^2}{2mL^2}=\frac{n^2h^2}{8mL^2}.\tag{3}$$

The last step uses $\hbar=h/2\pi$, so $\pi^2\hbar^2=h^2/4$.

@ cue d-quantize | **Quantization** means that only discrete energies are allowed, labelled by the **quantum number** $n$. The lowest energy $E_1=h^2/8mL^2$ is not zero. This is the **zero-point energy**: a confined particle can never be completely at rest.

**Normalization.** The particle must be somewhere in the well, so $\int_0^L|\psi|^2dx=1$. Use $\sin^2\theta=\tfrac12(1-\cos2\theta)$. The cosine term integrates to zero over whole humps, so

$$\begin{gathered}\int_0^L A^2\sin^2\frac{n\pi x}{L}\,dx=A^2\cdot\frac{L}{2}=1\\\Longrightarrow\quad A=\sqrt{\frac{2}{L}}.\end{gathered}$$

$$\psi_n(x)=\sqrt{\frac{2}{L}}\,\sin\frac{n\pi x}{L}.$$

**Why only $\psi$ matches at these walls.** At a finite step both $\psi$ and $d\psi/dx$ are continuous. At an infinite wall the potential is not finite, so the slope can change suddenly. Only $\psi=0$ is required at the wall.

**Size dependence.** Equation (3) has $L^2$ in the denominator. The gap between neighbouring levels is

$$E_{n+1}-E_n=\big[(n+1)^2-n^2\big]\frac{h^2}{8mL^2}=(2n+1)\frac{h^2}{8mL^2}.$$

Halve the width and every level, and every gap, becomes four times larger. In a large box the levels crowd together and look continuous. In a nanometre box they are widely spaced.

@ example wellnum | Take an electron, $m=9.11\times10^{-31}\,\mathrm{kg}$, in a well of width $L=1.0\,\mathrm{nm}=1.0\times10^{-9}\,\mathrm m$. Then $h^2/8mL^2=(6.626\times10^{-34})^2\big/\big[8(9.11\times10^{-31})(1.0\times10^{-9})^2\big]$ $=6.02\times10^{-20}\,\mathrm J$. Divide by $1.602\times10^{-19}\,\mathrm{J/eV}$: $E_1=0.376\,\mathrm{eV}$. Then $E_2=4E_1=1.50\,\mathrm{eV}$ and $E_3=9E_1=3.38\,\mathrm{eV}$.

#### The particle in a 3D box: the nanodot

@ cue box3d | A **nanodot** (quantum dot) traps a particle in all three directions. Model it as a cube of side $L$ with $V=0$ inside and $V\to\infty$ outside.

The Schrödinger equation in three dimensions is

$$\begin{gathered}-\frac{\hbar^2}{2m}\nabla^2\psi+V\psi=E\psi,\\\nabla^2=\frac{\partial^2}{\partial x^2}+\frac{\partial^2}{\partial y^2}+\frac{\partial^2}{\partial z^2}.\end{gathered}$$

**Separate the variables.** Inside the box $V=0$. Try $\psi=X(x)\,Y(y)\,Z(z)$. Substitute and divide by $XYZ$:

$$-\frac{\hbar^2}{2m}\left(\frac{X''}{X}+\frac{Y''}{Y}+\frac{Z''}{Z}\right)=E.$$

The first term depends only on $x$, the second only on $y$, and the third only on $z$. Their sum is a constant for all $x,y,z$, so each term must be a constant by itself. Call them $E_x$, $E_y$, $E_z$, with $E=E_x+E_y+E_z$:

$$-\frac{\hbar^2}{2m}X''=E_xX,\quad\text{and the same for }Y\text{ and }Z.$$

**Use the 1D result three times.** Each equation is the infinite well again, with $X=0$ at $x=0$ and $x=L$. So $X=\sqrt{2/L}\,\sin(n_x\pi x/L)$ with $E_x=n_x^2h^2/8mL^2$, and the same for $y$ and $z$. Therefore

$$\begin{gathered}\psi_{n_xn_yn_z}=\left(\frac{2}{L}\right)^{3/2}\sin\frac{n_x\pi x}{L}\\\times\sin\frac{n_y\pi y}{L}\,\sin\frac{n_z\pi z}{L},\end{gathered}$$

$$\begin{gathered}E_{n_xn_yn_z}=\frac{h^2}{8mL^2}\left(n_x^2+n_y^2+n_z^2\right),\\n_x,n_y,n_z=1,2,3,\ldots\end{gathered}$$

For a box with sides $L_x$, $L_y$, $L_z$ the same steps give

$$E_{n_xn_yn_z}=\frac{h^2}{8m}\left(\frac{n_x^2}{L_x^2}+\frac{n_y^2}{L_y^2}+\frac{n_z^2}{L_z^2}\right).$$

@ cue d-degen | **Degeneracy** is the number of different states that have the same energy. In a cube, $(2,1,1)$, $(1,2,1)$ and $(1,1,2)$ all give $n_x^2+n_y^2+n_z^2=6$. That level is three-fold degenerate.

@ example levels | In units of $h^2/8mL^2$ the cube levels are: $(1,1,1)\to3$, not degenerate; $(2,1,1)$ and its two rearrangements $\to6$, three-fold; $(2,2,1)$ and rearrangements $\to9$, three-fold; $(3,1,1)$ and rearrangements $\to11$, three-fold; $(2,2,2)\to12$, not degenerate; $(3,2,1)$ in all six orders $\to14$, six-fold. Count the rearrangements of the three numbers to find each degeneracy.

#### Zero-dimensional nanostructures and the other classes

@ cue dims | A **zero-dimensional nanostructure** has all three dimensions in the nanometre range, about $1$ to $100\,\mathrm{nm}$. The electron is confined in all three directions and has no direction of free motion. Its energy levels are discrete, like those of an atom. Quantum dots, nanodots and nanoparticles are examples. A silicon nanoparticle about $15\,\mathrm{nm}$ across is one.

@ cue d-classes | Name a nanostructure by counting the directions in which the electron can still move freely. **Two-dimensional** (a nanosheet, thin film or quantum well): confined in one direction, free in two. **One-dimensional** (a nanowire, nanorod or nanobelt): confined in two directions, free in one. **Zero-dimensional** (a quantum dot): confined in all three, free in none. Bulk material is three-dimensional.

For a nanosheet of thickness $t$ confined along $z$ only, the same separation gives a discrete part from the confined direction and a continuous kinetic part from the free directions:

$$E=\frac{h^2n_z^2}{8mt^2}+\frac{\hbar^2\left(k_x^2+k_y^2\right)}{2m}.$$

A nanowire keeps one free kinetic term and two discrete terms. A nanodot keeps no free term, so all of its energies are discrete.

@ cue dotcolour | Because $E\propto1/L^2$, a smaller dot has more widely spaced levels. Light emitted when an electron drops between levels has a larger photon energy, so it is bluer. Quantum dots of one material can glow blue, green, or red by size alone.

#### Density of states

@ cue dos | The **density of states** $D(E)=dN/dE$ is the number of allowed states per unit energy range near energy $E$. It controls how many electrons a structure can hold at each energy, so it shapes optical and electrical behaviour.

**One-dimensional box, derived.** From (3) with width $a$, $E=n^2h^2/8ma^2$, so $n=\dfrac{a}{h}\sqrt{8mE}$. Differentiate with respect to $E$:

$$\begin{gathered}\frac{dn}{dE}=\frac{a}{h}\sqrt{8m}\cdot\frac{1}{2\sqrt E}\\=\frac{a}{h}\sqrt{\frac{2m}{E}}\ \propto\ E^{-1/2}.\end{gathered}$$

So in a long 1D box the number of states per unit energy falls as the energy rises.

@ wide wdos | The four shapes of $D(E)$. Bulk (3D): a smooth rise, $D\propto E^{1/2}$. Thin film (2D): a staircase with a constant step at each new sub-band, $D=\sum_{\varepsilon_i<E}1$. Wire (1D): a sharp peak at each sub-band that falls as $(E-\varepsilon_i)^{-1/2}$. Dot (0D): isolated spikes, $D=\sum_i\delta(E-\varepsilon_i)$, one at each discrete level $\varepsilon_i$.

#### Applications of the Schrödinger equation

The same equation, solved with different potentials, describes many nanoscale systems. Each application names a potential and gives a prediction.

1. Infinite well (particle in a 1D box): quantized energies $E_n=n^2h^2/8mL^2$ and a nonzero zero-point energy.
2. Potential step: partial reflection and transmission, even when $E>V_0$.
3. Finite barrier: tunnelling with $T\approx e^{-2\kappa d}$, the basis of the scanning tunnelling microscope.
4. 3D box: discrete, degenerate levels of a nanodot.
5. 2D and 1D confinement: sub-bands in nanosheets and nanowires.
6. Coulomb potential $V=-Ze^2/(4\pi\varepsilon_0r)$: the hydrogen-atom levels $E_n=-13.6\,Z^2/n^2\,\mathrm{eV}$.
7. Electron and hole bound together: excitons and the size-dependent band gap of quantum dots.

@ point method | To name an application of the Schrödinger equation, state the potential $V$ and the result it predicts. "Particle in a box gives quantized energies $E_n\propto n^2/L^2$" is a complete answer. "Used in nanoscience" is not.

### Practice

1. An electron is confined in a one-dimensional infinite well of width $0.50\,\mathrm{nm}$. Take $h=6.626\times10^{-34}\,\mathrm{J\,s}$, $m=9.11\times10^{-31}\,\mathrm{kg}$ and $1\,\mathrm{eV}=1.602\times10^{-19}\,\mathrm J$. Find $E_1$ and $E_2$ in electronvolts.
2. The width of a one-dimensional infinite well is halved. Use $E_n=n^2h^2/8mL^2$ to find the factor by which each energy level and each level gap changes.
3. For a cubic nanodot of side $L$, list the quantum numbers $(n_x,n_y,n_z)$ of the three lowest energy levels. Give each energy in units of $h^2/8mL^2$ and state its degeneracy.
4. A particle is in a box with sides $L_x=L_y=L$ and $L_z=2L$. Find the two lowest energies in units of $h^2/8mL^2$ and state the quantum numbers of each.
5. Classify each structure as zero-, one-, two- or three-dimensional, and give the number of confined directions: (a) a $5\,\mathrm{nm}$ silicon sphere; (b) a film $20\,\mathrm{nm}$ thick and several millimetres wide; (c) a tube $2\,\mathrm{nm}$ across and $1\,\mu\mathrm m$ long; (d) a $1\,\mathrm{cm}$ copper cube.
6. Define a zero-dimensional nanostructure. Sketch its density of states and explain why it differs from that of a thin film.
7. Show that $\psi=A\sin(2\pi x/L)$ in the well $0<x<L$ is normalized when $A=\sqrt{2/L}$. State which energy level this function describes.
8. Name two applications of the Schrödinger equation. For each, state the potential used and one result it predicts.

## The practical CE amplifier: currents, capacitors, and voltage gain

@ Electronics II: 41, 43, 47, 49, 50, 51, 52, 60

### Reading

@ point prerequisite | A bipolar transistor has an emitter (E), a base (B) and a collector (C). In the active region the base–emitter junction is forward biased and the collector–base junction is reverse biased. The terminal currents obey $I_E=I_B+I_C$. A small base current controls a much larger collector current. A capacitor has reactance $X_C=1/(2\pi fC)$ at frequency $f$, so it is an open circuit to d.c. ($f=0$) and nearly a short to a signal when $C$ is large.

#### The practical single-stage circuit

@ cue d-practical | A **practical single-stage amplifier** adds bias resistors and capacitors around the transistor so that it gives faithful amplification. Its **biasing circuit** is $R_1$, $R_2$ and $R_E$. It sets the operating point. Without it, part of the signal would be cut off in the output.

@ wide wpractical | Identify each part before you study it. $+V_{CC}$ is the d.c. supply on the top rail. $R_1$ and $R_2$ form a voltage divider that sets the base voltage. $R_C$ is the collector load. $R_E$ is the emitter resistor and $C_E$ sits across it. $C_{\rm in}$ brings the signal to the base. $C_C$ passes the output to the load $R_L$ or to the next stage.

@ cue d-cin | The **input capacitor** $C_{\rm in}$ (about $10\,\mu\mathrm F$) couples the signal to the base. It passes the a.c. signal and blocks d.c. Without it, the signal source resistance would appear across $R_2$ and change the bias.

@ cue bypass | The **emitter bypass capacitor** $C_E$ (about $100\,\mu\mathrm F$) is connected in parallel with $R_E$. It gives the amplified a.c. signal a low-reactance path to ground. Without it, the a.c. emitter current would flow through $R_E$, develop a signal voltage there, and reduce the output voltage and the gain.

**How much signal goes round $R_E$.** Suppose $R_E=1000\,\Omega$ and the reactance of $C_E$ at the signal frequency is $X_{C_E}=100\,\Omega$. Treat the two as parallel branches. The current divides in inverse proportion to the opposition of each branch:

$$\frac{i_{C_E}}{i_{R_E}}=\frac{R_E}{X_{C_E}}=\frac{1000}{100}=10.$$

So $10/11$ of the a.c. emitter current flows through $C_E$ and only $1/11$ through $R_E$. The signal voltage across $R_E$ is only $1/11$ of what it would be without $C_E$.

**Choosing $C_E$.** An amplifier handles a range of frequencies. $X_C$ is largest at the lowest frequency $f_{\min}$, so design for that frequency. The rule is that $C_E$ is a good bypass when

$$\begin{gathered}X_{C_E}\le\frac{R_E}{10}\ \text{ at } f_{\min}\\\Longrightarrow\quad C_E\ge\frac{10}{2\pi f_{\min}R_E}.\end{gathered}$$

It is then an even better bypass at every higher frequency, because $X_C\propto1/f$.

@ cue d-grounded | With $C_E$ acting as a short to the signal, the emitter is at **a.c. ground**: it has no signal voltage. The emitter is common to input and output and sits at signal ground, so a common-emitter amplifier is also called a **grounded-emitter** circuit. If $C_E$ is removed, the gain falls sharply.

@ cue coupling-cc | The **coupling capacitor** $C_C$ (about $10\,\mu\mathrm F$) couples one stage to the next. It isolates the d.c. of one stage from the next but passes the a.c. signal. Without it, $R_C$ would appear in parallel with $R_1$ of the next stage and upset that stage's bias.

@ example bypass | An amplifier must work from $100\,\mathrm{Hz}$ upward with $R_E=1.0\,\mathrm{k}\Omega$. The rule needs $X_{C_E}\le100\,\Omega$ at $100\,\mathrm{Hz}$. So $C_E\ge\dfrac{1}{2\pi(100)(100)}=1.6\times10^{-5}\,\mathrm F=16\,\mu\mathrm F$. Choose a standard value above this, such as $22\,\mu\mathrm F$.

#### The currents in the circuit

@ cue dcac | Every current in the amplifier is a d.c. value with a signal riding on it. Use this notation: a capital letter with a capital subscript for the **d.c. (zero-signal) value**, a small letter with a small subscript for the **a.c. (signal) value**, and a small letter with a capital subscript for the **total instantaneous value**.

The three currents are

$$i_B=I_B+i_b,\qquad i_C=I_C+i_c,\qquad i_E=I_E+i_e.$$

In the active region the collector current follows the base current, for both parts:

$$\begin{gathered}I_C=\beta I_B\ \ (\text{zero-signal collector current}),\\i_c=\beta i_b\ \ (\text{signal part}).\end{gathered}$$

Current balance holds for each part separately: $I_E=I_B+I_C$ and $i_e=i_b+i_c$. The base current is small, so $I_E\approx I_C$ and $i_e\approx i_c$.

@ cue d-currentfactor | The **current amplification factor** compares an output current change with an input current change. For a transistor in common emitter, $\beta=\Delta I_C/\Delta I_B$ at constant $V_{CE}$. In common base, $\alpha=\Delta I_C/\Delta I_E$ at constant $V_{CB}$. For a whole amplifier, the **current gain** is $A_i=I_{\rm out}/I_{\rm in}$.

**Link between $\alpha$ and $\beta$.** Start from $\Delta I_E=\Delta I_B+\Delta I_C$ and divide by $\Delta I_C$:

$$\begin{gathered}\frac{1}{\alpha}=\frac{1}{\beta}+1\\\Longrightarrow\quad\beta=\frac{\alpha}{1-\alpha},\qquad\alpha=\frac{\beta}{\beta+1}.\end{gathered}$$

Since $\Delta I_B$ is small, $\alpha$ is just below $1$ and $\beta$ is large.

#### D.C. and a.c. equivalent circuits

@ cue acequiv | Split the analysis in two. For the **d.c. equivalent circuit**, reduce every a.c. source to zero and open every capacitor. For the **a.c. equivalent circuit**, reduce every d.c. source to zero, so $V_{CC}$ becomes a.c. ground, and short every capacitor.

@ wide wacequiv | Apply the a.c. steps to the practical circuit. $R_1$ now runs from the base to a.c. ground, so it is in parallel with $R_2$. $C_E$ shorts $R_E$, so the emitter goes straight to ground. $C_C$ is a short, so $R_L$ is in parallel with $R_C$. The collector sees $R_{AC}=R_C\parallel R_L$.

$$R_{AC}=R_C\parallel R_L=\frac{R_CR_L}{R_C+R_L}.$$

#### Phase reversal, derived

@ cue phase | **Phase reversal** is the $180^\circ$ phase difference between the signal voltage and the output voltage of a common-emitter amplifier. It holds when the output is taken between collector and emitter, as is always done.

Apply Kirchhoff's voltage law to the collector loop. The supply equals the drop across $R_C$ plus the collector–emitter voltage:

$$v_{CE}=V_{CC}-i_CR_C.$$

$V_{CC}$ and $R_C$ are constant. Take the change of each side:

$$\Delta v_{CE}=-R_C\,\Delta i_C.\tag{4}$$

Follow one cycle. In the positive half-cycle of the input, the base–emitter junction is more forward biased, so $i_B$ and then $i_C$ rise. By (4), $v_{CE}$ falls. In the negative half-cycle, $i_C$ falls and $v_{CE}$ rises. The output is therefore a magnified copy of the input turned upside down.

@ wide wphase | Draw the two waves on the same time axis. The input voltage, the base current and the collector current are all in phase. The output voltage $v_{CE}$ reaches its lowest value at the instant the input reaches its highest. Common base and common collector circuits have no phase reversal.

@ point check | The output is in phase with the input if it is taken across $R_C$ instead of from collector to emitter. In every configuration, input current and output current are in phase. Only the CE circuit reverses the voltage.

#### Voltage gain of the CE amplifier, derived

The voltage gain is the ratio of a.c. output voltage to a.c. input voltage, $A_v=v_{\rm out}/v_{\rm in}$. Use the a.c. equivalent circuit.

**Route 1, using the input resistance.** Let $R_{\rm in}$ be the input resistance seen at the base. The signal drives a base current $i_b=v_{\rm in}/R_{\rm in}$. The collector current $i_c=\beta i_b$ flows through $R_{AC}$, so

$$v_{\rm out}=i_cR_{AC}=\beta i_bR_{AC},\qquad v_{\rm in}=i_bR_{\rm in}.$$

$$\begin{gathered}A_v=\frac{v_{\rm out}}{v_{\rm in}}=\beta\,\frac{R_{AC}}{R_{\rm in}}\ \ (\text{loaded}),\\A_{v0}=\beta\,\frac{R_C}{R_{\rm in}}\ \ (\text{unloaded}).\end{gathered}$$

@ cue d-reprime | The **a.c. emitter resistance** $r'_e$ is the dynamic resistance of the base–emitter diode, $r'_e=\Delta V_{BE}/\Delta I_E$. At room temperature, for small signals, $r'_e\approx25\,\mathrm{mV}/I_E$, where $I_E$ is the d.c. emitter current at the Q-point.

**Where $25\,\mathrm{mV}$ comes from.** The diode equation is $I_E=I_R\left(e^{qV_D/kT}-1\right)$. At $T=300\,\mathrm K$, $q/kT=\dfrac{1.6\times10^{-19}}{1.38\times10^{-23}\times300}\approx40\,\mathrm V^{-1}$. Differentiate: $dI_E/dV_D=40I_Re^{40V_D}\approx40I_E$, because $I_R\ll I_E$. So $r'_e=dV_D/dI_E=1/(40I_E)=25\,\mathrm{mV}/I_E$. Ask your teacher whether this step is examinable.

**Route 2, using $r'_e$.** With $C_E$ in place, the emitter is at a.c. ground, so the whole input appears across $r'_e$:

$$v_{\rm in}=i_er'_e,\qquad v_{\rm out}=i_cR_{AC}\approx i_eR_{AC},$$

$$A_v=\frac{R_{AC}}{r'_e}\ \ (\text{loaded}),\qquad A_{v0}=\frac{R_C}{r'_e}\ \ (\text{unloaded}).$$

Both routes agree, because the input resistance looking into the base is about $\beta r'_e$. The output is inverted, so a signed gain carries a minus sign, but the gain is quoted as a magnitude.

@ example wacequiv | A CE stage has $R_C=3\,\mathrm{k}\Omega$, $R_L=6\,\mathrm{k}\Omega$, $\beta=100$ and $I_E=1\,\mathrm{mA}$. First, $R_{AC}=\dfrac{3\times6}{3+6}=2\,\mathrm{k}\Omega$. Route 2: $r'_e=25\,\mathrm{mV}/1\,\mathrm{mA}=25\,\Omega$, so $A_v=2000/25=80$. Route 1 with $R_{\rm in}=\beta r'_e=2.5\,\mathrm{k}\Omega$: $A_v=100\times2/2.5=80$. Without the load, $A_{v0}=3000/25=120$. The load lowers the gain.

### Practice

1. An emitter resistor $R_E=820\,\Omega$ must be bypassed for signals down to $50\,\mathrm{Hz}$. Use the rule $X_{C_E}\le R_E/10$ to find the smallest suitable $C_E$.
2. When the emitter current of a transistor changes by $2.00\,\mathrm{mA}$, the collector current changes by $1.96\,\mathrm{mA}$. Find $\alpha$, the change in base current, and $\beta$.
3. In an amplifier the zero-signal base current is $15\,\mu\mathrm A$ and $\beta=80$. A signal adds a base current of $5\,\mu\mathrm A$ peak. Write the total base and collector currents at the positive peak and at the negative peak. Find the approximate total emitter current at the positive peak.
4. A CE stage has its emitter resistor bypassed by a large capacitor. Name the terminal that is at a.c. ground, explain how the capacitor makes it so, and give the other name of this circuit. State what happens to the gain if the capacitor is removed.
5. A CE stage has $V_{CC}=12\,\mathrm V$, $R_C=3\,\mathrm{k}\Omega$, and a zero-signal collector current of $2\,\mathrm{mA}$. A signal raises the collector current to $2.5\,\mathrm{mA}$ and then lowers it to $1.5\,\mathrm{mA}$. Find $v_{CE}$ at rest and at both peaks. State the phase relation between input and output.
6. A CE amplifier has $R_C=4\,\mathrm{k}\Omega$, a load of $4\,\mathrm{k}\Omega$, $\beta=50$, and input resistance $1.25\,\mathrm{k}\Omega$. Find the effective a.c. collector resistance, the loaded voltage gain, and the unloaded voltage gain.
7. A CE amplifier with a bypassed emitter resistor has $I_E=2\,\mathrm{mA}$, $R_C=2.2\,\mathrm{k}\Omega$ and $R_L=10\,\mathrm{k}\Omega$. Find $r'_e$, $R_{AC}$ and the voltage gain.
8. A voltage-divider CE stage contains $R_1$, $R_2$, $R_C$, $R_E$, $C_{\rm in}$, $C_C$, $C_E$ and a load $R_L$. State what each capacitor and the supply become in the d.c. equivalent circuit and in the a.c. equivalent circuit. Name the two resistor combinations that appear in parallel in the a.c. circuit.

## Load lines, the operating point, and the transistor’s advantages

@ Electronics II: 34, 38, 39, 42, 55, 57, 58

### Reading

#### Why transistors replaced vacuum tubes

@ cue tube | Before transistors, amplifiers used vacuum tubes (valves). A tube needs a heated filament to release electrons. The **advantages of transistors** over tubes follow from having no filament and being a small solid crystal.

1. No heater, so no warm-up time and no filament power. The transistor works as soon as it is switched on.
2. Very small size and low weight, so circuits can be compact and portable.
3. Low operating voltages, so small batteries are enough.
4. Low power loss and high efficiency.
5. Rugged: a solid crystal survives shock and vibration that would break a glass tube.
6. Very long life, because nothing burns out.

#### The d.c. load line, derived

@ point prerequisite | Kirchhoff's voltage law: around any closed loop, the drops add up to the supply. Ohm's law: a resistor $R$ carrying current $I$ drops $IR$. With negligible leakage, $I_C=\beta I_B$ in the active region and $I_E\approx I_C$.

For a circuit with only a collector resistor $R_C$, apply KVL to the collector loop:

$$V_{CC}=I_CR_C+V_{CE}\quad\Longrightarrow\quad V_{CE}=V_{CC}-I_CR_C.\tag{1}$$

@ cue dcload | The **d.c. load line** is the straight-line graph of (1) on the $I_C$–$V_{CE}$ axes. It shows every combination of $I_C$ and $V_{CE}$ that the supply and the resistor allow. Find its ends by setting one variable to zero at a time.

**Cut-off end.** Put $I_C=0$ in (1): $V_{CE}=V_{CC}$. Point $(V_{CC},0)$.

**Saturation end.** Put $V_{CE}=0$: $I_C=V_{CC}/R_C$. Point $(0,V_{CC}/R_C)$.

The slope is $-1/R_C$. If the circuit also has an emitter resistor $R_E$, the loop also drops $I_ER_E\approx I_CR_E$, so replace $R_C$ by $R_C+R_E$ in all three results.

@ cue qpoint | The **operating point** (Q-point, quiescent point) is the pair of zero-signal values $(V_{CEQ},I_{CQ})$. It lies where the d.c. load line crosses the output characteristic for the zero-signal base current. A **zero-signal collector current** $I_{CQ}$ is the collector current with no signal applied. Once it is known, (1) gives $V_{CEQ}=V_{CC}-I_{CQ}R_C$.

**Why the position of Q matters.** The signal moves the operating point up and down the load line around Q. If Q is near saturation, a large signal drives the transistor into saturation on one half-cycle and the output is clipped. If Q is near cut-off, the other half-cycle is clipped. A Q-point near the middle of the line gives the largest undistorted output.

@ example dcline | Take $V_{CC}=15\,\mathrm V$ and $R_C=3\,\mathrm{k}\Omega$ with no emitter resistor. The ends of the d.c. load line are $(15\,\mathrm V,0)$ and $(0,15/3=5\,\mathrm{mA})$. With $I_{CQ}=2\,\mathrm{mA}$, $V_{CEQ}=15-2\times3=9\,\mathrm V$. The operating point is $(9\,\mathrm V,2\,\mathrm{mA})$.

#### Potential-divider bias with a given $V_{BE}$

@ wide wdivider | In potential-divider bias, $R_1$ runs from $+V_{CC}$ to the base and $R_2$ from the base to ground. $R_E$ is in the emitter lead. When the base current is small compared with the divider current, the divider sets the base voltage.

**Base voltage.** The same current flows through $R_1$ and $R_2$ in series, so the voltage across $R_2$ is

$$V_2=V_{CC}\,\frac{R_2}{R_1+R_2}.$$

**Emitter voltage and current.** KVL from base to ground: $V_2=V_{BE}+I_ER_E$. So

$$I_C\approx I_E=\frac{V_2-V_{BE}}{R_E}.$$

Use the $V_{BE}$ given in the question. It is about $0.7\,\mathrm V$ for silicon and about $0.3\,\mathrm V$ for germanium. A larger $V_{BE}$ leaves less voltage across $R_E$, so the collector current is smaller.

@ point method | For a Q-point: find $I_C$ first (from $\beta I_B$, or from the divider and $R_E$, or as given). Then put it in the KVL equation of the collector loop to get $V_{CE}$. Keep milliamperes with kilohms, so their product is in volts.

#### The a.c. load line, derived

@ cue acload | The **a.c. load line** shows how $i_C$ and $v_{CE}$ move when a signal is present. For the signal, $C_E$ shorts $R_E$ and $C_C$ connects $R_L$ in parallel with $R_C$. The a.c. collector resistance is $R_{AC}=R_C\parallel R_L$, which is smaller than $R_C$. The line passes through Q with slope $-1/R_{AC}$, so it is steeper than the d.c. line.

**Set up.** Measure the signal from Q. The signal parts are $v_{ce}=v_{CE}-V_{CEQ}$ and $i_c=i_C-I_{CQ}$. For the signal, the collector sees only $R_{AC}$, so

$$\begin{gathered}v_{ce}=-i_cR_{AC}\\\Longrightarrow\quad v_{CE}-V_{CEQ}=-(i_C-I_{CQ})R_{AC}.\end{gathered}\tag{2}$$

**Voltage end.** Put $i_C=0$ in (2):

$$v_{CE}=V_{CEQ}+I_{CQ}R_{AC}.$$

**Current end.** Put $v_{CE}=0$ in (2):

$$i_C=I_{CQ}+\frac{V_{CEQ}}{R_{AC}}.$$

@ wide wloadlines | Both lines pass through the same Q-point. The d.c. line runs from $V_{CC}$ on the voltage axis to $V_{CC}/(R_C+R_E)$ on the current axis. The a.c. line is steeper. It meets the voltage axis closer to the origin, at $V_{CEQ}+I_{CQ}R_{AC}$, and the current axis higher, at $I_{CQ}+V_{CEQ}/R_{AC}$.

**Maximum symmetrical swing.** From Q the output voltage can fall by $V_{CEQ}$ before it reaches zero. It can rise by $I_{CQ}R_{AC}$ before the current reaches zero. The largest undistorted peak swing is the smaller of these two. For the largest possible symmetrical swing, place Q at the middle of the a.c. load line, where $V_{CEQ}=I_{CQ}R_{AC}$.

@ point check | Use $R_C+R_E$ for the d.c. line and $R_C\parallel R_L$ for the a.c. line when $R_E$ is bypassed. The a.c. line is never drawn from $V_{CC}$. It always passes through Q.

@ example wloadlines | A stage has $V_{CC}=15\,\mathrm V$, $R_C=3\,\mathrm{k}\Omega$, $R_E=1\,\mathrm{k}\Omega$ (bypassed), $R_L=6\,\mathrm{k}\Omega$ and $I_{CQ}=1.5\,\mathrm{mA}$. D.c. line ends: $15\,\mathrm V$ and $15/4=3.75\,\mathrm{mA}$. Q: $V_{CEQ}=15-1.5\times4=9\,\mathrm V$. A.c.: $R_{AC}=3\parallel6=2\,\mathrm{k}\Omega$. Ends: $9+1.5\times2=12\,\mathrm V$ and $1.5+9/2=6\,\mathrm{mA}$. Largest symmetrical peak swing: the smaller of $9\,\mathrm V$ and $3\,\mathrm V$, that is $3\,\mathrm V$.

### Practice

1. Give four advantages of a transistor over a vacuum tube. For each, state the physical feature of the transistor that gives the advantage.
2. A transistor uses potential-divider bias with $R_1=39\,\mathrm{k}\Omega$, $R_2=8.2\,\mathrm{k}\Omega$, $R_E=1.5\,\mathrm{k}\Omega$ and $V_{CC}=15\,\mathrm V$. Neglect the base current. Find $I_C$ when $V_{BE}=0.7\,\mathrm V$ and when $V_{BE}=0.3\,\mathrm V$.
3. In a transistor circuit with no emitter resistor, the collector load is $3\,\mathrm{k}\Omega$ and the zero-signal collector current is $1.5\,\mathrm{mA}$. Find the operating point when $V_{CC}=9\,\mathrm V$. Then find it again when the collector load is changed to $4\,\mathrm{k}\Omega$ with the same current.
4. A transistor has $V_{CC}=18\,\mathrm V$ and $R_C=4.5\,\mathrm{k}\Omega$ with no emitter resistor. Find the two ends and the slope of the d.c. load line. For a zero-signal base current of $25\,\mu\mathrm A$ and $\beta=80$, find the operating point.
5. On a $12\,\mathrm V$ d.c. load line, the operating point is at $V_{CEQ}=1\,\mathrm V$. Explain which half-cycle of a large output swing is clipped first, and why. State where the operating point should be placed.
6. A stage has $V_{CEQ}=6\,\mathrm V$, $I_{CQ}=2\,\mathrm{mA}$, $R_C=3\,\mathrm{k}\Omega$ and $R_L=3\,\mathrm{k}\Omega$, with $R_E$ bypassed. Find $R_{AC}$, both ends of the a.c. load line, and the largest symmetrical peak output swing.
7. A stage has $V_{CC}=12\,\mathrm V$, $R_C=2\,\mathrm{k}\Omega$, $R_E=1\,\mathrm{k}\Omega$ (bypassed), $R_L=2\,\mathrm{k}\Omega$ and $I_{CQ}=2\,\mathrm{mA}$. Find the ends of the d.c. and a.c. load lines and compare their slopes.

## Decibels: bel power gain and the 1 dB step

@ Electronics II: 31, 33, 40, 54, 59

### Reading

@ cue d-ordinary | A gain written as a plain ratio, such as $P_{\rm out}/P_{\rm in}=100$, is the **ordinary gain**. Large ratios are awkward to multiply and to compare, so gains are often given on a logarithmic scale.

@ cue d-bel | The **bel power gain** is the common logarithm (base 10) of the power ratio: $G=\log_{10}(P_{\rm out}/P_{\rm in})$ bel. The **decibel** (dB) is one tenth of a bel, so $1\,\mathrm{bel}=10\,\mathrm{dB}$ and the power gain in decibels is $10\log_{10}(P_{\rm out}/P_{\rm in})$.

$$G_{\rm bel}=\log_{10}\frac{P_{\rm out}}{P_{\rm in}},\qquad G_{\rm dB}=10\log_{10}\frac{P_{\rm out}}{P_{\rm in}}.$$

If $P_{\rm out}>P_{\rm in}$, the dB gain is positive. If $P_{\rm out}<P_{\rm in}$, it is negative, which means a loss. If they are equal, the gain is $0\,\mathrm{dB}$, because $\log_{10}1=0$.

**Voltage and current gain in decibels, derived.** Let the two powers be developed in equal resistances $R$. Then $P_{\rm in}=V_{\rm in}^2/R$ and $P_{\rm out}=V_{\rm out}^2/R$:

$$\begin{gathered}10\log_{10}\frac{V_{\rm out}^2/R}{V_{\rm in}^2/R}=10\log_{10}\left(\frac{V_{\rm out}}{V_{\rm in}}\right)^2\\=20\log_{10}\frac{V_{\rm out}}{V_{\rm in}}.\end{gathered}$$

With $P=I^2R$ the same steps give $20\log_{10}(I_{\rm out}/I_{\rm in})$ for current.

@ wide wdblog | The bars on the left double each time. The steps on the right are equal. Each doubling of power adds the same $3\,\mathrm{dB}$, so a multiplying scale becomes an adding scale.

**Why decibels are used.** The ear responds to the logarithm of sound intensity, so a dB scale matches what we hear. For a cascade, the logarithm turns the product of stage gains into a sum:

$$\begin{gathered}20\log_{10}\left(\frac{V_2}{V_1}\cdot\frac{V_3}{V_2}\right)\\=20\log_{10}\frac{V_2}{V_1}+20\log_{10}\frac{V_3}{V_2}.\end{gathered}$$

The overall dB gain is the sum of the stage dB gains.

**Useful rules.** $10\log_{10}10=10$ and $10\log_{10}2=3.01$. So multiplying the power gain by $10$ adds $10\,\mathrm{dB}$, and doubling it adds $3\,\mathrm{dB}$. For voltage gain, $20\log_{10}10=20$ and $20\log_{10}2=6.02$. So multiplying the voltage gain by $10$ adds $20\,\mathrm{dB}$, and doubling it adds $6\,\mathrm{dB}$.

**From decibels back to a ratio.** Undo the logarithm:

$$\frac{P_{\rm out}}{P_{\rm in}}=10^{\,G_{\rm dB}/10},\qquad\frac{V_{\rm out}}{V_{\rm in}}=10^{\,G_{\rm dB}/20}.$$

#### What a 1 dB change means, derived

@ cue d-onedb | A change of level of $1\,\mathrm{dB}$ is a fixed percentage change, whatever the starting level. Find it by undoing the logarithm with $G_{\rm dB}=1$.

**For power.** $10\log_{10}(P_2/P_1)=1$, so $P_2/P_1=10^{0.1}=1.259$. The power changes by about $26\%$.

**For voltage or current.** $20\log_{10}(V_2/V_1)=1$, so $V_2/V_1=10^{0.05}=1.122$. The voltage or current changes by about $12\%$.

The two results are consistent: power goes as voltage squared, and $1.122^2=1.259$.

@ point method | To convert a gain to decibels, decide first whether it is a power ratio (use $10\log_{10}$) or a voltage or current ratio (use $20\log_{10}$). Take the logarithm of the plain number, not of a value already in dB.

@ example wdblog | A voltage gain of $50$ is $20\log_{10}50=20\times1.699=33.98\,\mathrm{dB}$. A power gain of $1000$ is $10\log_{10}1000=30\,\mathrm{dB}=3\,\mathrm{bel}$. A power gain of $46\,\mathrm{dB}$ is $4.6\,\mathrm{bel}$, so the ratio is $10^{4.6}\approx39\,800$.

### Practice

1. A voltage level rises by $2\,\mathrm{dB}$. Find the ratio of the new voltage to the old one and the percentage increase. Repeat for a rise of $1\,\mathrm{dB}$.
2. An amplifier delivers $2.0\,\mathrm W$ for an input of $5.0\,\mathrm{mW}$. Find its power gain in bels and in decibels.
3. Find the gain in decibels for (i) a voltage gain of $75$ and (ii) a power gain of $500$.
4. Show that a $1\,\mathrm{dB}$ increase in power level is an increase of about $26\%$. Find the percentage increase in power for a $3\,\mathrm{dB}$ increase.
5. Two cascaded stages have voltage gains of $20$ and $40$. Find the overall gain in decibels in two ways: from the product of the gains, and by adding the stage gains in decibels.

## Multistage amplifiers, coupling, and frequency response

@ Electronics II: 35, 37, 44, 53

### Reading

#### Gain and the multistage amplifier

@ cue d-gains | The **gain** of an amplifier is the ratio of its output to its input. **Voltage gain** $A_v=V_{\rm out}/V_{\rm in}$, **current gain** $A_i=I_{\rm out}/I_{\rm in}$, and **power gain** $A_p=P_{\rm out}/P_{\rm in}$. Use r.m.s. values. Since $P=VI$ at each port, $A_p=A_vA_i$.

@ cue d-multistage | A **multistage transistor amplifier** contains more than one stage of amplification. The stages are connected in **cascade**: the output of the first stage feeds the input of the second, and so on. One stage cannot usually give enough gain, for example to raise a microphone signal of milliwatts to the watts a loudspeaker needs.

@ wide wcascade3 | Follow the signal through three stages with voltage gains $G_1$, $G_2$ and $G_3$. The input $V_S$ becomes $G_1V_S$, then $G_1G_2V_S$, then $G_1G_2G_3V_S$.

**Total gain, derived.** The output of the third stage is $G_1G_2G_3V_S$, so

$$G=\frac{G_1G_2G_3V_S}{V_S}=G_1\times G_2\times G_3.$$

The total gain is the product of the stage gains, not the sum. This assumes zero source resistance, no load on the last stage, and no loading of one stage by the input impedance of the next. In a real amplifier these effects make the total gain somewhat smaller than $G_1G_2G_3$.

#### Coupling devices

@ cue d-couplingdevice | A **coupling device** joins one stage to the next. It has two jobs: it transfers the a.c. output of one stage to the input of the next, and it isolates the d.c. conditions of one stage from the next. The multistage amplifier is named after its coupling.

@ cue rccouple | In **RC (capacitor) coupling**, a capacitor joins the stages, with resistors setting each stage's bias. The capacitor blocks d.c. and passes the signal, so each stage keeps its own bias. It is simple and cheap. At low frequencies its reactance $1/(2\pi fC)$ is large, so part of the signal is lost across it.

@ cue xfcouple | In **transformer coupling**, the primary winding carries the output of one stage and the secondary feeds the next. A transformer blocks d.c. and transfers a.c. It permits **impedance matching** for maximum power transfer. Transformers are costly and bulky and have losses.

**Impedance matching, derived.** Let the turns ratio be $n=N_P/N_S$. An ideal transformer gives $V_P=nV_S$ and, because power in equals power out, $I_P=I_S/n$. The second stage loads the secondary with $Z_L=V_S/I_S$. The impedance seen at the primary is

$$Z_P=\frac{V_P}{I_P}=\frac{nV_S}{I_S/n}=n^2\,\frac{V_S}{I_S}=n^2Z_L.$$

Choose $n$ so that $Z_P$ equals the output impedance of the first stage. Then the first stage delivers the most power to the second.

@ cue directcouple | In **direct coupling**, the output of one stage is wired straight to the input of the next. There are no coupling losses at low or high frequencies, so it can amplify extremely low frequencies and even d.c. The input impedance of the second stage affects the gain and the Q-point of the first stage, and a drift in one stage's d.c. level passes to the next.

**Comparison of the three types of coupling.**

- Frequency response: RC is excellent in the audio range; transformer is poor; direct is best.
- Cost: RC less; transformer more; direct least.
- Space and weight: RC less; transformer more; direct least.
- Impedance matching: RC not good; transformer excellent; direct good.
- Use: RC for voltage amplification; transformer for power amplification; direct for amplifying extremely low frequencies.

#### Frequency response and bandwidth

@ cue response | The **frequency response** of an amplifier is the curve of its voltage gain (or power gain) against signal frequency. It shows how the gain responds to changes in frequency. Gain varies with frequency because the reactances of the capacitors in the circuit change with frequency.

@ wide wresponse | Read the curve in three regions. At low frequency the gain falls, because the coupling and bypass capacitors have large reactance. In the midband the gain is nearly constant at its maximum. At high frequency the gain falls again, because small junction and stray capacitances have small reactance and divert the signal. The dashed line is at $0.707$ of the maximum.

@ cue d-bandwidth | The **bandwidth** is the range of frequencies over which the voltage gain is equal to or greater than $70.7\%$ of the maximum gain. The two limits are the **lower cut-off frequency** $f_1$ and the **upper cut-off frequency** $f_2$, and $BW=f_2-f_1$.

**Why $70.7\%$ is the "3 dB" and "half-power" point.** At a cut-off, $A_v=A_{\max}/\sqrt2=0.707A_{\max}$. The fall in decibels is

$$20\log_{10}\frac{A_{\max}}{0.707A_{\max}}=20\log_{10}\sqrt2=3.01\,\mathrm{dB}.$$

Power goes as voltage squared, so the power at a cut-off is $(0.707)^2=0.5$ of the midband power. The cut-offs are therefore also called the $3\,\mathrm{dB}$ frequencies or the half-power frequencies.

The decibel gain of an amplifier is $10\log_{10}(P_{\rm out}/P_{\rm in})$ for power, or $20\log_{10}(V_{\rm out}/V_{\rm in})$ for voltage across equal resistances. The centre frequency $f_0$, where the gain is greatest, is the geometric mean of the cut-offs, $f_0=\sqrt{f_1f_2}$. For distortionless amplification, the signal frequencies must lie inside the bandwidth.

@ example wresponse | An amplifier has a maximum voltage gain of $200$. The gain falls to $0.707\times200=141.4$ at $30\,\mathrm{Hz}$ and at $18\,\mathrm{kHz}$. So $f_1=30\,\mathrm{Hz}$, $f_2=18\,\mathrm{kHz}$ and $BW=18\,000-30=17\,970\,\mathrm{Hz}$. The centre frequency is $f_0=\sqrt{30\times18\,000}\approx735\,\mathrm{Hz}$.

### Practice

1. Compare RC coupling, transformer coupling and direct coupling for frequency response, cost, impedance matching and typical use.
2. A step-down transformer with turns ratio $N_P/N_S=5$ couples one stage to a next stage whose input impedance is $400\,\Omega$. Find the impedance seen at the primary. What first-stage output impedance would this match?
3. An amplifier has a maximum voltage gain of $500$ at $1\,\mathrm{kHz}$. The gain falls to $353.5$ at $40\,\mathrm{Hz}$ and at $25\,\mathrm{kHz}$. Find the cut-off frequencies, the bandwidth, the fall in gain in decibels at each cut-off, the fraction of midband power delivered there, and the centre frequency.
4. A three-stage amplifier has stage voltage gains of $10$, $20$ and $15$. Find the overall voltage gain as a number and in decibels. Give two reasons why a real cascade has a smaller gain. State the kind of amplification for which RC coupling is used.

## Feedback circuits and the advantages of negative voltage feedback

@ Electronics II: 32, 45, 48

### Reading

@ cue d-feedback | **Feedback** is the process of injecting a fraction of the output energy of a device back to its input. In **positive feedback** the returned voltage is in phase with the input and aids it. Positive feedback raises the gain but causes distortion and instability, so it is used in oscillators. In **negative feedback** the returned voltage is out of phase with the input and opposes it.

@ cue fbdivider | A **feedback circuit** returns a fraction of the output voltage to the input of the amplifier. In a negative voltage feedback amplifier it is usually a potential divider of two resistors, $R_2$ on top and $R_1$ at the bottom, connected across the output. The voltage across $R_1$ is fed back in series with the input.

@ wide wfbdivider | Trace the loop. The output $v_0$ is applied across the divider. The voltage $v_f$ across $R_1$ is a fixed fraction of $v_0$. It is applied in series with the signal $v_s$ but opposes it, so the amplifier input is $v_s-v_f$.

**Feedback fraction, derived.** The same current flows through $R_2$ and $R_1$ in series, so

$$v_f=\frac{R_1}{R_1+R_2}\,v_0\quad\Longrightarrow\quad m_v=\frac{v_f}{v_0}=\frac{R_1}{R_1+R_2}.$$

The feedback fraction $m_v$ lies between $0$ and $1$. A resistive divider gives no phase shift.

**Closed-loop gain, derived.** Let $A_v$ be the gain without feedback (the open-loop gain). The amplifier input is $v_i=v_s-m_vv_0$, and $v_0=A_vv_i$:

$$v_0=A_v(v_s-m_vv_0)\quad\Longrightarrow\quad v_0(1+A_vm_v)=A_vv_s,$$

$$A_{vf}=\frac{v_0}{v_s}=\frac{A_v}{1+A_vm_v}.$$

@ cue d-fbfactor | The quantity $1+A_vm_v$ is the **feedback factor**. Negative voltage feedback divides the voltage gain by this factor. It also sets how much the input impedance, output impedance and frequency response change. The gain with feedback, $A_{vf}$, is the **closed-loop gain**.

When $A_vm_v\gg1$, the $1$ in the denominator can be neglected:

$$A_{vf}\approx\frac{A_v}{A_vm_v}=\frac{1}{m_v}=\frac{R_1+R_2}{R_1}.$$

The gain then depends only on two resistors.

#### Advantages of negative voltage feedback

1. **Gain stability.** Because $A_{vf}\approx1/m_v$, the gain is almost independent of transistor parameters, temperature and supply voltage. With $m_v=0.01$, an open-loop gain of $100\,000$ gives $A_{vf}=99.9$. If $A_v$ changes by $\pm50\%$, $A_{vf}$ stays between $99.8$ and $99.93$.
2. **Less non-linear distortion.** Distortion $D$ without feedback becomes $D_{vf}=D/(1+A_vm_v)$.
3. **Better frequency response.** The lower cut-off falls and the upper cut-off rises by the feedback factor: $f_{1f}=f_1/(1+A_vm_v)$, $f_{2f}=f_2(1+A_vm_v)$. The bandwidth increases by about the same factor.
4. **Circuit stability.** If the output rises for any reason, the fed-back voltage rises too and opposes the rise.
5. **Higher input impedance and lower output impedance.** $Z_{\rm in(f)}=Z_{\rm in}(1+A_vm_v)$ and $Z_{\rm out(f)}=Z_{\rm out}/(1+A_vm_v)$. This helps impedance matching.

The price is a lower voltage gain. Current gain is unaffected, so power gain also falls.

@ wide wbwfeedback | The tall, narrow curve is the response without feedback. The lower, wider curve is the response with negative feedback. Its maximum is smaller by $1+A_vm_v$, and its cut-offs lie further apart.

**Input impedance, derived.** Let $i_1$ be the input current and $Z_{\rm in}=v_i/i_1$ without feedback. With feedback the source must supply $v_s=v_i+m_vv_0=v_i+m_vA_vv_i=v_i(1+A_vm_v)$ for the same $i_1$. So

$$Z_{\rm in(f)}=\frac{v_s}{i_1}=\frac{v_i(1+A_vm_v)}{i_1}=Z_{\rm in}(1+A_vm_v).$$

@ point check | Some papers state only the open-loop gain and ask for the gain with negative feedback. Then you cannot find a number without a feedback fraction. Write $A_{vf}=A_v/(1+A_vm_v)$, state the value of $m_v$ that you assume, and say that it is an assumption.

@ example wfbdivider | An amplifier has $A_v=2000$, with $R_2=49\,\mathrm{k}\Omega$ and $R_1=1\,\mathrm{k}\Omega$. Then $m_v=1/50=0.02$ and the feedback factor is $1+2000\times0.02=41$. So $A_{vf}=2000/41=48.8$, close to $1/m_v=50$. An upper cut-off of $20\,\mathrm{kHz}$ becomes $20\times41=820\,\mathrm{kHz}$.

### Practice

1. A feedback circuit has $R_2=99\,\mathrm{k}\Omega$ on top and $R_1=1\,\mathrm{k}\Omega$ at the bottom. Find $m_v$. Find the closed-loop gain for an open-loop gain of $20\,000$, and compare it with $1/m_v$.
2. Without feedback, an amplifier has $A_v=1000$, $10\%$ distortion, $f_1=50\,\mathrm{Hz}$, $f_2=20\,\mathrm{kHz}$, $Z_{\rm in}=2\,\mathrm{k}\Omega$ and $Z_{\rm out}=10\,\mathrm{k}\Omega$. Negative feedback with $m_v=0.009$ is added. Find each new value.
3. An amplifier with open-loop gain $5000$ has negative feedback with $m_v=0.02$. Find the closed-loop gain. The open-loop gain then falls by $20\%$. Find the new closed-loop gain and its percentage change.

## Oscillator essentials and the Hartley oscillator

@ Electronics II: 36, 46, 56

### Reading

@ cue d-osc | An **oscillator** is a circuit that converts d.c. power from the supply into a.c. power of a chosen frequency, with no input signal. It is an amplifier with positive feedback. Once the oscillations start, no external signal source is needed.

#### The tank circuit

@ cue tank | A **tank circuit** (oscillatory circuit) is an inductor $L$ and a capacitor $C$ in parallel. A charged capacitor discharges through the inductor. The inductor's magnetic field then recharges the capacitor the other way. Energy swings between the electric field of $C$ and the magnetic field of $L$.

@ wide wtank | Left: the tank circuit. Right: its voltage. In a real tank the resistance of the coil turns some energy into heat on each swing, so the amplitude decays. These are damped oscillations.

**Frequency of the tank, derived.** The swing settles at the frequency where the inductive and capacitive reactances are equal:

$$\begin{gathered}2\pi fL=\frac{1}{2\pi fC}\quad\Longrightarrow\quad f^2=\frac{1}{4\pi^2LC}\\\Longrightarrow\quad f=\frac{1}{2\pi\sqrt{LC}}.\end{gathered}$$

@ cue d-sustained | To get **sustained (undamped) oscillations**, energy must be added in the right phase on every cycle to replace the energy lost. A transistor amplifier with positive feedback does this.

#### Essential parts of a transistor oscillator

@ cue oscblocks | A transistor oscillator has three **essential parts**. (i) A **frequency-determining circuit**: an LC tank in radio-frequency oscillators or an RC network in audio oscillators. (ii) A **transistor amplifier**: it takes d.c. power from the supply, amplifies the oscillations, and returns energy to the tank to meet its losses. (iii) A **feedback circuit**: it returns part of the output to the input in phase with the oscillations, so the feedback is positive.

**The condition for sustained oscillation.** With positive feedback the closed-loop gain is $A_v/(1-A_vm_v)$. An output with no input needs the denominator to be zero:

$$A_vm_v=1,$$

with a total phase shift of $0^\circ$ or $360^\circ$ round the loop. This is the Barkhausen condition. A practical circuit needs $A_vm_v$ slightly greater than $1$ to cover losses and to start. A small trigger, such as the switch-on surge of the supply, starts the oscillation, and it then grows until it settles.

@ point check | In an LC oscillator the tank produces $180^\circ$ of phase shift and the common-emitter amplifier produces another $180^\circ$. The total, $360^\circ$, makes the feedback positive.

#### The Hartley oscillator

@ cue hartley | The **Hartley oscillator** uses a tank of two inductors $L_1$ and $L_2$ in series across one capacitor $C$. The junction between the coils is tapped. It is like the Colpitts oscillator, but with the tap between two coils instead of between two capacitors.

@ wide whartley | Locate the parts. The two coils are wound in series on one former, with a tap between them. The capacitor $C$ is across both coils. The output of the amplifier appears across $L_1$. The voltage across $L_2$ is fed back to the transistor. An RF choke lets d.c. reach the collector but blocks the oscillation from the supply.

**Circuit operation.** When the circuit is switched on, the capacitor charges. It then discharges through $L_1$ and $L_2$ and sets up oscillations at the tank frequency. The tap is the reference point, so the two ends of the coil pair swing in opposite directions. The voltage across $L_2$ is therefore $180^\circ$ out of phase with the voltage across $L_1$. The transistor adds another $180^\circ$. The feedback is in phase, and the oscillations continue undamped.

**Total inductance, derived.** The same current $i$ flows through both coils. Each coil has its own self-induced voltage and also a voltage induced by the other coil through their mutual inductance $M$. With the windings aiding,

$$\begin{gathered}v=\left(L_1\frac{di}{dt}+M\frac{di}{dt}\right)+\left(L_2\frac{di}{dt}+M\frac{di}{dt}\right)\\=(L_1+L_2+2M)\frac{di}{dt}.\end{gathered}$$

So $L_T=L_1+L_2+2M$, and the frequency is

$$f=\frac{1}{2\pi\sqrt{L_TC}},\qquad L_T=L_1+L_2+2M.$$

**Feedback fraction, derived.** The same current flows in both coils, and inductive reactance is proportional to inductance, so

$$m_v=\frac{V_f}{V_{\rm out}}=\frac{X_{L_2}}{X_{L_1}}=\frac{2\pi fL_2}{2\pi fL_1}=\frac{L_2}{L_1}.$$

For oscillation $A_vm_v=1$, so the amplifier needs a gain of at least

$$A_v=\frac{1}{m_v}=\frac{L_1}{L_2}.$$

@ example whartley | A Hartley tank has $L_1=400\,\mu\mathrm H$, $L_2=50\,\mu\mathrm H$, $M=10\,\mu\mathrm H$ and $C=100\,\mathrm{pF}$. Then $L_T=400+50+20=470\,\mu\mathrm H$. $L_TC=(470\times10^{-6})(100\times10^{-12})=4.7\times10^{-14}\,\mathrm s^2$, and $\sqrt{L_TC}=2.17\times10^{-7}\,\mathrm s$. So $f=1/(2\pi\times2.17\times10^{-7})\approx734\,\mathrm{kHz}$. The feedback fraction is $m_v=50/400=0.125$, and the amplifier needs $A_v\ge8$.

### Practice

1. A Hartley oscillator has $L_1=1.5\,\mathrm{mH}$, $L_2=0.3\,\mathrm{mH}$, mutual inductance $M=0.1\,\mathrm{mH}$ and $C=2\,\mathrm{nF}$. Find the frequency of oscillation, the feedback fraction and the minimum voltage gain needed.
2. Name the three essential parts of a transistor oscillator and state the job of each. Explain why the product $A_vm_v$ is made slightly greater than $1$ when the circuit is switched on.
3. A Hartley oscillator uses $C=1\,\mathrm{nF}$ and must give $500\,\mathrm{kHz}$ with $m_v=0.25$. Neglect the mutual inductance. Find $L_1$ and $L_2$, and explain how the circuit keeps its oscillations going.

## Systems, walls, and macroscopic coordinates

@ Thermodynamics: 34, 35, 43, 51, 53, 54, 58

### Reading

#### System, surroundings, and boundary

@ cue d-system | A **thermodynamic system** is whatever part of the Universe we select for study, such as a gas in a cylinder. Everything near it that can affect it is the **surroundings**. The **boundary** separates the two. It can be real or imaginary, and fixed or movable.

@ cue opensys | Classify a system by what can cross its boundary. An **open system** exchanges both matter and energy with its surroundings. A **closed system** exchanges energy (heat and work) but not matter. An **isolated system** exchanges neither matter nor energy.

@ wide wopensys | Three pans of hot water. The open pan loses steam and heat, so it is open. The pan with a clamped lid keeps its water but can still gain or lose heat, so it is closed. The sealed vacuum flask lets nothing in or out, so it is close to an isolated system.

#### Adiabatic and diathermic walls

@ cue walls | An **adiabatic wall** (adiathermal wall) lets no heat pass. It is a perfect thermal insulator, like a thick layer of foam. A **diathermic wall** lets heat pass freely, like a thin copper sheet. Two systems separated by a diathermic wall are in **thermal contact**.

Separate two gases by an adiabatic wall and each keeps its own temperature, however long you wait. Each can be changed only by work, for example by a moving piston. Separate them by a diathermic wall and heat flows from the hotter gas to the colder one until both reach the same temperature. A system enclosed entirely by adiabatic walls is thermally isolated.

#### Macroscopic coordinates and the thermodynamic limit

@ cue d-macro | A **macroscopic coordinate** is a large-scale quantity that describes the state of a system, such as pressure $p$, volume $V$, temperature $T$ or the amount of substance $n$. Macroscopic coordinates have four general characteristics. (1) They involve no special assumption about the structure of matter. (2) Only a few are needed. (3) They are suggested more or less directly by our senses. (4) In general they can be measured directly.

A microscopic description, in contrast, needs the position and velocity of every molecule, about $10^{23}$ numbers or more. In equilibrium, the macroscopic coordinates have fixed, definite values that do not depend on how the state was reached. They are functions of state.

@ cue d-extensive | **Extensive** variables scale with the size of the system, such as $V$ and the internal energy $U$. **Intensive** variables do not, such as $p$ and $T$. Cut a box of gas in half with an imaginary plane. Each half has $V/2$ and $U/2$, but the same $p$ and $T$ as the whole.

@ cue rain | The **thermodynamic limit** lets the number of particles $N$ become very large at a fixed density. Pressure comes from molecules hitting a wall, like raindrops on a roof. A tiny roof feels separate spikes of force. A huge roof feels a steady force.

**Why the pressure looks steady.** For $N$ random, independent impacts in a given time, the typical fluctuation in the count is about $\sqrt N$. The relative fluctuation is

$$\frac{\sqrt N}{N}=\frac{1}{\sqrt N}.$$

For $N\sim10^{22}$ this is about $10^{-11}$, far too small to see. So in the thermodynamic limit a gauge reads a steady pressure.

@ wide wengine | The cylinder of an automobile engine contains a mixture of air and fuel vapour, and later burnt gases. A macroscopic description of this mixture needs only four quantities: the quantity and composition of the mixture, its volume (set by the piston position), its pressure, and its temperature.

#### Microscopic theories

@ cue d-theories | Two **microscopic theories** explain thermal properties from the behaviour of particles. The **kinetic theory of gases** treats a gas as many tiny particles that move and collide. It uses probability distributions of molecular speeds to derive properties such as pressure and $pV=Nk_BT$. **Statistical mechanics** starts from the microscopic states of a system, often quantum states, and uses statistics to find the most probable behaviour. In the thermodynamic limit its results become the laws of thermodynamics.

Classical thermodynamics, in contrast, deals only with macroscopic properties. It does not assume an underlying atomic structure.

#### The hydrostatic system

@ cue hydro | A **hydrostatic system** is any isotropic system of constant mass and constant composition that exerts a uniform hydrostatic pressure on its surroundings, with gravitational, electric and magnetic effects absent. It is described by three coordinates: pressure $p$, volume $V$ and temperature $T$. There are three kinds: a pure substance (one chemical compound as a solid, liquid, gas, or a mixture of these phases, such as ice in water); a homogeneous mixture of different compounds, such as air; and a heterogeneous mixture, such as a mixture of gases in contact with a mixture of liquids.

@ cue d-eos | In equilibrium, $p$, $V$ and $T$ of a hydrostatic system are linked by an **equation of state**, $f(p,V,T)=0$. So only two of them are independent. For an ideal gas the equation of state is $pV=nRT$, with $R=8.314\,\mathrm{J\,mol^{-1}\,K^{-1}}$. A quasistatic volume change of a hydrostatic system involves work $\delta W_{\rm by}=p\,dV$ done by the system.

@ example hydro | Take $2.0\,\mathrm{mol}$ of an ideal gas at $T=300\,\mathrm K$ in $V=0.050\,\mathrm{m^3}$. The equation of state fixes the third coordinate: $p=\dfrac{nRT}{V}=\dfrac{2.0\times8.314\times300}{0.050}=9.98\times10^4\,\mathrm{Pa}$. You cannot choose $p$ separately once $V$ and $T$ are set.

### Practice

1. Define a thermodynamic system. For the air inside a car tyre, name the system, its boundary and its surroundings.
2. Classify each as an open, closed or isolated system, and give the reason: (a) water boiling in an open pan; (b) a sealed pressure cooker on a flame; (c) coffee in an ideal sealed vacuum flask; (d) a living human body.
3. Name the macroscopic coordinates needed to describe the gas in a bicycle pump whose outlet is sealed. Classify each as extensive or intensive.
4. A gauge measures the pressure of a gas whose wall receives about $10^{20}$ molecular impacts in each reading time. Estimate the relative fluctuation of the reading. State two general characteristics of macroscopic coordinates that this illustrates.
5. Compare the kinetic theory of gases and statistical mechanics. For each, state where it starts and one result it gives.
6. Gas $A$ at $300\,\mathrm K$ and gas $B$ at $350\,\mathrm K$ are separated (a) by a thick foam wall and (b) by a thin copper sheet. The pair is otherwise isolated. Describe their temperatures after a long time in each case and name each type of wall.
7. A hydrostatic system is $0.50\,\mathrm{mol}$ of ideal gas with $V=12\,\mathrm L$ and $T=290\,\mathrm K$. Find its pressure. Explain why $p$, $V$ and $T$ cannot all be chosen freely, and name the three kinds of hydrostatic system.

## Thermal equilibrium, quasistatic change, and reversibility

@ Thermodynamics: 42, 44, 45, 46

### Reading

@ cue thermalize | A system is in **thermal equilibrium** when its macroscopic observables, such as pressure and temperature, have stopped changing with time. Two bodies in thermal contact are in thermal equilibrium with each other when there is no net heat flow between them, which means that they are at the same temperature. The approach to equilibrium, as energy is shared out, is called **thermalization**.

@ wide wthermalize | Two blocks are placed in thermal contact inside an insulating box. The hot block cools and the cold block warms. Both temperature curves level off at one common value. After that, nothing macroscopic changes: the pair has reached thermal equilibrium.

**Final temperature by heat balance.** The specific heat capacity $c$ is the heat needed to raise $1\,\mathrm{kg}$ by $1\,\mathrm K$, so a mass $m$ changing by $\Delta T$ exchanges $Q=mc\,\Delta T$. In an isolated pair, the heat lost by the hot body equals the heat gained by the cold body:

$$\begin{gathered}m_1c_1(T_1-T_f)=m_2c_2(T_f-T_2)\\\Longrightarrow\quad T_f=\frac{m_1c_1T_1+m_2c_2T_2}{m_1c_1+m_2c_2}.\end{gathered}$$

@ cue zeroth | The **zeroth law of thermodynamics**: two systems that are each separately in thermal equilibrium with a third system are in thermal equilibrium with each other. The third system can be a thermometer. The law lets us define temperature: bodies in thermal equilibrium have the same temperature.

#### Quasistatic processes

@ cue d-quasistatic | A **quasistatic process** is carried out so slowly that the system passes through a continuous sequence of equilibrium states. Each state differs from the one before by only an infinitesimal change.

Its features are:

1. It proceeds infinitely slowly. The driving differences, such as the pressure difference across a piston or the temperature difference across a wall, are infinitesimal at every stage.
2. The system is in equilibrium at every stage, so $p$, $V$ and $T$ have definite values throughout.
3. It can therefore be drawn as a continuous curve on a $p$–$V$ diagram, and the work done by the gas is $\int p\,dV$ along that curve.
4. It is an idealization. A real process can only approach it.

#### Reversible and irreversible processes

@ cue revirrev | A **reversible process** can be reversed by an infinitesimal change in the external conditions, so that both the system and its surroundings return exactly to their initial states. It must be quasistatic and free of dissipation. An **irreversible process** cannot be undone in this way. All natural processes are irreversible.

@ wide wrevirrev | Left: sand grains are taken off a piston one at a time. Each step changes the pressure by a tiny amount, the gas stays in equilibrium, and putting the grains back one at a time retraces every state. Right: a heavy weight is dropped onto a piston. The gas surges, pressure waves travel through it, and the gas cannot retrace these states.

**How to tell them apart.**

- Reversible: infinitely slow; a sequence of equilibrium states; no friction, viscosity or electrical resistance; heat flows only across an infinitesimal temperature difference; can be drawn on a $p$–$V$ diagram; an ideal limit.
- Irreversible: at a finite rate; passes through non-equilibrium states; involves friction, turbulence, free expansion, mixing, or heat flow across a finite temperature difference; the intermediate states cannot be drawn on a $p$–$V$ diagram; every real process.

Statistics drive many changes in one direction. Shake a box of $100$ coins that all lie heads up. The coins end up mixed. Shake a mixed box and it almost never returns to all heads. Mixing is irreversible because mixed arrangements vastly outnumber ordered ones.

@ example wrevirrev | Compress $1\,\mathrm{mol}$ of ideal gas at $300\,\mathrm K$ to half its volume. Reversibly and isothermally, the work done on the gas is $W_{\rm on}=nRT\ln(V_1/V_2)=8.314\times300\times\ln2=1.73\,\mathrm{kJ}$ (the isothermal work formula is derived in a later reading). Suddenly, against a constant outside pressure equal to the final pressure $p_2=2nRT/V_1$, it is $W_{\rm on}=p_2(V_1-V_2)=nRT=2.49\,\mathrm{kJ}$. The irreversible route needs more work, and the extra $0.76\,\mathrm{kJ}$ ends up as extra heat.

@ point check | "Slow" alone does not make a process reversible. A slow piston with friction still dissipates energy. A reversible process must be quasistatic and also free of dissipation.

### Practice

1. Classify each process as reversible (in the ideal limit) or irreversible, and give the reason: (a) a frictionless piston compresses a gas as sand grains are added one at a time; (b) a gas rushes into an evacuated chamber; (c) water is stirred by a paddle; (d) heat flows from a block at $400\,\mathrm K$ to a block at $300\,\mathrm K$.
2. A thermometer reads $315\,\mathrm K$ after long contact with body $A$, and $315\,\mathrm K$ after long contact with body $B$. State the zeroth law. State what it lets you conclude about $A$ and $B$ and what happens when they touch.
3. A $2.0\,\mathrm{kg}$ copper block at $350\,\mathrm K$ touches a $3.0\,\mathrm{kg}$ copper block at $300\,\mathrm K$ inside an insulating box. Find their common final temperature. Explain what "thermal equilibrium" means for this pair.
4. List four features of a quasistatic process. A gas is compressed either by pouring $1000$ grains of sand onto its piston one at a time, or by dropping the whole pile at once. Explain which method is quasistatic and why.

## Microstates, macrostates, and the canonical ensemble

@ Thermodynamics: 33, 36

### Reading

@ cue coins | A **microstate** is a complete specification of the system at the microscopic level, such as which way up every coin lies, or the position and momentum of every molecule. A **macrostate** is a specification by a few measured quantities only, such as the number of heads, or the pressure and temperature of a gas. Many microstates belong to one macrostate.

@ wide wcoins | A box of $100$ coins after a long shake. Each coin is heads or tails, so there are $2^{100}\approx1.27\times10^{30}$ microstates. We only count the heads: that count is the macrostate.

@ cue multiplicity | The **multiplicity** $\Omega$ of a macrostate is the number of microstates that belong to it. For $N$ coins with $n$ heads, choose which $n$ of the $N$ coins are heads:

$$\Omega(n)=\frac{N!}{n!\,(N-n)!}.$$

**Equal probabilities.** In an isolated system that has reached equilibrium, every accessible microstate is taken to be equally likely. Then the probability of a macrostate is $\Omega/(\text{total microstates})$. For $100$ coins, $\Omega(50)=1.01\times10^{29}$, while $\Omega(100)=1$. A $50$–$50$ split has probability $0.080$. All heads has probability about $8\times10^{-31}$. The equilibrium macrostate is the one with the largest multiplicity. For large $N$ the peak in $\Omega$ is so sharp that the system is almost always found very near it.

@ wide wmultiplicity | Bars of $\Omega(n)$ against the number of heads $n$. The bars peak sharply in the middle and fall to almost nothing at the ends.

#### Ensembles

@ cue d-ensemble | An **ensemble** is a large collection of imaginary copies of a system, all with the same macroscopic constraints but in different microstates. Averages over the ensemble give the measured values.

@ cue canonical | A **canonical ensemble** is an ensemble of copies that each have fixed particle number $N$ and fixed volume $V$, and are each in thermal contact with a large heat reservoir at temperature $T$. Energy can pass to and from the reservoir, so the energy of a copy can fluctuate, while $T$ is fixed by the reservoir.

**Why the Boltzmann factor appears, derived.** Let the system plus reservoir be isolated with total energy $E_t$. If the system is in microstate $i$ with energy $E_i$, the reservoir has $E_t-E_i$. All microstates of the whole are equally likely, so $P_i$ is proportional to the number of reservoir microstates, $\Omega_R(E_t-E_i)$. The reservoir is large, so $E_i\ll E_t$. Expand the logarithm and use $1/k_BT=\partial\ln\Omega_R/\partial E$:

$$\begin{gathered}\ln\Omega_R(E_t-E_i)\approx\ln\Omega_R(E_t)-\frac{E_i}{k_BT}\\\Longrightarrow\quad P_i\propto e^{-E_i/k_BT}.\end{gathered}$$

Here $k_B=1.38\times10^{-23}\,\mathrm{J\,K^{-1}}$ is the Boltzmann constant.

@ cue d-partition | The **partition function** $Z=\sum_ie^{-E_i/k_BT}$ is the sum of the Boltzmann factors over all microstates. It makes the probabilities add up to one: $P_i=e^{-E_i/k_BT}/Z$. If a level has $g_i$ microstates with the same energy, it contributes $g_ie^{-E_i/k_BT}$.

The mean energy of the canonical ensemble is

$$\langle E\rangle=\sum_iE_iP_i=\frac{1}{Z}\sum_iE_ie^{-E_i/k_BT}.$$

For comparison: in the microcanonical ensemble each copy is isolated, so $E$, $V$ and $N$ are fixed and every accessible microstate is equally likely. In the grand canonical ensemble each copy exchanges both energy and particles with a reservoir, so $T$, $V$ and the chemical potential are fixed.

@ example canonical | A system has two microstates with energies $0$ and $\varepsilon$, where $\varepsilon=k_BT\ln2$. Then $e^{-\varepsilon/k_BT}=1/2$, so $Z=1+\tfrac12=\tfrac32$. The probabilities are $P_0=1/Z=2/3$ and $P_1=(1/2)/Z=1/3$. The mean energy is $\langle E\rangle=0\times\tfrac23+\varepsilon\times\tfrac13=\varepsilon/3$.

### Practice

1. Four coins are tossed. List the macrostates by the number of heads. Give the multiplicity of each, the total number of microstates, and the probability of exactly two heads. Use this example to distinguish microstates from macrostates.
2. Define a canonical ensemble and state which quantities are fixed and which can fluctuate. A system in such an ensemble has two microstates with energies $0$ and $\varepsilon$, where $e^{-\varepsilon/k_BT}=1/3$. Find $Z$, both probabilities, and $\langle E\rangle$ in units of $\varepsilon$.

## The first law: formulation, meaning, and work

@ Thermodynamics: 32, 39, 47, 52, 55

### Reading

@ cue d-internalU | The **internal energy** $U$ of a system is the total energy of its particles: the kinetic energy of their motion and the potential energy of the forces between them. It is a function of state. **Heat** is energy in transit because of a temperature difference. **Work** is energy transferred by any other means, such as a moving piston.

@ cue firstlaw | The **first law of thermodynamics** states that energy is conserved. The change in the internal energy of a closed system equals the heat added to it plus the work done on it: $\Delta U=\Delta Q+\Delta W$.

**Two sign conventions.** In the form above, $\Delta Q$ is the heat added to the system and $\Delta W$ is the work done on the system. Some books use $W_{\rm by}$, the work done by the system, which is $-\Delta W$. Then the law reads $\Delta U=Q-W_{\rm by}$. Both say the same thing.

**Mathematical formulation.** For an infinitesimal change,

$$dU=\text{đ}Q+\text{đ}W.$$

For a quasistatic volume change of a fluid, the work done on it is $\text{đ}W=-p\,dV$. (A gas that expands, $dV>0$, does work on its surroundings, so the work done on it is negative.) Then

$$dU=\text{đ}Q-p\,dV.$$

#### Exact and inexact differentials

@ cue paths | An **exact differential** such as $dU$ belongs to a function of state: its integral depends only on the end states, so $\Delta U=U_f-U_i$ for every path, and $\oint dU=0$ round any closed cycle. An **inexact differential**, written with a bar as $\text{đ}Q$ or $\text{đ}W$, is not the change of any function: its integral depends on the path.

@ wide wpaths | Two paths join the same start point $A$ and end point $B$ on the $p$–$V$ plane. The upper path does more work than the lower one, because more area lies under it. $\Delta U$ is the same along both, so the heat taken in must differ by the same amount.

**Example of each kind, worked out.** Let $f=xy$, so $df=y\,dx+x\,dy$. From $(0,0)$ to $(1,1)$, $\Delta f=[xy]=1$ by any path. Now take $\text{đ}g=y\,dx$.

Along the line $y=x$:

$$\Delta g=\int_0^1x\,dx=\frac12.$$

Along $(0,0)\to(1,0)\to(1,1)$: on the first leg $y=0$, and on the second leg $dx=0$, so

$$\Delta g=0+0=0.$$

The two paths give different answers, so $\text{đ}g$ is inexact. Heat and work behave like $g$. Their sum, $dU$, behaves like $f$.

#### Insights from $dU=\text{đ}Q+\text{đ}W$

1. Energy is conserved: heat is a form of energy in transit, and heat and work together account for every change in $U$.
2. $U$ is a function of state, but $Q$ and $W$ are not. Their sum is path-independent even though each part is not.
3. In an isolated system, $\text{đ}Q=\text{đ}W=0$, so $U$ is constant.
4. In a thermally isolated (adiathermal) change, $\text{đ}Q=0$, so $\Delta U=\Delta W$. The work needed is the same for every adiathermal path between two states.
5. In a cycle, $\Delta U=0$, so the net work done by the system equals the net heat it takes in. No engine can produce work from nothing: a perpetual-motion machine of the first kind is impossible.
6. When heat is given to a system and no work is done (constant volume), all of it raises $U$. If the system also does work, $U$ rises by the heat minus that work. An ideal gas expanding at constant temperature turns all the heat into work and its $U$ does not change.

@ point check | The first law does not say in which direction heat flows, or how much of the heat an engine can turn into work. Those limits need the second law.

#### External work and internal work

@ cue internalwork | **External work** is work done when a system as a whole exerts a force on its surroundings and moves it, such as a gas pushing a piston: $W_{\rm ext}=\int p\,dV$. It crosses the boundary. **Internal work** is work done by one part of the system on another part, such as the work done when molecules move apart against their mutual attractions. It does not cross the boundary. It stays inside the system as molecular potential energy, so it is part of $\Delta U$. For an ideal gas there are no intermolecular forces, so the internal work is zero.

**Where each appears, derived.** Treat $U$ as a function of $T$ and $V$:

$$\begin{gathered}dU=\left(\frac{\partial U}{\partial T}\right)_VdT+\left(\frac{\partial U}{\partial V}\right)_TdV,\\\left(\frac{\partial U}{\partial T}\right)_V=C_V.\end{gathered}$$

Put this into $\text{đ}Q=dU+p\,dV$:

$$\text{đ}Q=C_V\,dT+\left[\left(\frac{\partial U}{\partial V}\right)_T+p\right]dV.$$

Divide by $dT$ at constant pressure to get $C_p$:

$$C_p-C_V=\left[p+\left(\frac{\partial U}{\partial V}\right)_T\right]\left(\frac{\partial V}{\partial T}\right)_p.$$

The term with $p$ is the external work done per kelvin of heating. The term with $(\partial U/\partial V)_T$ is the internal work. For an ideal gas $(\partial U/\partial V)_T=0$ and $pV=nRT$, so for one mole this reduces to $C_p-C_V=p\,(R/p)=R$.

@ example wpaths | A gas takes in $800\,\mathrm J$ of heat and expands against a constant $100\,\mathrm{kPa}$ from $2.0$ to $5.0\,\mathrm L$. The work it does is $W_{\rm by}=p\,\Delta V=100\,\mathrm{kPa}\times3.0\,\mathrm L=300\,\mathrm J$, using $1\,\mathrm{kPa\,L}=1\,\mathrm J$. The work done on it is $\Delta W=-300\,\mathrm J$. So $\Delta U=\Delta Q+\Delta W=800-300=500\,\mathrm J$.

### Practice

1. $600\,\mathrm J$ of heat is given to a gas in a rigid container. Find the change in its internal energy. The same heat is then given at constant pressure, and the gas does $240\,\mathrm J$ of work. Find the change in internal energy now.
2. State the first law of thermodynamics in words. Write it in both sign conventions. A system receives $50\,\mathrm J$ of work and loses $20\,\mathrm J$ of heat. Find $\Delta U$ and state the physical significance of the law.
3. Let $f=x^2y$ and $\text{đ}g=x\,dy$. Find $\Delta f$ and $\Delta g$ from $(0,0)$ to $(1,1)$ along the line $y=x$ and along the path $(0,0)\to(1,0)\to(1,1)$. State which differential is exact and relate the result to $U$, $Q$ and $W$.
4. Write the first law as $dU=\text{đ}W+\text{đ}Q$. In a cyclic process a gas does $150\,\mathrm J$ of net work. Find the net heat it takes in. In an adiathermal compression, $300\,\mathrm J$ of work is done on a gas. Find $\Delta U$.
5. A real gas expands at constant temperature. It does $400\,\mathrm J$ of work on the surroundings, and its internal energy rises by $50\,\mathrm J$ because its molecules move apart against their attractions. Name the internal and external work and find the heat it absorbs. What would the internal work be for an ideal gas?

## Isochoric and isobaric processes and molar heat capacities

@ Thermodynamics: 31, 48, 56, 57

### Reading

@ cue isochoric | An **isochoric process** keeps the volume constant. No piston moves, so the gas does no work: $W=0$. All heat added raises the internal energy: $Q=\Delta U$. For a fixed amount of ideal gas, $p/T$ stays constant.

@ cue isobaric | An **isobaric process** keeps the pressure constant. The gas can push a piston, so it does work $W_{\rm by}=p\,\Delta V$. For an ideal gas $p\,\Delta V=nR\,\Delta T$, and $V/T$ stays constant.

@ wide wisochoric | Left: a sealed rigid steel tank on a flame. Its volume cannot change, so the heat only raises the temperature and the pressure. Right: a cylinder with a free piston on a flame. The piston rises at constant pressure, so part of the heat goes into lifting it.

**Isobaric and isochoric compared.**

- Constant quantity: isobaric, $p$; isochoric, $V$.
- Work done by the gas: isobaric, $p\,\Delta V=nR\,\Delta T$; isochoric, $0$.
- Heat for a rise $\Delta T$: isobaric, $nC_p\,\Delta T$; isochoric, $nC_V\,\Delta T$.
- Ideal-gas law used: isobaric, $V\propto T$; isochoric, $p\propto T$.
- On a $p$–$V$ diagram: isobaric, a horizontal line; isochoric, a vertical line.

#### Molar heat capacities

@ cue d-molarC | The **molar heat capacity** is the heat needed to raise the temperature of one mole by one kelvin along a stated process: $C=\dfrac{1}{n}\dfrac{\text{đ}Q}{dT}$, in $\mathrm{J\,mol^{-1}\,K^{-1}}$. $C_V$ is measured at constant volume and $C_p$ at constant pressure. The **specific heat capacity** is the same per kilogram: $c=C/M$, where $M$ is the molar mass.

**$C_p-C_V=R$, derived.** At constant volume, $\text{đ}Q=dU$, so $dU=nC_V\,dT$. For an ideal gas $U$ depends only on $T$, so this $dU$ holds on any path. At constant pressure, $\text{đ}Q=dU+p\,dV$, and $p\,dV=nR\,dT$ from $pV=nRT$:

$$nC_p\,dT=nC_V\,dT+nR\,dT\quad\Longrightarrow\quad C_p-C_V=R.$$

$C_p$ is larger than $C_V$ because at constant pressure part of the heat is spent on external work.

**In terms of $\gamma$.** Let $\gamma=C_p/C_V$. Then $\gamma C_V-C_V=R$, so

$$C_V=\frac{R}{\gamma-1},\qquad C_p=\frac{\gamma R}{\gamma-1}.$$

@ cue molecules | Each independent way in which a molecule can store energy as a squared term, such as motion along $x$, is a **degree of freedom**. In an ideal gas each degree of freedom contributes $\tfrac12R$ to $C_V$. A monatomic molecule can only move in three directions. A rigid diatomic molecule can also rotate about two axes.

**Monatomic ideal gas.** The kinetic theory gives $U=\tfrac32nRT$, from three translational degrees of freedom. So

$$\begin{gathered}C_V=\frac{1}{n}\frac{dU}{dT}=\frac32R=12.5\,\mathrm{J\,mol^{-1}\,K^{-1}},\\C_p=\frac52R=20.8\,\mathrm{J\,mol^{-1}\,K^{-1}},\qquad\gamma=\frac53\approx1.67.\end{gathered}$$

**Diatomic ideal gas at room temperature** (such as air): five degrees of freedom, so $C_V=\tfrac52R=20.8$, $C_p=\tfrac72R=29.1\,\mathrm{J\,mol^{-1}\,K^{-1}}$ and $\gamma=1.40$.

For an ideal gas these molar heat capacities do not depend on temperature, pressure or volume, and $C_p-C_V=R$ for every ideal gas. Real gases agree well at low pressure. (The degree-of-freedom rule comes from kinetic theory. Ask your teacher whether its derivation is examinable in this module.)

@ example wisochoric | Heat $2.0\,\mathrm{mol}$ of helium, a monatomic gas, from $300$ to $350\,\mathrm K$. At constant volume: $Q_V=nC_V\Delta T=2.0\times12.47\times50=1.25\,\mathrm{kJ}$, $W=0$, $\Delta U=1.25\,\mathrm{kJ}$. At constant pressure: $Q_p=nC_p\Delta T=2.0\times20.79\times50=2.08\,\mathrm{kJ}$, $W_{\rm by}=nR\Delta T=0.83\,\mathrm{kJ}$, and $\Delta U$ is again $1.25\,\mathrm{kJ}$.

### Practice

1. Name the variable that stays constant in an isochoric process and state the work done. $3.0\,\mathrm{mol}$ of a monatomic ideal gas in a rigid tank is heated from $290$ to $330\,\mathrm K$. Find $W$, $Q$, $\Delta U$, and the ratio of final to initial pressure.
2. An ideal gas has $\gamma=1.40$. Find its molar heat capacities $C_V$ and $C_p$ in $\mathrm{J\,mol^{-1}\,K^{-1}}$, and their difference. Take $R=8.314\,\mathrm{J\,mol^{-1}\,K^{-1}}$.
3. $0.50\,\mathrm{mol}$ of a diatomic ideal gas is heated by $40\,\mathrm K$, (a) at constant volume and (b) at constant pressure. Find $Q$, $W_{\rm by}$ and $\Delta U$ in each case, and state how the two processes differ.
4. Explain why $C_p-C_V=R$ and $\gamma=5/3$ for a monatomic ideal gas. Find the specific heat capacity at constant volume of helium, whose molar mass is $4.0\,\mathrm{g\,mol^{-1}}$.

## Adiabatic equations of a perfect gas

@ Thermodynamics: 40, 41

### Reading

@ cue adiabatic | An **adiabatic process** is a change that is both adiathermal (no heat flows, $\text{đ}Q=0$) and reversible. A gas in a cylinder with perfectly insulating walls, compressed slowly by a frictionless piston, undergoes an adiabatic change. A compression that is very quick also exchanges almost no heat, so it is often treated as adiabatic.

@ wide wadcyl | The cylinder is wrapped in thick insulation, so no heat crosses its wall. When the piston is pushed in, the work done on the gas cannot leave as heat. It raises the internal energy, so the gas gets hotter.

**Derivation of $TV^{\gamma-1}=$ constant.** Take $n$ moles of a perfect (ideal) gas. With $\text{đ}Q=0$, the first law $dU=\text{đ}Q-p\,dV$ and $dU=nC_V\,dT$ give

$$nC_V\,dT=-p\,dV.$$

Put $p=nRT/V$ and divide by $nC_VT$:

$$\frac{dT}{T}=-\frac{R}{C_V}\frac{dV}{V}=-(\gamma-1)\frac{dV}{V},$$

using $R/C_V=(C_p-C_V)/C_V=\gamma-1$. Integrate:

$$\begin{gathered}\ln T=-(\gamma-1)\ln V+\text{const}\\\Longrightarrow\quad TV^{\gamma-1}=\text{constant}.\end{gathered}\tag{1}$$

**In terms of $p$ and $V$.** Put $T=pV/nR$ in (1). The constant $nR$ joins the constant on the right:

$$\frac{pV}{nR}V^{\gamma-1}=\text{const}\quad\Longrightarrow\quad pV^\gamma=\text{constant}.\tag{2}$$

**In terms of $p$ and $T$.** Put $V=nRT/p$ in (1):

$$\begin{gathered}T\left(\frac{nRT}{p}\right)^{\gamma-1}=\text{const}\\\Longrightarrow\quad T^\gamma p^{1-\gamma}=\text{constant}.\end{gathered}\tag{3}$$

Equivalently $T\,p^{(1-\gamma)/\gamma}$ is constant. Between two states,

$$\begin{gathered}\frac{T_2}{T_1}=\left(\frac{V_1}{V_2}\right)^{\gamma-1},\qquad\frac{p_2}{p_1}=\left(\frac{V_1}{V_2}\right)^\gamma,\\\frac{T_2}{T_1}=\left(\frac{p_2}{p_1}\right)^{(\gamma-1)/\gamma}.\end{gathered}$$

@ point method | Convert every temperature to kelvin before using these ratios. N.T.P. means a temperature of $0\,^\circ\mathrm C=273\,\mathrm K$ and a pressure of $1\,\mathrm{atm}$. For air use $\gamma=1.4$, so $\gamma-1=0.4$. A sudden compression of a gas is treated as adiabatic.

@ example wadiabats | Air at $300\,\mathrm K$ is compressed adiabatically to one-third of its volume. Then $T_2=300\times3^{0.4}=300\times1.552=466\,\mathrm K$, a rise of $166\,\mathrm K$. The pressure rises by $3^{1.4}=4.66$ times, more than the factor $3$ of an isothermal compression, because the gas also gets hotter.

@ wide wadiabats | Two isotherms are drawn, one for the starting temperature and one for a higher temperature. The adiabat starts on the lower isotherm and climbs steeply to the higher one as the volume falls: an adiabatic compression carries the gas to a hotter isotherm.

### Practice

1. Air ($\gamma=1.4$) at $27\,^\circ\mathrm C$ is compressed adiabatically to one-fourth of its volume. Find its final temperature and the change in temperature.
2. Define an adiabatic process. Starting from $TV^{\gamma-1}=$ constant, derive $T^\gamma p^{1-\gamma}=$ constant. A monatomic ideal gas at $300\,\mathrm K$ expands adiabatically until its pressure is halved. Find its final temperature.

## Isothermal work, elasticities, and the steeper adiabat

@ Thermodynamics: 37, 38, 50, 59

### Reading

@ cue isoarea | An **isothermal process** keeps the temperature constant. The gas stays in thermal contact with a large reservoir and changes slowly. For an ideal gas $pV=nRT$ is constant, so the path on a $p$–$V$ diagram is a hyperbola. $U$ depends only on $T$, so $\Delta U=0$ and the heat absorbed equals the work done by the gas.

**Work in an isothermal process, derived.** For a quasistatic change the work done by the gas is $W_{\rm by}=\int_{V_1}^{V_2}p\,dV$. Put $p=nRT/V$ with $T$ constant:

$$W_{\rm by}=nRT\int_{V_1}^{V_2}\frac{dV}{V}=nRT\ln\frac{V_2}{V_1}.$$

At constant temperature, $p_1V_1=p_2V_2$, so $V_2/V_1=p_1/p_2$ and

$$W_{\rm by}=nRT\ln\frac{p_1}{p_2},\qquad Q=W_{\rm by}.$$

The work is positive in an expansion and negative in a compression. The work done on the gas is $W_{\rm on}=-W_{\rm by}$.

@ example wisoarea | $2.0\,\mathrm{mol}$ of ideal gas expands isothermally at $300\,\mathrm K$ from $10$ to $25\,\mathrm L$. $W_{\rm by}=2.0\times8.314\times300\times\ln2.5=4.57\,\mathrm{kJ}$. The gas absorbs $4.57\,\mathrm{kJ}$ of heat, and $\Delta U=0$. The work is the shaded area under the hyperbola between the two volumes.

#### Elasticity of a gas

@ cue elastic | The **bulk modulus of elasticity** $E$ of a substance measures its resistance to compression: the pressure increase divided by the fractional decrease in volume it produces, $E=-V\,dp/dV$. Its value depends on the condition held fixed. The **isothermal elasticity** $E_T$ is measured at constant temperature and the **adiabatic elasticity** $E_{\rm ad}$ with no heat flow.

**Isothermal elasticity, derived.** Along an isotherm $pV=$ constant. Differentiate:

$$\begin{gathered}p\,dV+V\,dp=0\quad\Longrightarrow\quad\left(\frac{dp}{dV}\right)_T=-\frac{p}{V}\\\Longrightarrow\quad E_T=-V\left(\frac{dp}{dV}\right)_T=p.\end{gathered}$$

**Adiabatic elasticity, derived.** Along a reversible adiabat $pV^\gamma=$ constant (previous reading). Differentiate:

$$\begin{gathered}V^\gamma dp+\gamma pV^{\gamma-1}dV=0\\\Longrightarrow\quad\left(\frac{dp}{dV}\right)_{\rm ad}=-\gamma\frac{p}{V}\\\Longrightarrow\quad E_{\rm ad}=\gamma p.\end{gathered}$$

So the isothermal elasticity of an ideal gas equals its pressure, the adiabatic elasticity is $\gamma p$, and

$$\frac{E_{\rm ad}}{E_T}=\gamma=\frac{C_p}{C_V}.$$

#### Why adiabats are steeper than isotherms

@ cue slopes | The **slope** of a curve on the $p$–$V$ diagram is $dp/dV$ at a point. Both curves through a point slope downward, but the adiabat slopes down more steeply.

From the two derivatives above, at the same point $(p,V)$,

$$\left(\frac{dp}{dV}\right)_{\rm ad}=\gamma\left(\frac{dp}{dV}\right)_T.$$

Since $\gamma>1$ for every gas, the adiabatic slope is larger in magnitude by the factor $\gamma$. The adiabat is steeper.

**Physical reason.** In an adiabatic expansion no heat enters, so the work done by the gas comes out of its internal energy and its temperature falls. Then $p=nRT/V$ falls for two reasons: $V$ rises and $T$ falls. Along an isotherm only $V$ changes. So the pressure falls faster along the adiabat.

@ wide wslopes | An isotherm and an adiabat cross at one point. To the right of the crossing the adiabat lies below the isotherm, and to the left it lies above. At the crossing its slope is $\gamma$ times the isothermal slope.

@ example wslopes | At $p=120\,\mathrm{kPa}$ and $V=3.0\,\mathrm L$, with $\gamma=1.4$: isothermal slope $-p/V=-40\,\mathrm{kPa/L}$; adiabatic slope $-\gamma p/V=-56\,\mathrm{kPa/L}$. The elasticities are $E_T=120\,\mathrm{kPa}$ and $E_{\rm ad}=168\,\mathrm{kPa}$.

### Practice

1. Give the expressions for the isothermal and the adiabatic elasticity of an ideal gas. Find both for air ($\gamma=1.4$) at a pressure of $2.0\,\mathrm{atm}$, with $1\,\mathrm{atm}=1.013\times10^5\,\mathrm{Pa}$.
2. $0.80\,\mathrm{mol}$ of ideal gas is compressed isothermally at $350\,\mathrm K$ from $3.0\,\mathrm{atm}$ to $6.0\,\mathrm{atm}$. Derive the expression you use, then find the work done by the gas and the heat it absorbs. Explain the signs.
3. At $p=150\,\mathrm{kPa}$ and $V=4.0\,\mathrm L$, a monatomic ideal gas ($\gamma=5/3$) lies on both an isotherm and an adiabat. Find both slopes and their ratio, and state which curve is steeper.
4. Show that $E_{\rm ad}/E_T=\gamma$. Use this to prove that the adiabat through any point of the $p$–$V$ diagram is steeper than the isotherm through it, and give the physical reason in one or two sentences.

## Expansivity, compressibility, and pressure in solids and liquids

@ Thermodynamics: 49, 60

### Reading

Solids and liquids have no simple equation of state like $pV=nRT$. Instead, two measured coefficients describe how their volume responds to temperature and pressure.

@ cue expansivity | The **volume expansivity** $\beta=\dfrac1V\left(\dfrac{\partial V}{\partial T}\right)_p$ is the fractional increase in volume per kelvin at constant pressure. Its unit is $\mathrm K^{-1}$.

@ cue compressibility | The **isothermal compressibility** $\kappa_T=-\dfrac1V\left(\dfrac{\partial V}{\partial p}\right)_T$ is the fractional decrease in volume per unit increase of pressure at constant temperature. Its unit is $\mathrm{Pa}^{-1}$. It is the inverse of the isothermal bulk modulus.

**Volume as a function of $T$ and $p$.** Write $V=V(T,p)$. A small change in both gives the total differential

$$\begin{gathered}dV=\left(\frac{\partial V}{\partial T}\right)_pdT+\left(\frac{\partial V}{\partial p}\right)_Tdp\\=\beta V\,dT-\kappa_TV\,dp.\end{gathered}\tag{1}$$

#### Heating at constant volume, derived

@ wide wmercury | A liquid fills a sealed rigid steel flask completely. When the flask is warmed, the liquid tries to expand but cannot, so the pressure gauge climbs steeply.

Set $dV=0$ in (1):

$$0=\beta V\,dT-\kappa_TV\,dp\quad\Longrightarrow\quad dp=\frac{\beta}{\kappa_T}\,dT.$$

Over a small range $\beta$ and $\kappa_T$ are nearly constant, so

$$\Delta p=\frac{\beta}{\kappa_T}\,\Delta T,\qquad p_f=p_i+\frac{\beta}{\kappa_T}\,\Delta T.$$

A temperature rise in kelvin equals the rise in degrees Celsius. Standard atmospheric pressure is $1.013\times10^5\,\mathrm{Pa}$.

@ example wmercury | A liquid has $\beta=1.1\times10^{-3}\,\mathrm K^{-1}$ and $\kappa_T=1.1\times10^{-9}\,\mathrm{Pa^{-1}}$. Kept at constant volume, its pressure rises by $\beta/\kappa_T=1.0\times10^6\,\mathrm{Pa}$ for every kelvin. Warming it by $2\,\mathrm K$ from $1\,\mathrm{atm}$ gives $p_f=1.01\times10^5+2.0\times10^6=2.1\times10^6\,\mathrm{Pa}$, about $21\,\mathrm{atm}$.

#### Work to compress a solid isothermally, derived

@ wide wpress | A small metal block sits in oil inside a thick steel pressure vessel. A pump raises the oil pressure slowly at constant temperature. The block shrinks very slightly, and the work done on it is stored in it.

The work done on the solid in a quasistatic change is $\text{đ}W_{\rm on}=-p\,dV$. At constant temperature, (1) gives $dV=-\kappa_TV\,dp$. So

$$\text{đ}W_{\rm on}=-p(-\kappa_TV\,dp)=\kappa_TV\,p\,dp.$$

A solid changes its volume very little, so treat $V$ and $\kappa_T$ as constant and integrate from $p_i$ to $p_f$:

$$W_{\rm on}=\kappa_TV\int_{p_i}^{p_f}p\,dp=\frac{\kappa_TV}{2}\left(p_f^2-p_i^2\right).$$

Find the volume from the mass and density, $V=m/\rho$. The work done by the solid is $-W_{\rm on}$.

@ example wpress | A $20\,\mathrm g$ block of aluminium ($\rho=2700\,\mathrm{kg\,m^{-3}}$, $\kappa_T=1.4\times10^{-11}\,\mathrm{Pa^{-1}}$) is compressed isothermally from $0$ to $500\,\mathrm{atm}$. $V=0.020/2700=7.41\times10^{-6}\,\mathrm{m^3}$ and $p_f=500\times1.013\times10^5=5.07\times10^7\,\mathrm{Pa}$. So $W_{\rm on}=\tfrac12(1.4\times10^{-11})(7.41\times10^{-6})(5.07\times10^7)^2=0.13\,\mathrm J$.

@ point check | Use kilograms with $\mathrm{kg\,m^{-3}}$ to get the volume in cubic metres, and convert atmospheres to pascals before squaring. The work is small because solids are very hard to compress.

### Practice

1. The pressure on $50\,\mathrm g$ of lead is increased isothermally from $0$ to $800\,\mathrm{atm}$. For lead, $\rho=11\,300\,\mathrm{kg\,m^{-3}}$ and $\kappa_T=2.3\times10^{-11}\,\mathrm{Pa^{-1}}$. Derive the expression for the work and calculate the work done on the lead.
2. A liquid at standard atmospheric pressure and $20\,^\circ\mathrm C$ is kept at constant volume and heated to $25\,^\circ\mathrm C$. For the liquid, $\beta=2.1\times10^{-4}\,\mathrm K^{-1}$ and $\kappa_T=4.9\times10^{-10}\,\mathrm{Pa^{-1}}$. Find the final pressure.
