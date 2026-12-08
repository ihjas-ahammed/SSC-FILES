# Week 1 · Day 2

## Potential step and tunnelling

@ Nanoscience and Technology: A1, A2

### Reading

@ cue d-profile | A **potential-energy profile** shows the energy $V(x)$ that a particle has because of its position $x$. A particle that moves in from the left has total energy $E$. Where $V$ is constant, the **kinetic energy** is $E-V$. This difference decides whether the wave oscillates or decays. The wavefunction $\psi(x)$ obeys the Schrödinger equation

$$-\frac{\hbar^2}{2m}\psi''+V\psi=E\psi,$$

where $m$ is the mass, $\hbar$ is the reduced Planck constant, and $\psi''=d^2\psi/dx^2$ is the curvature of the graph of $\psi$. Rearranged, $\psi''=-\dfrac{2m}{\hbar^2}(E-V)\psi$. So the curvature depends on $E-V$.

@ wide wstep | Draw the apparatus first. The staircase is the potential $V(x)$. In region 1 the kinetic energy is $E$. In region 2 it is $E-V_0$. A wave arrives from the left, part of it reflects, and part of it is transmitted.

#### Why $\psi$ and $\psi'$ must match at the step

@ wide match | Two curves can meet at the same height and with the same slope, and still bend differently on either side. That is what happens at a finite potential step.

Integrate the Schrödinger equation across a thin slice from $x=-\varepsilon$ to $x=+\varepsilon$ around the step. Rearranged, the equation is $\psi''=\dfrac{2m}{\hbar^2}(V-E)\psi$. So

$$\psi'(+\varepsilon)-\psi'(-\varepsilon)=\int_{-\varepsilon}^{+\varepsilon}\psi''\,dx=\frac{2m}{\hbar^2}\int_{-\varepsilon}^{+\varepsilon}(V-E)\,\psi\,dx.$$

At a finite step, $V$ and $\psi$ stay finite, so the integrand is finite. The slice width $2\varepsilon$ shrinks to zero, so the integral shrinks to zero. Hence $\psi'(+\varepsilon)-\psi'(-\varepsilon)\to0$, and $\psi'$ is continuous. A function with a finite slope has no jump, so $\psi$ is continuous too. The curvature $\psi''$ does jump, because $V$ jumps. That is why the two curves in the figure bend differently but meet smoothly.

Use both conditions at a finite step when the mass is constant: $\psi_1(0)=\psi_2(0)$ and $\psi_1'(0)=\psi_2'(0)$.

@ cue step | **Potential step** means that $V(x)$ changes abruptly from one constant value to another. Match the wavefunction and its first derivative across a finite step when the mass is constant.

#### Reflection and transmission, step by step (upward step, $E>V_0$)

For $x<0$, $V=0$ and the kinetic energy is $E$. The wave number is $k_1=\sqrt{2mE}/\hbar$. For $x>0$, $V=V_0$ and the kinetic energy is $E-V_0$. The wave number is $k_2=\sqrt{2m(E-V_0)}/\hbar$. In each region $\psi''=-k^2\psi$, so the solutions are waves.

**Write the waves.** Use an incident wave of amplitude $1$, a reflected wave of amplitude $r$, and a transmitted wave of amplitude $t$. We use no wave that comes in from the right.

$$\psi_1(x)=e^{ik_1x}+r\,e^{-ik_1x}\quad(x<0),$$

$$\psi_2(x)=t\,e^{ik_2x}\quad(x>0).$$

**Match $\psi$ at $x=0$.** Put $x=0$ in both and set them equal:

$$1+r=t.\tag{1}$$

**Match $\psi'$ at $x=0$.** Differentiate, then put $x=0$:

$$ik_1(1-r)=ik_2\,t\quad\Longrightarrow\quad k_1(1-r)=k_2\,t.\tag{2}$$

**Solve.** Put $t=1+r$ from (1) into (2):

$$k_1-k_1r=k_2+k_2r\quad\Longrightarrow\quad r=\frac{k_1-k_2}{k_1+k_2},$$

$$t=1+r=\frac{2k_1}{k_1+k_2}.$$

@ cue d-probcurrent | **Use the probability current.** The **probability current** measures how much probability crosses a section per unit time. For a wave $Ae^{ikx}$ it is $j=(\hbar k/m)|A|^2$. So the incident, reflected, and transmitted currents are

$$\begin{gathered}j_{\rm inc}=\frac{\hbar k_1}{m},\qquad j_{\rm ref}=\frac{\hbar k_1}{m}|r|^2,\\[4pt] j_{\rm tra}=\frac{\hbar k_2}{m}|t|^2.\end{gathered}$$

We compare currents, not just $|t|^2$, because $k_2\ne k_1$. Divide each by $j_{\rm inc}$:

$$R=|r|^2=\left(\frac{k_1-k_2}{k_1+k_2}\right)^2,$$

$$T=\frac{k_2}{k_1}|t|^2=\frac{k_2}{k_1}\cdot\frac{4k_1^2}{(k_1+k_2)^2}=\frac{4k_1k_2}{(k_1+k_2)^2}.$$

**Check.** $R+T=\dfrac{(k_1-k_2)^2+4k_1k_2}{(k_1+k_2)^2}=\dfrac{(k_1+k_2)^2}{(k_1+k_2)^2}=1$. No probability is lost.

@ point method | Shortcut after the derivation: divide the wave numbers first, $r_k=k_2/k_1=\sqrt{(E-V_0)/E}$. Then $R=[(1-r_k)/(1+r_k)]^2$ and $T=1-R$. For a finite upward step with $E>V_0$, $r_k>0$, so a nonzero fraction gets through. Check with your teacher whether the full matching derivation is examinable in your Nanoscience paper.

@ example step | Suppose $E=4V_0/3$. Then $k_2=k_1/2$, so the reflected fraction is $[(1-1/2)/(1+1/2)]^2=1/9$. The transmitted fraction is $8/9$. Reflection and transmission share the incident probability current.

#### Tunnelling through a finite barrier ($E<V_0$)

@ wide wbarrier | The barrier is a region of width $d$ and height $V_0$. The particle energy $E$ is lower than $V_0$. There are three regions. Region I is before the barrier. Region II is inside it. Region III is after it.

Inside the barrier $E-V_0<0$, so $\psi''=+\kappa^2\psi$ with $\kappa=\sqrt{2m(V_0-E)}/\hbar$. The solutions of $\psi''=+\kappa^2\psi$ are not waves. They are rising and falling exponentials, $e^{\pm\kappa x}$. Hence the wave **decays** in region II.

@ cue barrier | **Tunnelling** is transmission through a finite region where $E<V(x)$. Inside that region the wave decays. A propagating wave can emerge beyond the far boundary.

**Write the waves.** Let $k=\sqrt{2mE}/\hbar$. Use an incident wave of amplitude $1$, and no wave that comes back from the right:

$$\begin{gathered}\psi_{\rm I}=e^{ikx}+r\,e^{-ikx},\\[4pt] \psi_{\rm II}=A\,e^{\kappa x}+B\,e^{-\kappa x},\\[4pt] \psi_{\rm III}=t\,e^{ikx}.\end{gathered}$$

**Match at $x=0$** (edge of region I and II):

$$\begin{gathered}1+r=A+B,\\[4pt] ik(1-r)=\kappa(A-B).\end{gathered}\tag{1}$$

**Match at $x=d$** (edge of region II and III):

$$\begin{gathered}A\,e^{\kappa d}+B\,e^{-\kappa d}=t\,e^{ikd},\\[4pt] \kappa\left(A\,e^{\kappa d}-B\,e^{-\kappa d}\right)=ik\,t\,e^{ikd}.\end{gathered}\tag{2}$$

**Solve for $A$ and $B$ from (2).** Add and subtract the two equations. Write $\tau=t\,e^{ikd}$:

$$\begin{gathered}A\,e^{\kappa d}=\frac{\tau}{2}\left(1+\frac{ik}{\kappa}\right),\\[4pt] B\,e^{-\kappa d}=\frac{\tau}{2}\left(1-\frac{ik}{\kappa}\right).\end{gathered}$$

**Eliminate $r$ from (1).** Add the first equation of (1) to $\kappa/(ik)$ times the second. The $r$ terms cancel:

$$2=A\left(1-\frac{i\kappa}{k}\right)+B\left(1+\frac{i\kappa}{k}\right).$$

Put in $A$ and $B$, and write $\Delta=\dfrac{k}{\kappa}-\dfrac{\kappa}{k}$. The products work out to $\left(1+\frac{ik}{\kappa}\right)\left(1-\frac{i\kappa}{k}\right)=2+i\Delta$ and $\left(1-\frac{ik}{\kappa}\right)\left(1+\frac{i\kappa}{k}\right)=2-i\Delta$. So

$$4=\tau\left[e^{-\kappa d}(2+i\Delta)+e^{\kappa d}(2-i\Delta)\right]$$

$$=\tau\left[4\cosh\kappa d-2i\Delta\sinh\kappa d\right].$$

$$\tau=t\,e^{ikd}=\frac{1}{\cosh\kappa d-\dfrac{i\Delta}{2}\sinh\kappa d}.$$

**Transmission.** Regions I and III have the same $k$, so $T=|t|^2=|\tau|^2$. Use $\cosh^2=1+\sinh^2$:

$$T=\frac{1}{\cosh^2\kappa d+\dfrac{\Delta^2}{4}\sinh^2\kappa d}$$

$$=\left[1+\left(1+\frac{\Delta^2}{4}\right)\sinh^2\kappa d\right]^{-1}.$$

Now $1+\dfrac{\Delta^2}{4}=\dfrac{(k^2+\kappa^2)^2}{4k^2\kappa^2}$. With $k^2+\kappa^2=\dfrac{2mV_0}{\hbar^2}$ and $k^2\kappa^2=\dfrac{4m^2E(V_0-E)}{\hbar^4}$ this is $\dfrac{V_0^2}{4E(V_0-E)}$. Therefore

$$T=\left[1+\frac{V_0^2\sinh^2(\kappa d)}{4E(V_0-E)}\right]^{-1}.$$

**Thick barrier.** For $\kappa d\gg1$, $\sinh\kappa d\approx e^{\kappa d}/2$, and the $1$ in the bracket is small compared with the second term:

$$T\approx\frac{16E(V_0-E)}{V_0^2}\,e^{-2\kappa d}.$$

The factor $e^{-2\kappa d}$ is the square of the decaying amplitude $e^{-\kappa d}$ across the width $d$.

Compare this with an upward step that stays above $E$ forever. A decaying tail also appears there. But no wave leaves the far side, so the transmitted current is zero. Tunnelling needs a barrier of finite width, so the tail can reach the far boundary with a nonzero amplitude.

#### Scanning tunnelling microscope (STM)

@ wide wstm | Left: the tip is the sharp metal probe, above the sample (the surface being scanned). $d$ is the empty gap between them. $V$ is the small bias voltage, and the ammeter A reads the current $I$ across the gap. Right: because $I\propto T\propto e^{-2\kappa d}$, a tiny increase in $d$ sharply reduces $I$.

In a scanning tunnelling microscope, this strong dependence of current on gap width gives a sensitive measure of surface height. A bump of height $0.1\,\mathrm{nm}$ changes $d$ enough to alter $I$ by a large factor.

@ point check | At fixed energy and barrier height, divide the new transmission by the old one. The fixed prefactor cancels, leaving $T_{\rm new}/T_{\rm old}=e^{-2\kappa(d_{\rm new}-d_{\rm old})}$. Use matching length units for $d$ and $\kappa^{-1}$.

### Practice

1. A particle meets an upward step with $E=2V_0$. Find $k_2/k_1$, the reflection probability and the transmission probability.
2. At an upward step the matching conditions are $1+r=t$ and $k_1(1-r)=k_2t$. Take $k_2=3k_1$. Find $r$ and $t$, and check that $R+T=1$.
3. True or false: a particle with $E>V_0$ always passes a potential step. Give your reason with the formula for $R$.
4. A particle meets an upward step of height $V_0$ with $E=9V_0/8$. Find $R$ and $T$.
5. For a thick barrier with $\kappa=5\,\mathrm{nm}^{-1}$, the width increases by $0.20\,\mathrm{nm}$. By what factor does the transmission change? The prefactor stays fixed.
6. An electron has $V_0-E=1.0\,\mathrm{eV}$ at a barrier of width $0.50\,\mathrm{nm}$. Take $m=9.11\times10^{-31}\,\mathrm{kg}$, $\hbar=1.055\times10^{-34}\,\mathrm{J\,s}$ and $1\,\mathrm{eV}=1.602\times10^{-19}\,\mathrm J$. Find $\kappa$ and the factor $e^{-2\kappa d}$.
7. The energy of a particle is below the top of (a) a barrier of finite width and (b) a step that stays high for all $x>0$. In which case is there a transmitted current? Explain.
8. In a scanning tunnelling microscope $\kappa=11\,\mathrm{nm}^{-1}$. Find the change in the gap that makes the tunnelling current ten times larger. State whether the tip moves closer or farther.

## Confined electrons: well, nanosheet, nanodot

@ Nanoscience and Technology: A3, A4, A5, A6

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

@ example wellnum | Take an electron, $m=9.11\times10^{-31}\,\mathrm{kg}$, in a well of width $L=1.0\,\mathrm{nm}=1.0\times10^{-9}\,\mathrm m$. Put $h=6.626\times10^{-34}\,\mathrm{J\,s}$ into $h^2/8mL^2$ to get $6.02\times10^{-20}\,\mathrm J$. Divide by $1.602\times10^{-19}\,\mathrm{J/eV}$: $E_1=0.376\,\mathrm{eV}$. Then $E_2=4E_1=1.50\,\mathrm{eV}$ and $E_3=9E_1=3.38\,\mathrm{eV}$.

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

#### An electron trapped in a nanosheet, derived

@ cue c-sheet | A **nanosheet** is a very thin layer. Its thickness $t$ along $z$ is a few nanometres, and its sides along $x$ and $y$ are very large. The electron is confined along $z$ and free along $x$ and $y$.

@ wide wsheet | Look at the three directions. The two long arrows lie in the sheet: the electron moves freely along them. The short arrow crosses the thickness $t$: the electron is trapped along it.

**Set up.** Take $V=0$ for $0<z<t$ and $V\to\infty$ outside that range. Inside the sheet

$$-\frac{\hbar^2}{2m}\left(\frac{\partial^2\psi}{\partial x^2}+\frac{\partial^2\psi}{\partial y^2}+\frac{\partial^2\psi}{\partial z^2}\right)=E\,\psi.$$

**Separate.** Put $\psi=X(x)\,Y(y)\,Z(z)$ and divide by $XYZ$:

$$-\frac{\hbar^2}{2m}\left(\frac{X''}{X}+\frac{Y''}{Y}+\frac{Z''}{Z}\right)=E_x+E_y+E_z=E.$$

Each ratio depends on one variable only, so each term is a constant by itself.

**The confined direction.** $-\dfrac{\hbar^2}{2m}Z''=E_zZ$ with $Z(0)=Z(t)=0$. This is the infinite well of width $t$, so

$$\begin{gathered}Z=\sqrt{\frac2t}\,\sin\frac{n_z\pi z}{t},\qquad E_z=\frac{n_z^2h^2}{8mt^2},\\n_z=1,2,3,\ldots\end{gathered}$$

**The free directions.** $-\dfrac{\hbar^2}{2m}X''=E_xX$ with no walls. The solution is a travelling wave $X=e^{ik_xx}$. Differentiate twice: $X''=-k_x^2X$, so $E_x=\hbar^2k_x^2/2m$. The same holds for $y$. Because no boundary restricts them, $k_x$ and $k_y$ can take any value.

**Result.**

$$\psi=\sqrt{\frac2t}\,\sin\frac{n_z\pi z}{t}\;e^{ik_xx}\,e^{ik_yy},$$

$$E=\frac{n_z^2h^2}{8mt^2}+\frac{\hbar^2k_x^2}{2m}+\frac{\hbar^2k_y^2}{2m}.$$

The first term is discrete. The other two are continuous. So each value of $n_z$ starts a *sub-band* of closely spaced energies.

**Nanowire.** Confine $y$ and $z$ (both of width $t$) and leave only $x$ free. The same steps give two discrete terms and one free term:

$$E=\frac{h^2}{8mt^2}\left(n_y^2+n_z^2\right)+\frac{\hbar^2k_x^2}{2m}.$$

#### Zero-dimensional nanostructures and the other classes

@ cue dims | A **zero-dimensional nanostructure** has all three dimensions in the nanometre range, about $1$ to $100\,\mathrm{nm}$. The electron is confined in all three directions and has no direction of free motion. Its energy levels are discrete, like those of an atom. Quantum dots, nanodots and nanoparticles are examples. A silicon nanoparticle about $15\,\mathrm{nm}$ across is one.

@ cue d-classes | Name a nanostructure by counting the directions in which the electron can still move freely. **Two-dimensional** (a nanosheet, thin film or quantum well): confined in one direction, free in two. **One-dimensional** (a nanowire, nanorod or nanobelt): confined in two directions, free in one. **Zero-dimensional** (a quantum dot): confined in all three, free in none. Bulk material is three-dimensional.

Because $E\propto1/L^2$, a smaller dot has more widely spaced levels. All of its energies are discrete, because no direction is free.

@ point method | Light is emitted when an electron drops between two levels. The photon energy is the level difference, $E_{\rm photon}=hc/\lambda$. In convenient units, $\lambda\,(\mathrm{nm})=1240/E\,(\mathrm{eV})$.

#### Applications of the Schrödinger equation

The same equation, solved with different potentials, describes many nanoscale systems. Each application names a potential and gives a prediction.

1. Infinite well (particle in a 1D box): quantized energies $E_n=n^2h^2/8mL^2$ and a nonzero zero-point energy.
2. Potential step: partial reflection and transmission, even when $E>V_0$.
3. Finite barrier: tunnelling with $T\approx e^{-2\kappa d}$, the basis of the scanning tunnelling microscope.
4. 3D box: discrete, degenerate levels of a nanodot.
5. Confinement in one direction: sub-bands of a nanosheet.
6. Confinement in two directions: sub-bands of a nanowire.

@ point check | To name an application, state the potential $V$ and the result it predicts. "Particle in a box gives quantized energies $E_n\propto n^2/L^2$" is a complete answer. "Used in nanoscience" is not.

### Practice

1. An electron is in a one-dimensional infinite well of width $0.50\,\mathrm{nm}$. Take $h=6.626\times10^{-34}\,\mathrm{J\,s}$, $m=9.11\times10^{-31}\,\mathrm{kg}$ and $1\,\mathrm{eV}=1.602\times10^{-19}\,\mathrm J$. Find $E_1$ and $E_2$ in electronvolts.
2. The width of an infinite well is halved. By what factor does each energy level and each gap between levels change?
3. Show that $\psi=A\sin(2\pi x/L)$ in the well $0<x<L$ is normalized when $A=\sqrt{2/L}$. Which energy level does it describe?
4. An electron in an infinite well has $E_1=0.376\,\mathrm{eV}$. It drops from $n=2$ to $n=1$. Find the wavelength of the emitted photon.
5. An electron is in a nanosheet of thickness $2.0\,\mathrm{nm}$. Take $h^2/8mL^2=0.376\,\mathrm{eV}$ for $L=1.0\,\mathrm{nm}$. Find the lowest energy of the confined motion.
6. A nanosheet has thickness $1.0\,\mathrm{nm}$, so $h^2/8mt^2=0.376\,\mathrm{eV}$. An electron has $n_z=1$, $k_x=1.0\times10^9\,\mathrm{m^{-1}}$ and $k_y=0$. Take $\hbar=1.055\times10^{-34}\,\mathrm{J\,s}$ and $m=9.11\times10^{-31}\,\mathrm{kg}$. Find its total energy in electronvolts.
7. Starting from the three-dimensional Schrödinger equation, derive the energy of an electron in a nanowire that is confined in $y$ and $z$ (width $t$ each) and free along $x$.
8. For a nanosheet of thickness $1.0\,\mathrm{nm}$ with $h^2/8mt^2=0.376\,\mathrm{eV}$, find the energy gap between the bottoms of the $n_z=1$ and $n_z=2$ sub-bands.
9. Classify each as zero-, one-, two- or three-dimensional and give the number of confined directions: (a) a $5\,\mathrm{nm}$ silicon sphere; (b) a film $20\,\mathrm{nm}$ thick and millimetres wide; (c) a tube $2\,\mathrm{nm}$ across and $1\,\mu\mathrm m$ long; (d) a $1\,\mathrm{cm}$ copper cube.
10. For a cubic nanodot of side $L$, give the three lowest energy levels in units of $h^2/8mL^2$, with their quantum numbers and degeneracies.
11. A box has sides $L_x=L_y=L$ and $L_z=2L$. Find its two lowest energies in units of $h^2/8mL^2$ and state their quantum numbers.
12. Explain why a quantum dot has only discrete energies while a nanowire has continuous ranges of energy.
13. Name the application of the Schrödinger equation that explains the scanning tunnelling microscope. State the potential and the key result.
14. Write the time-independent Schrödinger equation in one and in three dimensions and say what each symbol means.
15. For a nanosheet, a nanowire and a nanodot, give the number of quantum numbers from confinement and the number of free directions.
16. Name two applications of the Schrödinger equation other than the infinite well. For each, give the potential and one prediction.

## Multistage amplifiers and the coupling capacitor

@ Electronics II: E1, E2

### Reading

@ point prerequisite | A single common-emitter stage has bias resistors $R_1$, $R_2$ and $R_E$, a collector load $R_C$, an input capacitor, and an emitter bypass capacitor $C_E$. A small signal at the base makes a larger, inverted signal at the collector. A capacitor has reactance $X_C=1/(2\pi fC)$: it blocks d.c. and passes a signal when $X_C$ is small.

#### Gain and the multistage amplifier

@ cue d-gains | The **gain** of an amplifier is the ratio of its output to its input. **Voltage gain** $A_v=V_{\rm out}/V_{\rm in}$, **current gain** $A_i=I_{\rm out}/I_{\rm in}$, and **power gain** $A_p=P_{\rm out}/P_{\rm in}$. Use r.m.s. values. Since $P=VI$ at each port, $A_p=A_vA_i$.

@ cue d-multistage | A **multistage transistor amplifier** contains more than one stage of amplification. The stages are connected in **cascade**: the output of the first stage feeds the input of the second, and so on. One stage cannot usually give enough gain, for example to raise a microphone signal of milliwatts to the watts a loudspeaker needs.

@ wide wcascade3 | Follow the signal through three stages with voltage gains $G_1$, $G_2$ and $G_3$. The input $V_S$ becomes $G_1V_S$, then $G_1G_2V_S$, then $G_1G_2G_3V_S$.

**Total gain, derived.** The output of the third stage is $G_1G_2G_3V_S$, so

$$G=\frac{G_1G_2G_3V_S}{V_S}=G_1\times G_2\times G_3.$$

The total gain is the product of the stage gains, not the sum. This assumes zero source resistance, no load on the last stage, and no loading of one stage by the input impedance of the next. In a real amplifier these effects make the total gain somewhat smaller than $G_1G_2G_3$.

@ cue d-vgain | A **single-stage amplifier** has one amplifying transistor stage. It is used when one stage gives enough gain. A multistage amplifier is used when it does not.

@ point method | "RC coupling is used for ___ amplification": choose **voltage** amplification. Transformer coupling is the choice for power amplification.

#### Coupling devices and the coupling capacitor

@ cue d-couplingdevice | A **coupling device** joins one stage to the next. It has two jobs: it transfers the a.c. output of one stage to the input of the next, and it isolates the d.c. conditions of one stage from the next. The multistage amplifier is named after its coupling.

@ cue c-ccap | A capacitor used to join one stage to the next is a **coupling capacitor** $C_C$. It has two functions. (1) It blocks d.c., so the d.c. conditions of one stage do not disturb the operating point of the next. (2) It passes the a.c. signal to the next stage with little loss or distortion.

**Why it does both.** $X_C=1/(2\pi fC)$. For d.c., $f=0$ and $X_C\to\infty$: an open circuit. For a signal with a large $C$, $X_C$ is small compared with the input resistance of the next stage, so almost all the signal arrives.

### Practice

1. A three-stage amplifier has stage voltage gains of $10$, $20$ and $15$. Find the overall gain. Give one reason why a real cascade has less gain than this product, and say how it differs from a single-stage amplifier.
2. A $10\,\mu\mathrm F$ coupling capacitor feeds a stage of input resistance $1\,\mathrm{k\Omega}$. Find its reactance for d.c. and at $50\,\mathrm{Hz}$. State the two functions of the capacitor.

## Decibels

@ Electronics II: E7, E8, E9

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

@ example x-dblog | A voltage gain of $50$ is $20\log_{10}50=20\times1.699=33.98\,\mathrm{dB}$. A power gain of $1000$ is $10\log_{10}1000=30\,\mathrm{dB}=3\,\mathrm{bel}$. A power gain of $46\,\mathrm{dB}$ is $4.6\,\mathrm{bel}$, so the ratio is $10^{4.6}\approx39\,800$.

### Practice

1. An amplifier delivers $2.0\,\mathrm W$ for an input of $5.0\,\mathrm{mW}$. Define the bel and the decibel, and find this power gain in both units.
2. Find the gain in decibels for (i) a voltage gain of $75$ and (ii) a power gain of $500$.
3. A voltage level rises by $2\,\mathrm{dB}$. Find the ratio of the new voltage to the old one, the percentage increase in voltage, and the percentage increase in power.

## Systems, coordinates and the equation of state

@ Thermodynamics: T1, T2, T3, T4

### Reading

#### System, surroundings, boundary

@ cue d-system | A **thermodynamic system** is whatever part of the Universe we select for study, such as a gas in a cylinder. Everything near it that can affect it is the **surroundings**. The **boundary** separates the two. It can be real or imaginary, and fixed or movable.

@ cue opensys | Classify a system by what can cross its boundary. An **open system** exchanges both matter and energy with its surroundings. A **closed system** exchanges energy (heat and work) but not matter. An **isolated system** exchanges neither matter nor energy.

@ wide wopensys | Three pans of hot water. The open pan loses steam and heat, so it is open. The pan with a clamped lid keeps its water but can still gain or lose heat, so it is closed. The sealed vacuum flask lets nothing in or out, so it is close to an isolated system.

#### Macroscopic coordinates

@ cue d-macro | A **macroscopic coordinate** is a large-scale quantity that describes the state of a system, such as pressure $p$, volume $V$, temperature $T$ or the amount of substance $n$. Macroscopic coordinates have four general characteristics. (1) They involve no special assumption about the structure of matter. (2) Only a few are needed. (3) They are suggested more or less directly by our senses. (4) In general they can be measured directly.

A microscopic description, in contrast, needs the position and velocity of every molecule, about $10^{23}$ numbers or more. In equilibrium, the macroscopic coordinates have fixed, definite values that do not depend on how the state was reached. They are functions of state.

@ cue d-extensive | **Extensive** variables scale with the size of the system, such as the mass, $V$ and the internal energy $U$. **Intensive** variables do not, such as $p$, $T$ and the density. Cut a box of gas in half with an imaginary plane. Each half has $V/2$ and $U/2$, but the same $p$ and $T$ as the whole.

@ cue d-macro | The terms **thermodynamic coordinates** and macroscopic coordinates are used for the same quantities: those that fix the thermodynamic state of a system.

@ wide wengine | The cylinder of an automobile engine contains a mixture of air and fuel vapour, and later burnt gases. A macroscopic description of this mixture needs only four quantities: the quantity and composition of the mixture, its volume (set by the piston position), its pressure, and its temperature.

#### Equation of state

@ cue d-eos | A hydrostatic system is a system of fixed mass and composition, such as a gas, that presses uniformly on its surroundings. In equilibrium, its $p$, $V$ and $T$ are linked by an **equation of state**, $f(p,V,T)=0$. So only two of them are independent. For an ideal gas the equation of state is $pV=nRT$, with $R=8.314\,\mathrm{J\,mol^{-1}\,K^{-1}}$.

@ cue d-statefn | A quantity with a definite value in each equilibrium state, whatever the history, is a **function of state**. $p$, $V$, $T$ and the internal energy $U$ are functions of state.

@ example hydro | Take $2.0\,\mathrm{mol}$ of ideal gas at $300\,\mathrm K$ in $0.050\,\mathrm{m^3}$. Then $p=nRT/V=2.0\times8.314\times300/0.050=9.98\times10^4\,\mathrm{Pa}$. Once $V$ and $T$ are set, $p$ is fixed.

The same law can be written $pV=Nk_BT$, where $N$ is the number of molecules and $k_B=1.38\times10^{-23}\,\mathrm{J\,K^{-1}}$.

### Practice

1. Classify each as an open, closed or isolated system, with a reason: (a) water boiling in an open pan; (b) a sealed pressure cooker on a flame; (c) coffee in an ideal sealed vacuum flask. Define the surroundings of the cooker.
2. Name the macroscopic coordinates that describe the gas in a bicycle pump whose outlet is sealed. State three general characteristics of such coordinates.
3. A box of gas is divided into two equal halves by an imaginary plane. State what happens to the mass, density, temperature, volume and internal energy of one half, and classify each as intensive or extensive.
4. Write the equation of state of an ideal gas. Find the pressure of $0.50\,\mathrm{mol}$ in $12\,\mathrm L$ at $290\,\mathrm K$ ($R=8.314\,\mathrm{J\,mol^{-1}\,K^{-1}}$).

## Heat, walls, equilibrium and the zeroth law

@ Thermodynamics: T5, T6, T7, T8

### Reading

#### Heat and temperature

@ cue c-heat | **Heat** is energy in transit from one body to another because of a temperature difference. A body does not "contain heat". It contains internal energy.

@ cue c-temperature | **Temperature** is the property that decides which way heat flows when two bodies are in thermal contact: from the higher temperature to the lower. Bodies with the same temperature exchange no net heat.

@ cue c-heat | The **heat capacity** $C$ of a body is the heat needed to raise its temperature by $1\,\mathrm K$, so $Q=C\,\Delta T$. The unit of $Q$ is the joule and the unit of $T$ is the kelvin.

#### Adiabatic and diathermic walls

@ cue walls | An **adiabatic wall** (adiathermal wall) lets no heat pass. It is a perfect thermal insulator, like a thick layer of foam. A **diathermic wall** lets heat pass freely, like a thin copper sheet. Two systems separated by a diathermic wall are in **thermal contact**.

Separate two gases by an adiabatic wall and each keeps its own temperature, however long you wait. Each can be changed only by work, for example by a moving piston. Separate them by a diathermic wall and heat flows from the hotter gas to the colder one until both reach the same temperature. A system enclosed entirely by adiabatic walls is thermally isolated.

#### Thermal and thermodynamic equilibrium

@ cue thermalize | A system is in **thermal equilibrium** when its macroscopic observables, such as pressure and temperature, have stopped changing with time. Two bodies in thermal contact are in thermal equilibrium with each other when there is no net heat flow between them, which means that they are at the same temperature. The approach to equilibrium, as energy is shared out, is called **thermalization**.

@ wide wthermalize | Two blocks are placed in thermal contact inside an insulating box. The hot block cools and the cold block warms. Both temperature curves level off at one common value. After that, nothing macroscopic changes: the pair has reached thermal equilibrium.

**Final temperature by heat balance.** The specific heat capacity $c$ is the heat needed to raise $1\,\mathrm{kg}$ by $1\,\mathrm K$, so a mass $m$ changing by $\Delta T$ exchanges $Q=mc\,\Delta T$. In an isolated pair, the heat lost by the hot body equals the heat gained by the cold body:

$$\begin{gathered}m_1c_1(T_1-T_f)=m_2c_2(T_f-T_2)\\\Longrightarrow\quad T_f=\frac{m_1c_1T_1+m_2c_2T_2}{m_1c_1+m_2c_2}.\end{gathered}$$

@ cue d-equil3 | Thermodynamic equilibrium includes three conditions. **Thermal equilibrium** means equal temperature. **Mechanical equilibrium** means that pressures balance and no net force moves the boundary. **Chemical equilibrium** means that no net material transfer or reaction is driven by a difference in chemical potential (the quantity that makes particles move or react). For a stationary simple system without external gradients, the macroscopic variables then stay steady. Thermal equilibrium alone settles the question of heat flow.

@ point check | Equal temperature means zero net heat flow on thermal contact. A pressure difference can still drive the movement of a fluid through an open valve. When the valve remains closed, the partition can hold a pressure difference mechanically.

So the **condition for thermodynamic equilibrium** is that thermal, mechanical and chemical equilibrium all hold together. The condition for thermal equilibrium alone is equal temperature.

#### The zeroth law

@ cue zeroth | The **zeroth law of thermodynamics**: two systems that are each separately in thermal equilibrium with a third system are in thermal equilibrium with each other. The third system can be a thermometer. The law lets us define temperature: bodies in thermal equilibrium have the same temperature.

@ example equilibrium | Place a thermometer in thermal contact with body $A$ until it stabilizes. It gives $300\,\mathrm K$. The thermometer acts as body $C$. It later stabilizes at $300\,\mathrm K$ in contact with body $B$. So $A$ and $C$ are in equilibrium, and $B$ and $C$ are in equilibrium. If the measurement does not appreciably change either body, the zeroth law says $A$ and $B$ are in equilibrium. Bringing them into thermal contact produces no net heat flow.

### Practice

1. A cup of water at $350\,\mathrm K$ is dipped, sealed, into a lake at $290\,\mathrm K$. Which way does heat flow? Explain why it is wrong to say that the cup contains heat.
2. Gas $A$ at $300\,\mathrm K$ and gas $B$ at $350\,\mathrm K$ are separated (a) by a thick foam wall and (b) by a thin copper sheet. The pair is otherwise isolated. Describe the temperatures after a long time and name each wall.
3. Two tanks are at the same temperature but different pressures, with a closed valve between them. State which equilibrium condition holds between them, which does not, and what changes when the valve opens.
4. A thermometer reads $315\,\mathrm K$ after long contact with body $A$ and again after long contact with body $B$. State the zeroth law and what it lets you conclude about $A$ and $B$.

## Mass defect, binding energy and packing fraction

@ Nuclear and Particle Physics: U1

### Reading

@ point prerequisite | A nucleus has $Z$ protons and $N=A-Z$ neutrons. Both are called *nucleons*, and $A$ is the mass number. It is written $^A_ZX$. The *atomic mass unit* is one twelfth of the mass of a carbon-12 atom, $1\,\mathrm u=1.6605\times10^{-27}\,\mathrm{kg}$. By $E=mc^2$, $1\,\mathrm u$ is equivalent to $931.5\,\mathrm{MeV}$.

@ cue c-nucleus | Tables give **atomic** masses, which include the $Z$ electrons. Use $M_H=1.007825\,\mathrm u$ (the hydrogen atom: one proton and one electron) and $m_n=1.008665\,\mathrm u$ (the neutron). Then the electron masses cancel.

#### Mass defect

@ cue c-massdefect | The mass of a nucleus is always less than the total mass of its separate nucleons. The difference is the **mass defect**:

$$\Delta m=Z\,M_H+N\,m_n-M(A,Z),$$

where $M(A,Z)$ is the atomic mass.

@ wide wbalance | The same four nucleons on both pans. Loose, they weigh more. Bound into one nucleus, they weigh less. The missing mass left as energy when the nucleus formed.

#### Binding energy

@ cue c-binding | The **binding energy** $B$ of a nucleus is the energy released when it is formed from its separate nucleons. It equals the minimum energy needed to pull the nucleus apart into those nucleons.

$$B=\Delta m\,c^2,\qquad B\,(\mathrm{MeV})=\Delta m\,(\mathrm u)\times931.5.$$

**Why they are equal.** Energy is conserved. To separate the nucleus you must give back exactly the rest energy $\Delta m\,c^2$ that is missing.

**Significance.** A positive binding energy means the nucleus cannot fall apart into its nucleons without an energy supply. It measures how strongly the nucleus is held together, and differences in binding energy give the energy released in fusion and fission.

@ cue c-bea | The **binding energy per nucleon** $B/A$ is the average energy needed to remove one nucleon. It compares the stability of nuclei of different sizes.

@ example x-balance | Deuterium, $^2_1\mathrm H$, has $M=2.014102\,\mathrm u$. Then $\Delta m=1.007825+1.008665-2.014102=0.002388\,\mathrm u$. So $B=0.002388\times931.5=2.22\,\mathrm{MeV}$ and $B/A=1.11\,\mathrm{MeV}$.

#### Packing fraction

@ cue c-packing | The **packing fraction** compares the atomic mass with the mass number:

$$f=\frac{M(A,Z)-A}{A},$$

with $M$ in atomic mass units. It is often quoted multiplied by $10^4$.

A smaller (more negative) $f$ means a more stable nucleus. By definition $f=0$ for $^{12}\mathrm C$.

@ wide wpacking | Packing fraction against mass number. It is large and positive for the lightest nuclei, falls through zero near $A\approx16$, stays negative with a flat minimum for $60<A<80$, and becomes positive again beyond $A\approx180$. (The zero crossing near $16$ is the book's value on the older oxygen mass scale.)

@ point check | Mass defect and $M-A$ are different things. $\Delta m$ compares the nucleus with its own nucleons. $M-A$ compares it with the mass number and can be negative.

@ point method | Fill-in answers: when nucleons form a stable nucleus, binding energy is **released**. The minimum energy needed to pull a nucleus apart is its **binding energy**.

### Practice

1. The atomic mass of $^4_2\mathrm{He}$ is $4.002603\,\mathrm u$. Define mass defect, binding energy and packing fraction, and calculate all three ($M_H=1.007825\,\mathrm u$, $m_n=1.008665\,\mathrm u$, $1\,\mathrm u=931.5\,\mathrm{MeV}$).

## Calculating binding energy and nuclear density

@ Nuclear and Particle Physics: U2

### Reading

#### Method for the binding energy

1. Find $Z$ and $N=A-Z$.
2. Add $Z\,M_H+N\,m_n$.
3. Subtract the atomic mass to get $\Delta m$.
4. Multiply by $931.5\,\mathrm{MeV}$ for $B$, then divide by $A$ for $B/A$.

For carbon-12 the atomic mass is exactly $12\,\mathrm u$ by definition, so an exam question can leave it out.

@ example c-amu | Nitrogen-14 has $M=14.003074\,\mathrm u$, $Z=7$, $N=7$. $\Delta m=7(1.007825)+7(1.008665)-14.003074=0.112356\,\mathrm u$. So $B=104.7\,\mathrm{MeV}$ and $B/A=7.48\,\mathrm{MeV}$.

#### Nuclear radius and density

@ cue c-density | The radius of a nucleus follows the empirical rule $R=R_0A^{1/3}$ with $R_0\approx1.2\,\mathrm{fm}$, where $1\,\mathrm{fm}=10^{-15}\,\mathrm m$. The **nuclear density** is the nuclear mass divided by the volume $\tfrac43\pi R^3$.

**Density, derived.** The mass is about $A$ atomic mass units, $M\approx Au$. Since $R^3=R_0^3A$,

$$\rho=\frac{Au}{\tfrac43\pi R_0^3A}=\frac{3u}{4\pi R_0^3}.$$

The mass number cancels, so all nuclei have nearly the same density. With $u=1.6605\times10^{-27}\,\mathrm{kg}$ and $R_0=1.2\times10^{-15}\,\mathrm m$,

$$\rho=\frac{3\times1.6605\times10^{-27}}{4\pi\,(1.2\times10^{-15})^3}=2.3\times10^{17}\,\mathrm{kg\,m^{-3}}.$$

@ point method | "Estimate the binding energy of carbon-12 and its density": do the four steps for $B$, then quote $R=R_0A^{1/3}$ and calculate $\rho$. State the value of $R_0$ that you use.

### Practice

1. The atomic mass of $^{40}_{20}\mathrm{Ca}$ is $39.962591\,\mathrm u$. Find its binding energy, binding energy per nucleon, radius and nuclear density ($M_H=1.007825\,\mathrm u$, $m_n=1.008665\,\mathrm u$, $R_0=1.2\,\mathrm{fm}$, $1\,\mathrm u=931.5\,\mathrm{MeV}=1.6605\times10^{-27}\,\mathrm{kg}$).
