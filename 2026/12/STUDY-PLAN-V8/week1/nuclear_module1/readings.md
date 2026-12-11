# Nuclear and Particle Physics, Module 1: reading notes

## The nuclear atom and its constituents

@ Unit 1: N1, N2, N3

### Reading

#### From the plum pudding to the nucleus

By 1897 it was known that every atom contains electrons, which carry negative charge. An atom is neutral, so it must also contain an equal positive charge. The question was how that positive charge is arranged.

@ wide w-thomson | J. J. Thomson's model: the positive charge is spread through the whole atom like a pudding, and the electrons sit in it like raisins. The model explains why matter is neutral, but it fails for the scattering of alpha particles.

An *alpha particle* ($\alpha$) is a helium nucleus. Its charge is $+2e$ and its mass is about four times the mass of a hydrogen atom. Radioactive substances emit alpha particles with energies of a few MeV.

In 1911 Rutherford, Geiger and Marsden sent a beam of alpha particles at a thin gold foil and counted how many came out at each angle.

@ wide w-foil | The gold-foil experiment. Most alpha particles go straight through the foil. A few turn through small angles. About 1 in 8000 turns back through more than $90^\circ$.

**Observations.**

1. Most alpha particles went straight through the foil.
2. A smaller number turned through small angles.
3. A still smaller number, about 1 in 8000, came back through angles between $90^\circ$ and $180^\circ$.

**Conclusions.** Most of the atom is empty space, because most alpha particles pass through. An alpha particle can turn back only if it meets a very strong electric field, so the positive charge must be packed into a very small centre. Rutherford called this centre the **nucleus**. It holds all the positive charge and nearly all the mass of the atom, and its size is of the order of $10^{-14}\,\mathrm m$. Enough electrons move round it to make the atom neutral. In the Thomson model the positive charge is spread out, so the field is weak everywhere and no alpha particle can turn back.

@ point check | Rutherford's alpha particles were too slow to touch the nucleus. Faster alpha particles later showed departures from Coulomb's law at short distances. This was the first evidence of a separate nuclear force (see the reading on the nuclear force).

#### What is inside the nucleus?

Atomic masses are close to whole-number multiples of the hydrogen mass. This whole number $A$ is the *mass number*. The nuclear charge is $Ze$, where $Z$ is the *atomic number*, and $Z$ is about half of $A$ or less. Two hypotheses tried to explain both numbers.

@ cue c-pe | The **proton–electron hypothesis**: a nucleus contains $A$ protons, which give the mass, and $A-Z$ electrons, which cancel part of the charge so that the net charge is $Ze$. The atom then has $Z$ more electrons outside the nucleus.
@ check | Under this hypothesis, how many electrons would the $^{12}_6\mathrm C$ nucleus contain?

This hypothesis seemed to fit radioactivity: electrons inside could come out as beta particles, and 4 protons with 2 electrons could come out as an alpha particle. It fails for four reasons.

**1. Spin.** Protons and electrons each have spin $\tfrac12$. A system of an even number of spin-$\tfrac12$ particles has integral spin; an odd number gives half-integral spin. Nitrogen-14 would contain 14 protons and 7 electrons, which is 21 particles, so its spin would be half-integral. Measurements on nitrogen molecules show that the $^{14}\mathrm N$ nucleus has spin 1. The hypothesis gives the wrong spin.

**2. Binding and size.** An electron in the nucleus could only be held by the Coulomb attraction of the nuclear charge. Its binding energy would be about

$$E\approx-\frac{Ze^2}{4\pi\varepsilon_0 r},\qquad r=1.2A^{1/3}\,\mathrm{fm},\quad 1\,\mathrm{fm}=10^{-15}\,\mathrm m.$$

It is convenient to use $\dfrac{e^2}{4\pi\varepsilon_0}=1.44\,\mathrm{MeV\,fm}$ (this number is derived in the next reading).

@ example x-electron | Test the proton–electron hypothesis for a nucleus with $A=125$ and $Z=62$. Use $r=1.2A^{1/3}\,\mathrm{fm}$, $e^2/4\pi\varepsilon_0=1.44\,\mathrm{MeV\,fm}$ and $\hbar c=197\,\mathrm{MeV\,fm}$. For an electron of energy $E$ much larger than $0.511\,\mathrm{MeV}$, $pc\approx E$, so its reduced de Broglie wavelength is $\lambda=\hbar/p=\hbar c/E$.
@ check | What is the radius $r$ in fm?
@ check | About how large is the Coulomb binding $|E|$ in MeV?
@ check | What is $\lambda=\hbar c/E$ in fm?
@ check | Can the electron wave fit inside the nucleus? (yes or no)

**3. Magnetic moment.** The magnetic moment of an electron is about one *Bohr magneton* $\mu_B=e\hbar/2m_e$. A proton has a moment of the order of one *nuclear magneton* $\mu_N=e\hbar/2m_p$, and $\mu_B\approx1836\,\mu_N$. If electrons were inside, nuclear moments would be of the order of $\mu_B$. Measured nuclear moments are of the order of $\mu_N$, about a thousand times smaller.

**4. Beta decay.** Electrons that already sat in the nucleus would all come out with the same energy (a line spectrum). In beta decay the electron energies form a continuous spectrum, so a third particle must share the energy.

@ cue c-pn | The **proton–neutron hypothesis** (Heisenberg, 1932, after Chadwick discovered the neutron): a nucleus contains $Z$ protons and $N=A-Z$ neutrons. Protons and neutrons are together called **nucleons**. The neutron has no charge and a mass slightly greater than the proton mass. $Z$ electrons move outside the nucleus.
@ check | How many neutrons are in $^{238}_{92}\mathrm U$?

Facts that support it:

1. **Spin.** Both nucleons have spin $\tfrac12$. A nucleus with even $A$ has integral spin and one with odd $A$ has half-integral spin, with no exception. $^{14}\mathrm N$ has 14 nucleons and spin 1, as observed.
2. **Magnetic moment.** With no electrons inside, nuclear moments of the order of $\mu_N$ are expected, as observed.
3. **Confinement.** A heavy nucleon can be held in a small space. Take a nucleus with $R=0.6\times10^{-14}\,\mathrm m$, so $\Delta x=2R=1.2\times10^{-14}\,\mathrm m$. Then

   $$\Delta p\approx\frac{h}{\Delta x}=\frac{6.6\times10^{-34}}{1.2\times10^{-14}}=5.5\times10^{-20}\,\mathrm{kg\,m\,s^{-1}}.$$

   The relativistic energy is

   $$\begin{gathered}E^2=p^2c^2+m^2c^4\\=(5.5\times10^{-20}\times3\times10^8)^2\\+(1.67\times10^{-27}\times9\times10^{16})^2,\end{gathered}$$

   so $pc=1.65\times10^{-11}\,\mathrm J=103\,\mathrm{MeV}$, $mc^2=1.50\times10^{-10}\,\mathrm J=938\,\mathrm{MeV}$, and $E=\sqrt{103^2+938^2}\approx944\,\mathrm{MeV}$. The kinetic energy is $944-938\approx6\,\mathrm{MeV}$, a few MeV, which a nucleus can hold.
4. **Isotopes.** Atoms of one element can differ only in their number of neutrons.
5. **Beta decay.** A neutron changes into a proton, $n\to p+e^-+\bar\nu$; in $\beta^+$ decay a proton changes into a neutron, $p\to n+e^++\nu$. The electron is created at the moment of decay; it was never inside.

#### Names and symbols

@ cue c-zan | The **atomic number** $Z$ is the number of protons in the nucleus. The **mass number** $A$ is the total number of protons and neutrons. The **neutron number** is $N=A-Z$. A nucleus is written $^A_ZX_N$ or simply $^A_ZX$; $A$ can never be less than $Z$.
@ check | In $^{197}_{79}\mathrm{Au}$, which number is the mass number, and what is $N$?

Examples: nitrogen has $Z=7$; carbon-12 is $^{12}_{6}\mathrm C$ with 6 protons and 6 neutrons; uranium-235 is $^{235}_{92}\mathrm U$ with $N=143$. The nuclear charge is $+Ze$.

@ cue c-isotope | **Isotopes** are nuclei of one element: the same $Z$ but different $A$ (different $N$). They have the same chemistry. Hydrogen has $^1_1\mathrm H$, $^2_1\mathrm H$ (deuterium) and $^3_1\mathrm H$ (tritium). Stable isotopes do not decay ($^{14}\mathrm N$, $^{15}\mathrm N$; $^{12}\mathrm C$, $^{13}\mathrm C$); radioactive isotopes do ($^{14}\mathrm C$, $^{40}\mathrm K$, $^{60}\mathrm{Co}$).
@ check | Are $^{35}_{17}\mathrm{Cl}$ and $^{37}_{17}\mathrm{Cl}$ isotopes? (yes or no)

@ cue c-isobars | **Isobars** have the same mass number $A$ but different $Z$, for example $^{14}_{6}\mathrm C$ and $^{14}_{7}\mathrm N$.
@ check | Which is an isobar of $^{40}_{18}\mathrm{Ar}$? (a) $^{39}_{18}\mathrm{Ar}$ (b) $^{40}_{20}\mathrm{Ca}$ (c) $^{41}_{20}\mathrm{Ca}$ (d) $^{38}_{18}\mathrm{Ar}$

@ cue c-isotone | **Isotones** have the same neutron number $N$ but different $Z$, for example $^2_1\mathrm H$ and $^3_2\mathrm{He}$ (both $N=1$).
@ check | What neutron number do $^{15}_7\mathrm N$ and $^{16}_8\mathrm O$ share?

@ cue c-mirror | **Mirror nuclei** are a pair of isobars in which the numbers of protons and neutrons are interchanged, for example $^3_1\mathrm H$ ($Z=1$, $N=2$) and $^3_2\mathrm{He}$ ($Z=2$, $N=1$). For odd $A$ the two numbers differ by one.
@ check | Name the mirror partner of $^7_3\mathrm{Li}$ ($Z=3$, $N=4$).

@ point method | Fill-in answers: the nucleus consists of protons and neutrons (nucleons). In $^A_ZX$ the lower index $Z$ is the atomic number (proton number); the upper index $A$ is the mass number.

### Check answers

1. 6, since $A-Z=12-6$ electrons cancel part of the charge of 12 protons.
2. $r=1.2\times125^{1/3}=1.2\times5.0=6.0\,\mathrm{fm}$.
3. $62\times1.44/6.0\approx15\,\mathrm{MeV}$.
4. $197/15\approx13\,\mathrm{fm}$.
5. No: $13\,\mathrm{fm}$ is about twice the radius of $6\,\mathrm{fm}$, so the electron cannot be held there.
6. $N=238-92=146$.
7. 197 (the upper index) is $A$; $N=197-79=118$.
8. Yes: same $Z=17$, different $A$.
9. (b): same $A=40$, different $Z$.
10. $N=8$ for both, so they are isotones.
11. $^7_4\mathrm{Be}$ ($Z=4$, $N=3$).

### Practice

1. Explain, using its spin, why the $^{14}_7\mathrm N$ nucleus cannot contain 14 protons and 7 electrons. State what it does contain, and check that your answer gives the observed spin 1.
2. Sort these pairs into isotopes, isobars, isotones and mirror nuclei: (a) $^{12}_6\mathrm C$, $^{13}_6\mathrm C$; (b) $^{14}_6\mathrm C$, $^{14}_7\mathrm N$; (c) $^{13}_6\mathrm C$, $^{14}_7\mathrm N$; (d) $^{13}_6\mathrm C$, $^{13}_7\mathrm N$. Give one more example of isotopes.
3. For $^{56}_{26}\mathrm{Fe}$ name the indices 56 and 26, and find the numbers of protons, neutrons and nucleons.

## Rutherford scattering and the size of the nucleus

@ Unit 2: N4, N5, N6, N7, N8

### Reading

#### A useful constant

Nuclear energies are measured in MeV and distances in femtometres ($1\,\mathrm{fm}=10^{-15}\,\mathrm m$, also called the fermi). With $1\,\mathrm{MeV}=1.602\times10^{-13}\,\mathrm J$ the combination $e^2/4\pi\varepsilon_0$ becomes a simple number:

@ just
$$\begin{aligned}\frac{e^2}{4\pi\varepsilon_0}&=8.988\times10^{9}\,(1.602\times10^{-19})^2&&\why{values}\\&=2.307\times10^{-28}\,\mathrm{J\,m}&&\why{multiply}\\&=1.440\times10^{-15}\,\mathrm{MeV\,m}&&\why{J to MeV}\\&=1.44\,\mathrm{MeV\,fm}&&\why{m to fm}\end{aligned}$$
@ end

So the Coulomb potential energy of charges $q_1=z_1e$ and $q_2=z_2e$ at separation $r$ is $U=1.44\,z_1z_2/r$ MeV when $r$ is in fm.

#### Distance of closest approach

@ cue c-closest | An alpha particle (charge $ze=2e$) moves head-on towards a nucleus (charge $Ze$). As it comes closer, the repulsion slows it: kinetic energy changes into Coulomb potential energy. At one distance its kinetic energy becomes zero; then it turns back. This distance is the **distance of closest approach** $d$.
@ check | At the distance of closest approach, what is the kinetic energy of the alpha particle?

**Derivation.** Let the alpha particle have mass $m$, speed $v$ far away, and kinetic energy $K=\tfrac12mv^2$. Far away the potential energy is zero. At the turning point the speed is zero. Energy is conserved, so

$$\frac12mv^2=\frac{1}{4\pi\varepsilon_0}\frac{(ze)(Ze)}{d}\qquad(1)$$

and therefore

$$d=\frac{1}{4\pi\varepsilon_0}\frac{zZe^2}{K}=\frac{1.44\,zZ}{K/\mathrm{MeV}}\,\mathrm{fm}.\qquad(2)$$

@ wide p-rutherford | Head-on approach. The alpha particle stops at distance $d$ from the centre of the target nucleus and turns back. Other alpha particles pass at larger distances and are deflected less.

**Meaning.** In a head-on collision the alpha particle cannot get closer than the sum of the two radii without touching. As long as the scattering obeys Coulomb's law, the two do not touch, so $d$ is an upper limit on the nuclear radius. $d$ grows with $Z$ and falls as $K$ rises.

@ example p-rutherford | Alpha particles from radon have $v=1.6\times10^{7}\,\mathrm{m\,s^{-1}}$ and $m=4\times1.67\times10^{-27}\,\mathrm{kg}$. They move head-on towards a gold nucleus ($Z=79$). Use Eq. (2).
@ check | What is $K$ in MeV?
@ check | What is $d$ in fm?
@ check | If $K$ were doubled, what would $d$ become?

#### Force on an alpha particle near a nucleus

Coulomb's law gives the force between the alpha particle and the nucleus. The distance $r$ in the law is measured between the **centres**:

$$F=\frac{1}{4\pi\varepsilon_0}\frac{(2e)(Ze)}{r^2},\qquad a=\frac{F}{m_\alpha}.$$

If a distance is given from the **surface** of a nucleus of radius $R$, add the radius: $r=R+h$.

@ example p-force | An alpha particle is $10\,\mathrm{fm}$ from the centre of a silver nucleus ($Z=47$); $m_\alpha=6.64\times10^{-27}\,\mathrm{kg}$, $e=1.6\times10^{-19}\,\mathrm C$, $1/4\pi\varepsilon_0=8.988\times10^9\,\mathrm{N\,m^2\,C^{-2}}$.
@ check | What is the force $F$?
@ check | What is the acceleration, and which way does it point?
@ check | If the $10\,\mathrm{fm}$ had been measured from the surface of a nucleus of radius $5.7\,\mathrm{fm}$, what $r$ would you use?

#### The nuclear radius

Scattering of fast particles and other methods show that the radius depends on the mass number in a simple way.

@ cue c-radius | The **nuclear radius** follows the empirical formula $$R=R_0A^{1/3},\qquad R_0\approx1.2\,\mathrm{fm}$$ (values from $1.2$ to $1.4\,\mathrm{fm}$ are quoted, depending on the method). The formula is empirical: it comes from experiment, not from a theory.
@ check | By what factor does $R$ grow when $A$ grows eight times?

**What it means.** The volume is $\tfrac43\pi R^3=\tfrac43\pi R_0^3A$, so the volume is proportional to the number of nucleons. Each nucleon takes up the same volume, $\tfrac43\pi R_0^3\approx7.2\,\mathrm{fm^3}$, however large the nucleus is. Nucleons pack like drops of an incompressible liquid.

**Ratios.** For two nuclei the constant $R_0$ cancels:

$$\frac{R_1}{R_2}=\left(\frac{A_1}{A_2}\right)^{1/3}.$$

@ example c-radius | Compare silver-107 with aluminium-27, using $R_0=1.2\,\mathrm{fm}$ and $107^{1/3}=4.747$.
@ check | What is the radius of silver-107?
@ check | $A$ is about four times larger than for aluminium-27. How many times larger is $R$?

#### Why nuclei are so small compared with atoms

@ wide w-scale | If an atom were a large glass ball, its nucleus would be a speck at the centre. The radius of an atom is about $10^{-10}\,\mathrm m$ and that of a nucleus $10^{-15}$ to $10^{-14}\,\mathrm m$. The nuclear volume is about $10^{-15}$ of the atomic volume.

The size of a bound system is set by the force that holds it and by the mass of the bound particles.

1. **Electrons** are held by the Coulomb attraction of the nucleus. This force has a long range and is comparatively weak, and the electron mass is small. The quantum ground state then has the Bohr radius, $a_0=4\pi\varepsilon_0\hbar^2/m_ee^2=0.53\times10^{-10}\,\mathrm m$.
2. **Nucleons** are held by the nuclear force. It is about a hundred times stronger than the Coulomb force but acts only over a few fm (its *range*). A nucleon feels it only when it is within a few fm of other nucleons, and nucleons are about 1840 times heavier than electrons, so they can be held in a small space (see the confinement estimate in the previous reading). So the nucleus has a size of a few fm.

### Check answers

1. Zero: all of it has become Coulomb potential energy, and the particle turns back.
2. $K=\tfrac12(6.68\times10^{-27})(1.6\times10^7)^2=8.55\times10^{-13}\,\mathrm J=5.34\,\mathrm{MeV}$.
3. $d=1.44\times2\times79/5.34=42.6\,\mathrm{fm}$.
4. Half as large, $21.3\,\mathrm{fm}$, because $d\propto1/K$.
5. $F=8.988\times10^9\times2\times47\times(1.6\times10^{-19})^2/(10^{-14})^2=216\,\mathrm N$.
6. $a=216/6.64\times10^{-27}=3.3\times10^{28}\,\mathrm{m\,s^{-2}}$, away from the nucleus (repulsion).
7. $r=5.7+10=15.7\,\mathrm{fm}$, centre to centre.
8. $8^{1/3}=2$.
9. $R=1.2\times4.747=5.70\,\mathrm{fm}$.
10. $(107/27)^{1/3}=1.58$ times.

### Practice

1. Find the distance of closest approach of a $6.0\,\mathrm{MeV}$ alpha particle to a copper nucleus ($Z=29$). Use $e^2/4\pi\varepsilon_0=1.44\,\mathrm{MeV\,fm}$. Explain why this distance is an upper limit on the radius of the copper nucleus.
2. An alpha particle is $4.0\,\mathrm{fm}$ from the surface of a lead nucleus ($Z=82$, $R=7.1\,\mathrm{fm}$). Find the force on it and its acceleration ($m_\alpha=6.64\times10^{-27}\,\mathrm{kg}$, $e=1.6\times10^{-19}\,\mathrm C$, $1/4\pi\varepsilon_0=8.988\times10^9\,\mathrm{N\,m^2\,C^{-2}}$).
3. Write the empirical formula for the nuclear radius and say what each symbol means. Use it to find the volume taken up by one nucleon ($R_0=1.2\,\mathrm{fm}$).
4. The radius of $^{27}\mathrm{Al}$ is $3.6\,\mathrm{fm}$. Deduce the radius of $^{125}\mathrm{Te}$.
5. The radius of a hydrogen atom is $0.53\times10^{-10}\,\mathrm m$ and that of a proton $0.88\,\mathrm{fm}$. Find the ratio of their volumes, and explain why a nucleus is so much smaller than an atom.

## Mass, density and energy units

@ Unit 2: N9, N10

### Reading

#### The atomic mass unit

Nuclear masses are tiny in kilograms, so they are given in atomic mass units. One mole of $^{12}\mathrm C$ has mass $12\,\mathrm g$ and contains $N_A=6.022\times10^{23}$ atoms, so one atom has mass

$$m(^{12}\mathrm C)=\frac{12\times10^{-3}\,\mathrm{kg}}{6.022\times10^{23}}=1.9926\times10^{-26}\,\mathrm{kg}.$$

@ cue c-amu | The **atomic mass unit** is one twelfth of the mass of a carbon-12 atom: $$\begin{gathered}1\,\mathrm u=\frac{m(^{12}\mathrm C)}{12}\\=1.6605\times10^{-27}\,\mathrm{kg}.\end{gathered}$$ So a carbon-12 atom has mass exactly $12\,\mathrm u$.
@ check | How many atomic mass units make one gram? ($N_A=6.022\times10^{23}$)

In this unit $m_p=1.007276\,\mathrm u$, $m_n=1.008665\,\mathrm u$ and $m_e=0.000549\,\mathrm u$. The hydrogen atom has $M_H=1.007825\,\mathrm u$.

#### The electron volt

@ cue c-ev | The **electron volt** (eV) is the energy an electron gains when it is accelerated through a potential difference of one volt: $$\begin{gathered}1\,\mathrm{eV}=1.602\times10^{-19}\,\mathrm C\times1\,\mathrm V\\=1.602\times10^{-19}\,\mathrm J.\end{gathered}$$ Larger units are $1\,\mathrm{keV}=10^3\,\mathrm{eV}$ and $1\,\mathrm{MeV}=10^6\,\mathrm{eV}=1.602\times10^{-13}\,\mathrm J$.
@ check | An alpha particle (charge $2e$) is accelerated through $1\,\mathrm{kV}$. What energy does it gain, in keV?

Typical energies: a gas molecule at room temperature $0.025\,\mathrm{eV}$; visible photons $1.5$–$3.5\,\mathrm{eV}$; ionizing hydrogen $13.6\,\mathrm{eV}$; gamma and beta decay $0$–$3\,\mathrm{MeV}$; alpha decay $2$–$10\,\mathrm{MeV}$.

#### Energy equivalent of one atomic mass unit

By Einstein's relation $E=mc^2$ a mass has an energy equivalent.

@ example c-amu | Find the energy equivalent of $1\,\mathrm u=1.6605\times10^{-27}\,\mathrm{kg}$ with $c=2.998\times10^8\,\mathrm{m\,s^{-1}}$ and $1\,\mathrm{MeV}=1.602\times10^{-13}\,\mathrm J$.
@ check | What is $E=mc^2$ in joules?
@ check | What is it in MeV?
@ check | What is the energy equivalent of an electron, $0.000549\,\mathrm u$?

#### Density

@ cue c-density | The **nuclear density** is the mass of a nucleus divided by its volume: $\rho=M/\tfrac43\pi R^3$.
@ check | Is a heavy nucleus much denser than a light one? (yes or no)

**Density, derived.** A nucleus of mass number $A$ has mass $M\approx A\,\mathrm u$. With $R=R_0A^{1/3}$, $R^3=R_0^3A$, so

$$\rho=\frac{A\,\mathrm u}{\tfrac43\pi R_0^3A}=\frac{3\,\mathrm u}{4\pi R_0^3}.\qquad(1)$$

$A$ cancels: every nucleus has about the same density. With $R_0=1.2\,\mathrm{fm}$,

$$\rho=\frac{3\times1.6605\times10^{-27}}{4\pi(1.2\times10^{-15})^3}=2.29\times10^{17}\,\mathrm{kg\,m^{-3}}.$$

The textbook works out carbon-12 and gold-197 separately and gets $2.294\times10^{17}\,\mathrm{kg\,m^{-3}}$ for both. Atomic densities are $2.26\times10^3$ (carbon) and $1.92\times10^4\,\mathrm{kg\,m^{-3}}$ (gold), so nuclear matter is about $10^{14}$ times denser. Compressing 150 million cubic metres of water into $1\,\mathrm{cm^3}$ would give a density of this order; only neutron stars are as dense.

**From a measured radius.** If the radius $R_1$ of one nucleus is given, use it directly, $\rho=A_1\,\mathrm u/\tfrac43\pi R_1^3$, and find the radius of another nucleus from $R_2=R_1(A_2/A_1)^{1/3}$.

@ example c-density | The radius of $^{27}\mathrm{Al}$ is $3.6\,\mathrm{fm}$. Use it to find the nuclear density and the radius of $^{208}\mathrm{Pb}$ ($1\,\mathrm u=1.6605\times10^{-27}\,\mathrm{kg}$).
@ check | What is the density?
@ check | What is the radius of $^{208}\mathrm{Pb}$?

#### Charge

A nucleus with $Z$ protons has charge $+Ze$. Rutherford's experiments showed that the number of unit charges on a nucleus is about half its atomic weight, and that the proton is a hydrogen atom without its electron. The alpha particle is a helium atom without its two electrons, so its charge is $+2e$.

### Check answers

1. $6.022\times10^{23}\,\mathrm u$, since $12\,\mathrm g$ of carbon-12 is $N_A$ atoms of $12\,\mathrm u$.
2. $2\,\mathrm{keV}$: charge $2e$ times $1000\,\mathrm V$.
3. $1.6605\times10^{-27}\times(2.998\times10^8)^2=1.4924\times10^{-10}\,\mathrm J$.
4. $1.4924\times10^{-10}/1.602\times10^{-13}=931.5\,\mathrm{MeV}$.
5. $0.000549\times931.5=0.511\,\mathrm{MeV}$.
6. No: $A$ cancels in $\rho$, so all nuclei have about the same density.
7. $\rho=27\times1.6605\times10^{-27}/[\tfrac43\pi(3.6\times10^{-15})^3]=2.29\times10^{17}\,\mathrm{kg\,m^{-3}}$.
8. $3.6\times(208/27)^{1/3}=7.11\,\mathrm{fm}$.

### Practice

1. Starting from Avogadro's number $6.022\times10^{23}$ and the definition of the atomic mass unit, find $1\,\mathrm u$ in kg and its energy equivalent in MeV ($c=2.998\times10^8\,\mathrm{m\,s^{-1}}$, $1\,\mathrm{MeV}=1.602\times10^{-13}\,\mathrm J$). Then give the energy equivalent of an electron ($0.000549\,\mathrm u$).
2. The radius of the $^{16}\mathrm O$ nucleus is $3.0\,\mathrm{fm}$. Find its nuclear density and the radius of the $^{208}\mathrm{Pb}$ nucleus ($1\,\mathrm u=1.6605\times10^{-27}\,\mathrm{kg}$).

## Mass defect, binding energy and packing fraction

@ Unit 3: N11

### Reading

@ point prerequisite | A nucleus has $Z$ protons and $N=A-Z$ neutrons. Both are called *nucleons*, and $A$ is the mass number. It is written $^A_ZX$. The *atomic mass unit* is one twelfth of the mass of a carbon-12 atom, $1\,\mathrm u=1.6605\times10^{-27}\,\mathrm{kg}$. By $E=mc^2$, $1\,\mathrm u$ is equivalent to $931.5\,\mathrm{MeV}$.

@ cue c-nucleus | Tables give **atomic** masses, which include the $Z$ electrons. Use $M_H=1.007825\,\mathrm u$ (the hydrogen atom: one proton and one electron) and $m_n=1.008665\,\mathrm u$ (the neutron). Then the electron masses cancel.
@ check | Why use $M_H$, not $m_p$, with atomic masses?

#### Mass defect

@ cue c-massdefect | The mass of a nucleus is always less than the total mass of its separate nucleons. The difference is the **mass defect**: $$\Delta m=ZM_H+Nm_n-M(A,Z),$$ where $M(A,Z)$ is the atomic mass.
@ check | For a bound nucleus, is $\Delta m$ positive or negative?

@ wide wbalance | The same four nucleons on both pans. Loose, they weigh more. Bound into one nucleus, they weigh less. The missing mass left as energy when the nucleus formed.

#### Binding energy

@ cue c-binding | The **binding energy** $B$ of a nucleus is the energy released when it is formed from its separate nucleons. It equals the minimum energy needed to pull the nucleus apart into those nucleons.
@ check | A nucleus has $\Delta m=0.0100\,\mathrm u$. What is $B$?

$$B=\Delta m\,c^2,\qquad B\,(\mathrm{MeV})=\Delta m\,(\mathrm u)\times931.5.$$

**Why they are equal.** Energy is conserved. To separate the nucleus you must give back exactly the rest energy $\Delta m\,c^2$ that is missing.

**Significance.** A positive binding energy means the nucleus cannot fall apart into its nucleons without an energy supply. It measures how strongly the nucleus is held together, and differences in binding energy give the energy released in fusion and fission.

@ cue c-bea | The **binding energy per nucleon** $B/A$ is the average energy needed to remove one nucleon. It compares the stability of nuclei of different sizes.
@ check | A nucleus has $B=160\,\mathrm{MeV}$ and $A=20$. What is $B/A$?

@ example x-balance | Deuterium, $^2_1\mathrm H$, has atomic mass $M=2.014102\,\mathrm u$. Use $M_H=1.007825\,\mathrm u$, $m_n=1.008665\,\mathrm u$ and $1\,\mathrm u=931.5\,\mathrm{MeV}$.
@ check | What is $\Delta m$?
@ check | What is $B$?
@ check | What is $B/A$?

#### Packing fraction

@ cue c-packing | The **packing fraction** compares the atomic mass with the mass number: $$f=\frac{M(A,Z)-A}{A},$$ with $M$ in atomic mass units. It is often quoted multiplied by $10^4$.
@ check | $^{27}\mathrm{Al}$ has $M=26.981539\,\mathrm u$. What is $f\times10^4$?

A smaller (more negative) $f$ means a more stable nucleus. By definition $f=0$ for $^{12}\mathrm C$.

@ wide p-packing | Packing fraction against mass number. It is large and positive for the lightest nuclei, falls through zero near $A\approx16$, stays negative with a flat minimum for $60<A<80$, and becomes positive again beyond $A\approx180$. (The zero crossing near $16$ is the book's value on the older oxygen mass scale.)

@ point check | Mass defect and $M-A$ are different things. $\Delta m$ compares the nucleus with its own nucleons. $M-A$ compares it with the mass number and can be negative.

@ point method | Fill-in answers: when nucleons form a stable nucleus, binding energy is **released**. The minimum energy needed to pull a nucleus apart is its **binding energy**.

### Check answers

1. Each $M_H$ carries one electron, so the $Z$ electrons in $ZM_H$ cancel the $Z$ electrons in the atomic mass.
2. Positive: the nucleus weighs less than its free nucleons.
3. $0.0100\times931.5=9.32\,\mathrm{MeV}$.
4. $8.0\,\mathrm{MeV}$.
5. $1.007825+1.008665-2.014102=0.002388\,\mathrm u$.
6. $0.002388\times931.5=2.22\,\mathrm{MeV}$.
7. $2.22/2=1.11\,\mathrm{MeV}$.
8. $(26.981539-27)/27\times10^4=-6.84$.

### Practice

1. The atomic mass of $^4_2\mathrm{He}$ is $4.002603\,\mathrm u$. Define mass defect, binding energy and packing fraction, and calculate all three ($M_H=1.007825\,\mathrm u$, $m_n=1.008665\,\mathrm u$, $1\,\mathrm u=931.5\,\mathrm{MeV}$).

## Calculating binding energy and nuclear density

@ Unit 3: N12

### Reading

#### Method for the binding energy

1. Find $Z$ and $N=A-Z$.
2. Add $Z\,M_H+N\,m_n$.
3. Subtract the atomic mass to get $\Delta m$.
4. Multiply by $931.5\,\mathrm{MeV}$ for $B$, then divide by $A$ for $B/A$.

For carbon-12 the atomic mass is exactly $12\,\mathrm u$ by definition, so an exam question can leave it out.

@ example c-amu | Nitrogen-14 has atomic mass $M=14.003074\,\mathrm u$. Follow the four steps.
@ check | What is $\Delta m$?
@ check | What is $B$?
@ check | What is $B/A$?

#### Nuclear radius and density

The radius of a nucleus follows $R=R_0A^{1/3}$ with $R_0\approx1.2\,\mathrm{fm}$. As shown in the reading on mass and density, the mass number cancels in the density:

@ just
$$\begin{aligned}\rho&=\frac{A\,\mathrm u}{\tfrac43\pi R^3}&&\why{mass/volume}\\&=\frac{A\,\mathrm u}{\tfrac43\pi R_0^3A}&&\why{$R^3=R_0^3A$}\\&=\frac{3\,\mathrm u}{4\pi R_0^3}&&\why{$A$ cancels}\\&=2.3\times10^{17}\,\mathrm{kg\,m^{-3}}&&\why{$R_0=1.2$ fm}\end{aligned}$$
@ end

@ point method | "Estimate the binding energy of carbon-12 and its density": do the four steps for $B$, then quote $R=R_0A^{1/3}$ and calculate $\rho$. State the value of $R_0$ that you use.

### Check answers

1. $7(1.007825)+7(1.008665)-14.003074=0.112356\,\mathrm u$.
2. $0.112356\times931.5=104.7\,\mathrm{MeV}$.
3. $104.7/14=7.48\,\mathrm{MeV}$.

### Practice

1. The atomic mass of $^{40}_{20}\mathrm{Ca}$ is $39.962591\,\mathrm u$. Find its binding energy, binding energy per nucleon, radius and nuclear density ($M_H=1.007825\,\mathrm u$, $m_n=1.008665\,\mathrm u$, $R_0=1.2\,\mathrm{fm}$, $1\,\mathrm u=931.5\,\mathrm{MeV}=1.6605\times10^{-27}\,\mathrm{kg}$).

## The binding-energy curve and nuclear stability

@ Unit 3: N13

### Reading

@ point prerequisite | The *binding energy* $B$ of a nucleus is the energy needed to separate it into its free protons and neutrons. It equals the mass defect times $c^2$: $B=(ZM_H+Nm_n-M)c^2$, with atomic masses. The binding energy per nucleon is $B/A$.

#### The binding-energy curve

@ wide p-becurve | Binding energy per nucleon against mass number $A$. Sketch exactly this shape: a steep rise, peaks at $^4\mathrm{He}$, $^{12}\mathrm C$ and $^{16}\mathrm O$, a broad maximum near $8.8\,\mathrm{MeV}$, and a slow fall to $7.6\,\mathrm{MeV}$ at $A=238$.

**Salient features.**

1. Apart from a few nuclei, the points lie on a smooth curve.
2. For light nuclei ($A<12$), $B/A$ is small and rises quickly.
3. There are sharp peaks at $^4\mathrm{He}$, $^{12}\mathrm C$ and $^{16}\mathrm O$. These are more stable than their neighbours.
4. There is a flat maximum of about $8.8\,\mathrm{MeV}$ around $A\approx50$ to $60$ (the iron region). It falls slowly to $8.4\,\mathrm{MeV}$ at $A=140$; the average from $A=50$ to $140$ is about $8.5\,\mathrm{MeV}$.
5. Beyond $A\approx140$ the value falls slowly, to $7.6\,\mathrm{MeV}$ at $A=238$.

#### Binding energy and stability

@ cue c-stability | A nucleus with a larger **binding energy per nucleon** is more **stable**: more energy per particle is needed to take it apart. Total binding energy is not the test, because it grows with the number of nucleons.
@ check | Nucleus X has $B=1600\,\mathrm{MeV}$ and $A=200$; nucleus Y has $B=780\,\mathrm{MeV}$ and $A=90$. Which is more stable?

**Why the curve rises and falls (picture).** The nuclear force has a short range, so each nucleon attracts only its neighbours. In a small nucleus many nucleons are on the surface with few neighbours, so $B/A$ is low. In a large nucleus the long-range repulsion between all the protons grows, so $B/A$ falls again.

**Fusion.** Two light nuclei join into a heavier one with a larger $B/A$, and energy is released.

**Fission.** A heavy nucleus splits into two middle-sized ones with a larger $B/A$, and energy is released.

$$\text{energy released}=B_{\rm final}-B_{\rm initial}.$$

@ example x-becurve | Two deuterons ($B/A=1.11\,\mathrm{MeV}$) join into one $^4\mathrm{He}$ nucleus ($B/A=7.07\,\mathrm{MeV}$).
@ check | What is the total binding energy of the two deuterons?
@ check | What is the binding energy of $^4\mathrm{He}$?
@ check | How much energy is released?

### Check answers

1. Y: $B/A=8.67\,\mathrm{MeV}$ against $8.00\,\mathrm{MeV}$ for X, although X has the larger total $B$.
2. $2\times2\times1.11=4.44\,\mathrm{MeV}$.
3. $4\times7.07=28.3\,\mathrm{MeV}$.
4. $4\times(7.07-1.11)=23.8\,\mathrm{MeV}$, that is $28.28-4.44$.

### Practice

1. Sketch the binding-energy curve and mark its main features. A nucleus with $A=240$ and $B/A=7.6\,\mathrm{MeV}$ splits into two nuclei with $A=120$ and $B/A=8.5\,\mathrm{MeV}$. Find the energy released and say why this nucleus is less stable than its fragments.

## Neutron and proton separation energies

@ Unit 3: N14

### Reading

@ cue c-separation | The **neutron separation energy** $S_n$ is the minimum energy needed to remove the last neutron from a nucleus. The **proton separation energy** $S_p$ is the same for the last proton. $S_n$ is also called the binding energy of that neutron.
@ check | $B(A,Z)=100\,\mathrm{MeV}$ and $B(A-1,Z)=92\,\mathrm{MeV}$. What is $S_n$?

**Neutron, derived.** Start: $M(A,Z)$. End: the atom $M(A-1,Z)$ plus a free neutron. The energy that must be supplied is the gain in rest energy:

$$S_n=\big[M(A-1,Z)+m_n-M(A,Z)\big]c^2.$$

**Proton.** Removing a proton leaves element $Z-1$. The proton and one electron together make a hydrogen atom:

$$S_p=\big[M(A-1,Z-1)+M_H-M(A,Z)\big]c^2.$$

**In terms of binding energy.** Since $B=(ZM_H+Nm_n-M)c^2$, the free-particle masses cancel and

$$\begin{gathered}S_n=B(A,Z)-B(A-1,Z),\\S_p=B(A,Z)-B(A-1,Z-1).\end{gathered}$$

The neutron separation energy is not the same as $B/A$. $B/A$ is an average over all nucleons; $S_n$ belongs to the last one.

#### Units

$1\,\mathrm u=931.5\,\mathrm{MeV}$ and $1\,\mathrm{MeV}=1.602\times10^{-13}\,\mathrm J$. To give an answer in u, MeV and joules, find the mass difference first, multiply by $931.5$, then by $1.602\times10^{-13}$.

@ example x-separate | Find the separation energy of the last neutron of $^{13}_6\mathrm C$ ($M=13.003355\,\mathrm u$). Removing it leaves $^{12}\mathrm C$ ($12\,\mathrm u$ exactly); $m_n=1.008665\,\mathrm u$.
@ check | What is the mass difference in u?
@ check | What is $S_n$ in MeV?
@ check | What is $S_n$ in joules?

**Why separation energies matter.** $S_n$ is large when the neutron number $N$ is one of $8, 20, 28, \dots$ and drops sharply for the next neutron. For example $S_n=15.7\,\mathrm{MeV}$ for $^{16}\mathrm O$ ($N=8$) but $4.14\,\mathrm{MeV}$ for $^{17}\mathrm O$ ($N=9$). These jumps are one piece of evidence for nuclear shells (see the shell-model readings).

### Check answers

1. $S_n=100-92=8\,\mathrm{MeV}$.
2. $12+1.008665-13.003355=0.005310\,\mathrm u$.
3. $0.005310\times931.5=4.95\,\mathrm{MeV}$.
4. $4.95\times1.602\times10^{-13}=7.92\times10^{-13}\,\mathrm J$.

### Practice

1. The atomic masses are $^{16}_8\mathrm O=15.994915\,\mathrm u$ and $^{15}_7\mathrm N=15.000109\,\mathrm u$; $M_H=1.007825\,\mathrm u$. Define the proton separation energy and find it for $^{16}\mathrm O$ in u, MeV and joules.

## Angular momentum, parity and statistics

@ Unit 4: N15, N16

### Reading

#### Quantum numbers of one nucleon

Each nucleon in a nucleus is described by a wave function, which is labelled by quantum numbers, as for an electron in an atom.

- **Orbital quantum number** $\ell=0,1,2,3,4,5,6,\dots$, written $s, p, d, f, g, h, i,\dots$. The orbital angular momentum has magnitude $\sqrt{\ell(\ell+1)}\,\hbar$. Its component along a chosen axis is $m_\ell\hbar$ with $m_\ell=-\ell,\dots,+\ell$: $2\ell+1$ values.
- **Spin** $s=\tfrac12$ for protons and neutrons, magnitude $\sqrt{s(s+1)}\,\hbar$, with $m_s=\pm\tfrac12$.
- **Total angular momentum** $\vec j=\vec\ell+\vec s$, magnitude $\sqrt{j(j+1)}\,\hbar$. For $s=\tfrac12$ only $j=\ell+\tfrac12$ and $j=\ell-\tfrac12$ are possible; for $\ell=0$ only $j=\tfrac12$.
- **Radial quantum number** $n=1,2,3,\dots$ counts the levels with the same $\ell$: $1s$, $2s$, $3s$, … In a nuclear potential the energy is not fixed by $n$ alone, as it is in hydrogen.

#### Nuclear spin and coupling

@ cue c-spin | The **nuclear spin** $J$ (also written $I$) is the total angular momentum of the nucleus about its own axis, the vector sum of the $\vec j$ of all its nucleons. Its magnitude is $\sqrt{J(J+1)}\,\hbar$.
@ check | A nucleus has $J=1$. What is the magnitude of its spin?

There are two ways to add the angular momenta:

1. **L–S coupling** (light nuclei): the orbital momenta of all nucleons add to $\vec L$, the spins add to $\vec S$, and then $\vec J=\vec L+\vec S$.
2. **j–j coupling** (heavy nuclei): for each nucleon $\vec j_i=\vec\ell_i+\vec s_i$ first, and then $\vec J=\sum\vec j_i$.

**Rules from experiment.** Nuclei come in three forms, according to whether $Z$ and $N$ are even or odd.

@ cue c-ee | An **even–even nucleus** has even $Z$ and even $N$. Every proton and every neutron has a partner with opposite spin, so the spin of the nucleus is $J=0$, always.
@ check | What is $J$ for $^{24}_{12}\mathrm{Mg}$?

@ cue c-oddA | An **odd-$A$ nucleus** has one of $Z$, $N$ odd. One nucleon has no partner, so $J$ is half-integral ($\tfrac12,\tfrac32,\dots$).
@ check | Is $J$ for $^{25}_{12}\mathrm{Mg}$ integral or half-integral?

@ cue c-oo | An **odd–odd nucleus** has odd $Z$ and odd $N$. One proton and one neutron have no partner, so $J$ is integral ($1,2,\dots$).
@ check | Is $J$ for $^{6}_{3}\mathrm{Li}$ integral or half-integral?

#### Parity

@ wide w-parity | Space inversion sends every point $(x,y,z)$ to the opposite point $(-x,-y,-z)$ through the origin.

@ cue c-parity | **Parity** tells how a wave function behaves under space inversion, $(x,y,z)\to(-x,-y,-z)$. It has two forms.
@ check | Where does space inversion send the point $(1,-2,3)$?

@ cue c-evenpar | **Even parity** ($+$): $\psi(-x,-y,-z)=+\psi(x,y,z)$. The wave function is the same at a point and at the opposite point, for example $\psi=x^2$ or $\psi=e^{-r^2}$.
@ check | Is $\psi=e^{-r^2}$ even or odd?

@ cue c-oddpar | **Odd parity** ($-$): $\psi(-x,-y,-z)=-\psi(x,y,z)$. The wave function changes sign at the opposite point, for example $\psi=x$ or $\psi=z\,e^{-r^2}$.
@ check | Is $\psi=x\,e^{-r^2}$ even or odd?

**Why only $\pm1$.** Define the parity operator $\hat P$ by $\hat P\psi(x,y,z)=\psi(-x,-y,-z)$, and let $\hat P\psi=P\psi$, where the number $P$ is its *eigenvalue* (the number that the operator multiplies the function by).

@ just
$$\begin{aligned}\hat P^2\psi(x,y,z)&=\hat P\psi(-x,-y,-z)&&\why{invert once}\\&=\psi(x,y,z)&&\why{invert again}\\\hat P^2\psi&=P^2\psi&&\why{eigenvalue twice}\\P^2&=1,\quad P=\pm1&&\why{compare}\end{aligned}$$
@ end

Parity has no classical analogue.

For a particle with orbital quantum number $\ell$ (as in hydrogen) the parity is $P=(-1)^\ell$: even for $s, d, g$ states, odd for $p, f, h$ states. The parity of a system is the product of the parities of its parts, so an even number of odd-parity particles gives even parity. Parity is conserved in nuclear (strong) and electromagnetic processes; only weak interactions break it. For example, when an even-parity state emits a gamma ray, the product of the parities of the gamma ray and the final nucleus must be even.

#### Statistics: symmetric and antisymmetric wave functions

Identical particles cannot be told apart. Let $\psi(x_1,x_2)$ describe two identical particles, where $x_1$ and $x_2$ stand for all the coordinates (position and spin) of particles 1 and 2. Interchange them with an exchange operator $\hat P_{12}\psi(x_1,x_2)=\psi(x_2,x_1)$. Exchanging twice gives back the start, so, exactly as for parity, $\hat P_{12}^2=1$ and the eigenvalue is $+1$ or $-1$:

$$\psi(x_2,x_1)=\pm\psi(x_1,x_2).$$

@ wide x-exchange | Two identical particles change places. Nothing measurable may change, so the wave function can only stay the same or change sign.

@ cue c-boson | A wave function with $\psi(x_2,x_1)=+\psi(x_1,x_2)$ is **symmetric**. Particles with integral spin ($0,1,2,\dots$) have symmetric wave functions and are called **bosons**. They obey **Bose–Einstein statistics**: any number of them can be in the same state. Examples: photons, $\pi$ mesons, and nuclei with even $A$ such as $^2\mathrm H$, $^4\mathrm{He}$, $^{14}\mathrm N$.
@ check | Is the $^6\mathrm{Li}$ nucleus ($A=6$) a boson or a fermion?

@ cue c-fermion | A wave function with $\psi(x_2,x_1)=-\psi(x_1,x_2)$ is **antisymmetric**. Particles with half-integral spin ($\tfrac12,\tfrac32,\dots$) have antisymmetric wave functions and are called **fermions**. They obey **Fermi–Dirac statistics** and the **Pauli exclusion principle**. Examples: electrons, protons, neutrons, and nuclei with odd $A$.
@ check | Can two neutrons in one nucleus have all their quantum numbers equal? (yes or no)

**Building the two kinds.** Let one particle be in state $a$ and the other in state $b$, with single-particle wave functions $\psi_a$ and $\psi_b$. The product $\psi_a(x_1)\psi_b(x_2)$ is neither symmetric nor antisymmetric. The correct combinations are

$$\psi_S=\frac{1}{\sqrt2}\big[\psi_a(x_1)\psi_b(x_2)+\psi_a(x_2)\psi_b(x_1)\big],$$

$$\psi_A=\frac{1}{\sqrt2}\big[\psi_a(x_1)\psi_b(x_2)-\psi_a(x_2)\psi_b(x_1)\big].$$

Exchanging $x_1$ and $x_2$ leaves $\psi_S$ unchanged and changes the sign of $\psi_A$.

**Pauli principle, derived.** Put both fermions in the same state, $a=b$. Then the two terms of $\psi_A$ are equal and $\psi_A=0$: the state does not exist. Two identical fermions cannot be in the same quantum state. For bosons $\psi_S$ does not vanish, so they can share a state.

@ example x-exchange | A nucleus is made of $A$ nucleons, each of spin $\tfrac12$. An even number of spin-$\tfrac12$ particles gives integral spin; an odd number gives half-integral spin. Classify $^4\mathrm{He}$ and $^3\mathrm{He}$.
@ check | Is the spin of $^4\mathrm{He}$ integral or half-integral, and is it a boson or a fermion?
@ check | The same for $^3\mathrm{He}$.

### Check answers

1. $\sqrt{1\times2}\,\hbar=\sqrt2\,\hbar$.
2. $J=0$: $Z=12$ and $N=12$ are both even.
3. Half-integral: $A=25$ is odd ($N=13$).
4. Integral: $Z=3$ and $N=3$ are both odd (measured $J=1$).
5. To $(-1,2,-3)$.
6. Even: $r^2$ does not change when $(x,y,z)\to(-x,-y,-z)$.
7. Odd: $x$ changes sign and $e^{-r^2}$ does not.
8. A boson: six spin-$\tfrac12$ nucleons give integral spin.
9. No: neutrons are fermions, and the Pauli principle forbids it.
10. Integral (four nucleons): a boson.
11. Half-integral (three nucleons): a fermion.

### Practice

1. State whether each is a boson or a fermion and give the reason: a photon, a $\pi^+$ meson, a neutron, $^2_1\mathrm H$, $^3_2\mathrm{He}$, $^{16}_8\mathrm O$, $^{17}_8\mathrm O$.
2. Two identical particles occupy single-particle states $\psi_a$ and $\psi_b$. Write the symmetric and antisymmetric two-particle wave functions, show what happens to each when $a=b$, and say which kind of particle each describes.

## Magnetic dipole and electric quadrupole moments

@ Unit 4: N17, N18, N19

### Reading

#### Magnetic moment of a moving charge

@ cue c-magmoment | A charge moving in a loop is a current, and a current loop has a **magnetic dipole moment** $\mu=iA$ (current times area), directed along the axis of the loop.
@ check | A loop of area $2\,\mathrm{m^2}$ carries $3\,\mathrm A$. What is $\mu$?

**Derivation.** A charge $q$ of mass $m$ moves with speed $v$ in a circle of radius $r$. Its period is $T=2\pi r/v$, so the current is

$$i=\frac{q}{T}=\frac{qv}{2\pi r}.$$

The area is $A=\pi r^2$. Therefore

$$\mu=iA=\frac{qv}{2\pi r}\,\pi r^2=\frac{qvr}{2}=\frac{q}{2m}\,(mvr)=\frac{q}{2m}\,\ell,\qquad(1)$$

where $\ell=mvr$ is the orbital angular momentum. As vectors, $\vec\mu=g\,\dfrac{q}{2m}\vec\ell$, where the **g-factor** $g$ is $1$ for an orbit.

@ wide p-loop | A charge $q$ on a circular orbit of radius $r$. The current $i$ and the area $\pi r^2$ give a magnetic moment $\vec\mu$ along the axis, in the direction of $\vec\ell$ for a positive charge.

Angular momentum comes in units of $\hbar$, so write $\vec\ell=(\vec\ell/\hbar)\hbar$:

$$\vec\mu=g\,\frac{q\hbar}{2m}\,\frac{\vec\ell}{\hbar}.$$

@ cue c-magneton | For an electron the unit is the **Bohr magneton** $\mu_B=\dfrac{e\hbar}{2m_e}=9.27\times10^{-24}\,\mathrm{J\,T^{-1}}$. For nuclei the unit is the **nuclear magneton** $\mu_N=\dfrac{e\hbar}{2m_p}=5.05\times10^{-27}\,\mathrm{J\,T^{-1}}$, smaller by the factor $m_e/m_p=1/1836$.
@ check | What is the ratio $\mu_B/\mu_N$?

@ example x-moment | Evaluate both magnetons with $e=1.602\times10^{-19}\,\mathrm C$, $\hbar=1.0546\times10^{-34}\,\mathrm{J\,s}$, $m_p=1.6726\times10^{-27}\,\mathrm{kg}$ and $m_e=9.109\times10^{-31}\,\mathrm{kg}$.
@ check | What is $\mu_N$?
@ check | What is $\mu_B$?

#### Spin magnetic moments of the nucleons

Protons and neutrons also have spin, and spin gives an extra magnetic moment:

$$\vec\mu_s=g_s\,\mu_N\,\frac{\vec s}{\hbar}.$$

| Nucleon | orbital $g_\ell$ | spin $g_s$ | spin moment $g_s\times\tfrac12$ |
| --- | --- | --- | --- |
| proton | $1$ | $+5.586$ | $+2.793\,\mu_N$ |
| neutron | $0$ | $-3.826$ | $-1.913\,\mu_N$ |

The orbital motion of a neutron gives no moment ($g_\ell=0$) because the neutron has no charge. Yet the neutron has a spin magnetic moment of $-1.913\,\mu_N$. A particle with zero net charge can have a magnetic moment only if charge moves inside it, so the neutron has an internal structure of charged parts (these are quarks). The minus sign means the moment points opposite to the spin. The proton moment is also not $1\,\mu_N$, as it would be for a point charge.

The total magnetic moment of a nucleus is written $\vec\mu=g\,\mu_N\vec J/\hbar$, with $g$ the g-factor of the nucleus. In a nucleus with odd $A$, the paired nucleons cancel and the moment comes mainly from the one unpaired nucleon.

#### Electric quadrupole moment

@ cue c-quadrupole | The **electric quadrupole moment** $Q$ measures how far the charge distribution of a nucleus departs from a sphere. A spherical nucleus has $Q=0$.
@ check | What is $Q$ for a spherical nucleus?

**Derivation.** Put the origin at the centre of mass of the nucleus. A part $e$ of the nuclear charge sits at position $\vec r\,'$. The potential at a point $P$ outside, at position $\vec r$, is

$$\begin{gathered}V=\frac{1}{4\pi\varepsilon_0}\frac{e}{|\vec r-\vec r\,'|},\\ |\vec r-\vec r\,'|=\left[r^2+r'^2-2rr'\cos\theta\right]^{1/2},\qquad(2)\end{gathered}$$

where $\theta$ is the angle between $\vec r$ and $\vec r\,'$.

@ wide p-multipole | A charge $e$ at $\vec r\,'$ inside the nucleus and the field point $P$ at $\vec r$ outside. $\theta$ is the angle between the two directions.

**Expand.** Take $r$ out: $|\vec r-\vec r\,'|^{-1}=\dfrac1r(1+x)^{-1/2}$ with $x=\dfrac{r'^2}{r^2}-\dfrac{2r'}{r}\cos\theta$. Since $r'\ll r$, $x$ is small, and the binomial series gives $(1+x)^{-1/2}=1-\tfrac12x+\tfrac38x^2-\cdots$. Keep terms up to $(r'/r)^2$:

$$\begin{gathered}-\tfrac12x=\frac{r'}{r}\cos\theta-\frac12\frac{r'^2}{r^2},\\ \tfrac38x^2=\tfrac38\cdot\frac{4r'^2}{r^2}\cos^2\theta+\cdots=\frac32\frac{r'^2}{r^2}\cos^2\theta+\cdots\end{gathered}$$

Add the terms:

$$\begin{gathered}V=\frac{1}{4\pi\varepsilon_0}\bigg[\frac{e}{r}+\frac{er'\cos\theta}{r^2}\\+\frac{e\,r'^2}{r^3}\left(\frac32\cos^2\theta-\frac12\right)+\cdots\bigg].\qquad(3)\end{gathered}$$

**The three terms.** The first is the potential of a point charge. The second is a dipole term with electric dipole moment $er'\cos\theta$; for a nucleus the centre of charge is at the centre of mass, so this term vanishes. The third is the quadrupole term, which depends on $e\,r'^2(\tfrac32\cos^2\theta-\tfrac12)$. Summed over the whole charge, with $z=r'\cos\theta$ along the symmetry axis, this defines the quadrupole moment

$$eQ=\int\rho\,(3z^2-r'^2)\,dV.\qquad(4)$$

$Q$ has the unit of area; nuclear values are given in barns ($1\,\mathrm b=10^{-28}\,\mathrm m^2$).

A deformed nucleus has one of two forms.

@ cue c-prolate | A **prolate** nucleus is stretched along its symmetry axis, like a rugby ball or a cigar. Its quadrupole moment is positive, $Q>0$.
@ check | A nucleus has $Q=+2.8\,\mathrm b$. What is its shape?

@ cue c-oblate | An **oblate** nucleus is flattened along its symmetry axis, like a pumpkin or a discus. Its quadrupole moment is negative, $Q<0$. $Q=0$ means a sphere.
@ check | A nucleus has $a=5.8\,\mathrm{fm}$ along the axis and $b=6.2\,\mathrm{fm}$ across it. What is the sign of $Q$, and the shape?

@ wide p-shapes | The three shapes, with the symmetry axis $z$ vertical. Prolate: $Q>0$. Sphere: $Q=0$. Oblate: $Q<0$.

For a uniformly charged ellipsoid with semi-axis $a$ along the symmetry axis and $b$ across it, Eq. (4) gives

$$Q=\frac25Z\,(a^2-b^2),$$

positive when $a>b$ (prolate). In deformed nuclei the axes differ by about $20\%$. Nuclei with spin $J=0$ or $J=\tfrac12$ show no quadrupole moment. Nuclei with a magic number of protons or neutrons (see the shell model) are spherical, with $Q\approx0$.

@ example w-shapes | A nucleus with $Z=50$ is a uniformly charged ellipsoid with $a=6.3\,\mathrm{fm}$ along its symmetry axis and $b=5.9\,\mathrm{fm}$ across it. Use $Q=\tfrac25Z(a^2-b^2)$ and $1\,\mathrm b=100\,\mathrm{fm^2}$.
@ check | What is $a^2-b^2$?
@ check | What is $Q$ in barns?
@ check | What is the shape?

#### Properties of a nucleus at a glance

| Property | Statement |
| --- | --- |
| Constituents | $Z$ protons and $N=A-Z$ neutrons (nucleons) |
| Charge | $+Ze$ |
| Size | $R=R_0A^{1/3}$, $R_0\approx1.2\,\mathrm{fm}$; a few fm |
| Mass | about $A\,\mathrm u$, a little less than the mass of the nucleons |
| Density | $\rho\approx2.3\times10^{17}\,\mathrm{kg\,m^{-3}}$, the same for all nuclei |
| Binding energy | $B=\Delta m\,c^2$; $B/A\approx8\,\mathrm{MeV}$ for most nuclei |
| Spin | $J=0$ (even–even), half-integral (odd $A$), integral (odd–odd) |
| Magnetic moment | of the order of $\mu_N$ |
| Shape | spherical or slightly deformed; $Q>0$ prolate, $Q<0$ oblate |
| Parity, statistics | parity $\pm1$; boson if $A$ even, fermion if $A$ odd |

### Check answers

1. $\mu=iA=6\,\mathrm{A\,m^2}$.
2. $m_p/m_e\approx1836$.
3. $1.602\times10^{-19}\times1.0546\times10^{-34}/(2\times1.6726\times10^{-27})=5.05\times10^{-27}\,\mathrm{J\,T^{-1}}$.
4. $1.602\times10^{-19}\times1.0546\times10^{-34}/(2\times9.109\times10^{-31})=9.27\times10^{-24}\,\mathrm{J\,T^{-1}}$.
5. $Q=0$.
6. Prolate (stretched along the axis), since $Q>0$.
7. $a<b$, so $Q<0$: oblate.
8. $6.3^2-5.9^2=39.69-34.81=4.88\,\mathrm{fm^2}$.
9. $0.4\times50\times4.88=97.6\,\mathrm{fm^2}=0.98\,\mathrm b$.
10. Prolate, since $Q>0$.

### Practice

1. Calculate the nuclear magneton and the Bohr magneton and find their ratio. Use $g_s$ to find the spin magnetic moments of the proton and the neutron, and explain how a neutral particle can have a magnetic moment ($e=1.602\times10^{-19}\,\mathrm C$, $\hbar=1.0546\times10^{-34}\,\mathrm{J\,s}$, $m_p=1.6726\times10^{-27}\,\mathrm{kg}$, $m_e=9.109\times10^{-31}\,\mathrm{kg}$).
2. The $^{165}_{67}\mathrm{Ho}$ nucleus is modelled as a uniformly charged ellipsoid with semi-axis $a=7.5\,\mathrm{fm}$ along its symmetry axis and $b=6.5\,\mathrm{fm}$ across it. Find $Q$ in $\mathrm{fm^2}$ and in barns, and state the shape.
3. For $^{16}_8\mathrm O$ (atomic mass $15.994915\,\mathrm u$) list its constituents, charge, radius, density and binding energy per nucleon, and state its spin and its quadrupole moment with reasons ($M_H=1.007825\,\mathrm u$, $m_n=1.008665\,\mathrm u$, $R_0=1.2\,\mathrm{fm}$).

## The nuclear force

@ Unit 5: N20, N21, N22

### Reading

#### Why a new force is needed

Protons repel one another by the Coulomb force, and neutrons have no charge. Gravity attracts, but it is far too weak.

@ example x-saturation | Two protons are $1\,\mathrm{fm}$ apart. Use $1/4\pi\varepsilon_0=8.988\times10^9\,\mathrm{N\,m^2\,C^{-2}}$, $G=6.67\times10^{-11}\,\mathrm{N\,m^2\,kg^{-2}}$, $e=1.6\times10^{-19}\,\mathrm C$ and $m_p=1.67\times10^{-27}\,\mathrm{kg}$.
@ check | What is the Coulomb force $F_C$?
@ check | What is the gravitational force $F_G$?
@ check | About how many times weaker is gravity?

So a third force, the **nuclear force** (strong force), holds the nucleons. It must be stronger than the Coulomb repulsion between protons.

#### Characteristics of the nuclear force

@ cue c-shortrange | The nuclear force has a **short range**: it acts only when nucleons are within a few fermi of each other ($1$ to $3\,\mathrm{fm}$, about $10^{-15}\,\mathrm m$) and is zero beyond. If its range were larger than a nucleus, it would affect the forces between molecules, and no such effect is seen.
@ check | Do two nucleons $10\,\mathrm{fm}$ apart feel the nuclear force? (yes or no)

1. **Very strong.** It is about 137 times stronger than the electromagnetic force and about $10^{40}$ times stronger than gravity.
2. **Short range**, as above.
3. **Charge independent** (see below).
4. **Repulsive at very short distance.** Below about $0.5\,\mathrm{fm}$ the force becomes strongly repulsive (a *repulsive core*). Without it the nucleons would collapse to the size of the force range.
5. **Saturated** (see below).
6. **Non-central.** Coulomb and gravitational forces act along the line joining the two particles. The nuclear force also depends on the angle between the spins and that line (a *tensor* part).
7. **Spin dependent.** Two nucleons with parallel spins attract more strongly than two with antiparallel spins. (The deuteron is bound only with parallel spins, total spin 1.)
8. **Velocity dependent.** It depends on the relative speed of the nucleons.
9. **Exchange force.** It is carried by the exchange of particles (mesons) between nucleons; see the next reading.

@ wide p-nnpotential | Potential energy of two nucleons against their separation $r$. A steep repulsive core below about $0.5\,\mathrm{fm}$, a deep attractive well near $1\,\mathrm{fm}$, and zero beyond the range of about $2$–$3\,\mathrm{fm}$. The dashed curve is the Coulomb repulsion of two protons: only about $1\,\mathrm{MeV}$ here, but it falls slowly, as $1/r$.

@ cue c-chargeind | **Charge independence**: the nuclear force between two neutrons, between two protons and between a neutron and a proton is the same (apart from the Coulomb force between protons).
@ check | At the same distance, which nuclear force is larger: $n$–$n$ or $p$–$p$?

**Evidence from mirror nuclei.** $^3_1\mathrm H$ (1 proton, 2 neutrons) has $B=8.48\,\mathrm{MeV}$ and $^3_2\mathrm{He}$ (2 protons, 1 neutron) has $B=7.72\,\mathrm{MeV}$. $^3\mathrm H$ has one $n$–$n$ pair and two $n$–$p$ pairs; $^3\mathrm{He}$ has one $p$–$p$ pair and two $n$–$p$ pairs. The difference of $0.76\,\mathrm{MeV}$ is about the Coulomb repulsion of the two protons in $^3\mathrm{He}$. Once the Coulomb part is removed, the $n$–$n$ and $p$–$p$ forces are equal.

#### Saturation

@ cue c-saturation | **Saturation**: a nucleon attracts only the few nucleons next to it, not all the others. Adding nucleons beyond the nearest neighbours adds no more attraction to a given nucleon.
@ check | If every nucleon attracted every other one, $B/A$ would grow in proportion to what?

**Why the binding energy shows saturation.** Suppose every nucleon attracted every other one. A nucleus of $A$ nucleons has

$$\text{number of pairs}=\frac{A(A-1)}{2}\approx\frac{A^2}{2},$$

so the binding energy would grow roughly as $A^2$ and $B/A$ would grow as $A$. In fact $B/A$ is nearly constant, about $8\,\mathrm{MeV}$, from $A\approx20$ to $A=240$ (see the binding-energy curve). So $B\propto A$: each nucleon is bound by a fixed number of neighbours. The same short range explains the constant nuclear density: nucleons do not crowd closer in big nuclei.

@ wide x-saturation | In a packed nucleus each nucleon is joined only to the nucleons touching it. Nucleons further away do not pull on it.

@ point method | Fill-in answers: the range of the nuclear force is of the order of a few fermi ($10^{-15}\,\mathrm m$). Nuclear forces act appreciably only when nucleons are about $10^{-15}\,\mathrm m$ apart.

### Check answers

1. $8.988\times10^9\times(1.6\times10^{-19})^2/(10^{-15})^2=230\,\mathrm N$, repulsive.
2. $6.67\times10^{-11}\times(1.67\times10^{-27})^2/(10^{-15})^2=1.9\times10^{-34}\,\mathrm N$.
3. $230/1.9\times10^{-34}\approx10^{36}$ times.
4. No: $10\,\mathrm{fm}$ is beyond the range of a few fm.
5. Neither: they are equal; only the Coulomb force differs.
6. To $A$, because the number of pairs grows as $A^2/2$.

### Practice

1. The binding energies of the mirror nuclei $^{13}_6\mathrm C$ and $^{13}_7\mathrm N$ are $97.11\,\mathrm{MeV}$ and $94.11\,\mathrm{MeV}$. Estimate the difference in their Coulomb energies from $E_c=0.7\,Z(Z-1)/A^{1/3}\,\mathrm{MeV}$, compare it with the difference in binding energy, and say what this shows about the nuclear force.
2. $^4\mathrm{He}$ has $B=28.3\,\mathrm{MeV}$. If every nucleon attracted every other nucleon, the binding energy would be proportional to the number of nucleon pairs. Use this to predict $B$ for $^{40}\mathrm{Ca}$, compare it with the measured $342\,\mathrm{MeV}$, and explain the saturation property.
3. Find the Coulomb potential energy of two protons $2\,\mathrm{fm}$ apart (inside a nucleus) and $1.0\times10^{-10}\,\mathrm m$ apart (in a molecule), using $e^2/4\pi\varepsilon_0=1.44\,\mathrm{MeV\,fm}$. State the range of the nuclear force and explain why it plays no part in chemistry.

## Yukawa's meson theory of the nuclear force

@ Unit 5: N23

### Reading

#### Forces carried by exchanged particles

In quantum field theory, the Coulomb force between two charges arises because one charge emits a *virtual photon* and the other absorbs it. The photon has zero mass, and this gives the Coulomb force its infinite range.

@ cue c-exchange | In 1935 Yukawa proposed that the nuclear force is an **exchange force**: one nucleon emits a quantum and another nucleon absorbs it. Because the nuclear force has a short range, the exchanged quantum must have a non-zero mass.
@ check | What is the mass of the quantum exchanged in the Coulomb force, and what range does that give?

@ wide w-throw | Two nucleons bound by tossing a particle between them. The emitted quantum lives only for a short time before it is absorbed.

@ cue c-pion | The exchanged quanta are **$\pi$ mesons** (**pions**): a positive pion $\pi^+$, a neutral pion $\pi^0$ and a negative pion $\pi^-$. Charged pions have mass $139.6\,\mathrm{MeV}/c^2$ (about $273\,m_e$) and the neutral pion $135\,\mathrm{MeV}/c^2$. They were found in cosmic rays in 1947.
@ check | Which pion is exchanged between two protons?

#### The exchange processes

**Neutron–proton.** A neutron emits a $\pi^-$ and becomes a proton; the other proton absorbs it and becomes a neutron:

$$n\to p+\pi^-,\qquad \pi^-+p\to n.$$

Or a proton emits a $\pi^+$ and becomes a neutron; the neutron absorbs it and becomes a proton:

$$p\to n+\pi^+,\qquad \pi^++n\to p.$$

**Proton–proton and neutron–neutron.** A neutral pion is exchanged:

$$\begin{gathered}p\to p'+\pi^0,\quad \pi^0+p\to p'';\\ n\to n'+\pi^0,\quad \pi^0+n\to n''.\end{gathered}$$

Charge is conserved at every step. Because the same pions serve all three pairs, the theory also explains why the force is charge independent. A single nucleon emits and reabsorbs pions all the time, so it is surrounded by a cloud of pions.

@ wide p-yukawa | Exchange diagrams. Time runs upwards. Left: a neutron emits a $\pi^-$ and becomes a proton; the proton on the right absorbs it and becomes a neutron. Right: a $\pi^0$ passes between two protons.

#### Range and pion mass, derived

When a nucleon emits a pion of mass $m_\pi$, energy seems not to be conserved by $\Delta E=m_\pi c^2$. The uncertainty principle allows this, but only for a short time $\Delta t$:

$$\Delta E\,\Delta t\sim\hbar\quad\Rightarrow\quad\Delta t\sim\frac{\hbar}{m_\pi c^2}.\qquad(1)$$

In that time the pion, moving at nearly the speed of light, can travel at most

$$R=c\,\Delta t\sim\frac{\hbar}{m_\pi c}.\qquad(2)$$

This distance is the range of the force. A heavier exchanged particle gives a shorter range; a massless photon gives an infinite range. Turning Eq. (2) round,

$$m_\pi c^2=\frac{\hbar c}{R}.\qquad(3)$$

**The constant $\hbar c$.**

@ just
$$\begin{aligned}\hbar c&=1.0546\times10^{-34}\times2.998\times10^{8}&&\why{values}\\&=3.162\times10^{-26}\,\mathrm{J\,m}&&\why{multiply}\\&=1.973\times10^{-13}\,\mathrm{MeV\,m}&&\why{J to MeV}\\&=197.3\,\mathrm{MeV\,fm}&&\why{m to fm}\end{aligned}$$
@ end

@ example x-pion | Suppose the range of the force is $R=1.2\,\mathrm{fm}$. Use Eq. (3) with $\hbar c=197.3\,\mathrm{MeV\,fm}$, $m_ec^2=0.511\,\mathrm{MeV}$ and $\hbar=6.58\times10^{-22}\,\mathrm{MeV\,s}$. (Yukawa's own estimate was about $200$–$300\,m_e$; the measured pion mass is $273\,m_e$.)
@ check | What is $m_\pi c^2$?
@ check | How many electron masses is that?
@ check | For how long can the quantum exist?

@ point check | The pion of Yukawa's theory is a *virtual* particle: it exists only for the time $\Delta t$ allowed by the uncertainty principle. Free pions need an energy supply (for example a collision) to be created.

### Check answers

1. Zero (the photon), so the range is infinite.
2. $\pi^0$: charge is conserved at each vertex.
3. $197.3/1.2=164\,\mathrm{MeV}$.
4. $164/0.511=322\,m_e$.
5. $\Delta t=6.58\times10^{-22}/164=4.0\times10^{-24}\,\mathrm s$.

### Practice

1. Suppose the range of the nuclear force were $2.0\,\mathrm{fm}$. Estimate the mass of the exchanged particle in $\mathrm{MeV}/c^2$ and in electron masses, and the time for which it can exist ($\hbar c=197.3\,\mathrm{MeV\,fm}$, $\hbar=6.58\times10^{-22}\,\mathrm{MeV\,s}$, $m_ec^2=0.511\,\mathrm{MeV}$). Write the pion exchanges for an $n$–$p$ pair and for a $p$–$p$ pair.

## The liquid drop model and the semi-empirical mass formula

@ Unit 6: N24, N25, N26

### Reading

#### Nuclear models

The nuclear force is not known exactly, so the nucleus cannot be calculated from first principles as an atom can. Instead physicists build **nuclear models**: simple pictures that can be calculated and still keep the essential physics. A good model must explain properties already measured and predict new ones. Two kinds of model exist:

1. **Strong-interaction models.** The nucleons interact strongly, like molecules in a drop of liquid. Example: the liquid drop model.
2. **Independent-particle models.** Each nucleon moves almost freely in an average potential, like an electron in an atom. Example: the shell model.

#### The liquid drop model

@ cue c-ldm | The **liquid drop model** (Weizsäcker, 1935; developed by Bohr and Wheeler in 1939 for fission) treats the nucleus as a drop of incompressible, charged liquid.
@ check | Which property of a liquid matches the constant nuclear density?

@ wide w-drop | A water drop and a nucleus. Both have a constant density, a sharp surface, and particles that attract only their neighbours.

**Similarities between a liquid drop and a nucleus.**

1. The nuclear forces are like the forces that cause surface tension in a liquid.
2. Nucleons behave like the molecules in a drop.
3. Nuclear density does not depend on $A$, as the density of a liquid does not depend on the size of the drop.
4. The constant binding energy per nucleon is like the latent heat of vaporization: the energy to remove one molecule is the same for any drop.
5. Emission of particles from a nucleus is like evaporation of molecules from the surface.
6. Absorption of a bombarding particle by a nucleus is like condensation onto a drop.
7. The excitation energy of a nucleus is like the thermal vibration of the molecules.

**Assumptions.**

1. The nucleus consists of incompressible matter.
2. The nuclear force is the same for every nucleon.
3. The nuclear force saturates.
4. In equilibrium the nucleus is spherical under the strong attractive forces.

#### The semi-empirical mass formula

The mass of an atom is the mass of its parts minus the mass equivalent of its binding energy:

$$M(A,Z)=Z\,M_H+N\,m_n-\frac{B(A,Z)}{c^2}.\qquad(1)$$

The model builds $B$ from five terms:

$$B=B_1+B_2+B_3+B_4+B_5.\qquad(2)$$

@ wide p-semfterms | Binding energy per nucleon, term by term, for nuclei along the line of stability. The volume term is constant at $a_v$. The surface term takes most away in light nuclei, the Coulomb term in heavy nuclei, and the asymmetry term grows with the neutron excess. What is left is the binding-energy curve.

**Volume term $B_1$.**

@ cue c-volume | **Volume energy**: when a liquid drop of $N$ molecules evaporates, the energy needed is $B=LM_m N$ (latent heat times mass), so $B/N$ is the same for any drop, because each molecule interacts only with its nearest neighbours. In a nucleus the short-range force does the same. Since the volume is proportional to $A$, $$B_1=a_vA.$$
@ check | What is the volume term for $A=100$?

**Surface term $B_2$.**

@ cue c-surface | **Surface energy**: nucleons at the surface have fewer neighbours than those inside, so they are less tightly bound. The loss is proportional to the surface area $4\pi R^2=4\pi r_0^2A^{2/3}$: $$B_2=-a_sA^{2/3}.$$
@ check | What is the surface term for $A=64$ ($64^{2/3}=16$)?

@ example x-surface | Compare the surface term $a_sA^{2/3}$ with the volume term $a_vA$ ($a_s=16.8$, $a_v=15.5\,\mathrm{MeV}$) for $A=27$ and $A=216$. Note $27^{1/3}=3$ and $216^{1/3}=6$.
@ check | What fraction of the volume term does the surface term take for $A=27$?
@ check | And for $A=216$?
@ check | Which nuclei lose a larger share to the surface?

**Coulomb term $B_3$.** The only long-range force in a nucleus is the Coulomb repulsion between protons. Its energy is the work done to assemble the charge.

@ cue c-coulomb | **Coulomb energy**: every proton repels every other proton across the whole nucleus. This repulsion reduces the binding energy by the electrostatic energy of the nuclear charge.
@ check | What is the Coulomb term for a nucleus with one proton?

**Derivation: energy of a uniformly charged sphere.** Build a sphere of total charge $Q$ and radius $R$ shell by shell, with charge density $\rho=Q/\tfrac43\pi R^3$. When the sphere has reached radius $r$, it holds charge

$$q(r)=\rho\,\tfrac43\pi r^3=Q\frac{r^3}{R^3}.$$

@ wide p-sphere | Building the charged sphere. The sphere of radius $r$ already holds charge $q(r)$. A thin shell of thickness $dr$ and charge $dq$ is brought in from infinity.

The next shell, of thickness $dr$, has charge $dq=\rho\,4\pi r^2dr=3Q\,r^2dr/R^3$. Bringing it from infinity to the surface of the charged sphere takes work

$$\begin{gathered}dW=\frac{1}{4\pi\varepsilon_0}\frac{q(r)\,dq}{r}=\frac{1}{4\pi\varepsilon_0}\frac{Q r^3}{R^3}\cdot\frac{3Qr^2dr}{R^3}\cdot\frac1r\\=\frac{1}{4\pi\varepsilon_0}\frac{3Q^2}{R^6}r^4dr.\end{gathered}$$

Integrate from $0$ to $R$:

$$\begin{gathered}W=\frac{1}{4\pi\varepsilon_0}\frac{3Q^2}{R^6}\int_0^Rr^4dr=\frac{1}{4\pi\varepsilon_0}\frac{3Q^2}{R^6}\frac{R^5}{5}\\=\frac35\frac{Q^2}{4\pi\varepsilon_0R}.\qquad(3)\end{gathered}$$

**From the sphere to $Z$ protons.** With $Q=Ze$, $W=\tfrac35Z^2e^2/4\pi\varepsilon_0R$. This counts the self-energy of each single proton, $w=\tfrac35e^2/4\pi\varepsilon_0R$, which is not a repulsion between different protons. (A nucleus with one proton has no Coulomb repulsion.) Subtract $Z$ such terms:

$$\begin{gathered}B_3=-\left[\frac35\frac{Z^2e^2}{4\pi\varepsilon_0R}-Z\cdot\frac35\frac{e^2}{4\pi\varepsilon_0R}\right]\\=-\frac35\frac{Z(Z-1)e^2}{4\pi\varepsilon_0R}.\qquad(4)\end{gathered}$$

With $R=r_0A^{1/3}$:

$$\begin{gathered}B_3=-a_c\frac{Z(Z-1)}{A^{1/3}},\\ a_c=\frac35\frac{e^2}{4\pi\varepsilon_0r_0}=\frac{0.6\times1.44}{1.2}=0.72\,\mathrm{MeV}.\end{gathered}$$

Many books use $Z^2$ in place of $Z(Z-1)$; for large $Z$ the difference is small.

**Asymmetry term $B_4$.**

@ cue c-asym | **Asymmetry energy**: protons and neutrons fill two separate sets of energy levels, each level holding two nucleons of one kind (Pauli principle). For a fixed $A$, the lowest energy is reached with $N=Z$. Any neutron excess pushes nucleons into higher levels and lowers the binding energy.
@ check | What is the asymmetry term for $^{40}_{20}\mathrm{Ca}$?

@ wide w-asym | Two stacks of levels, one for protons and one for neutrons, two nucleons per level. With a neutron excess the neutron stack is filled higher.

**Derivation of the form.** Let the levels of each stack be equally spaced by $\Delta$, with two nucleons per level. Start from $N=Z=A/2$, both stacks filled to the same top energy. To make a neutron excess $N-Z=2k$ at the same $A$, take $k$ protons from the top $k/2$ proton levels and put them into the $k/2$ empty neutron levels above the neutron top.

**Step 1: the rise of one nucleon.** Number the moved proton levels $i=1,\dots,k/2$ down from the top, and the new neutron levels $1,\dots,k/2$ up from the top. Send the pair from proton level $i$ to neutron level $k/2+1-i$. It rises by $(i-1)\Delta$ to reach the top, then by $(k/2+1-i)\Delta$ above it: in total $(k/2)\Delta$, the same for every pair.

**Step 2: the total cost.**

$$\Delta E=k\times\frac{k}{2}\Delta=\frac{k^2\Delta}{2}=\frac{(N-Z)^2}{8}\,\Delta.$$

**Step 3: the dependence on $A$.** The depth of the nuclear potential is about the same for all nuclei, but a larger nucleus must hold more nucleons in it, so its levels lie closer together: $\Delta\propto1/A$. Therefore

$$B_4=-a_a\frac{(N-Z)^2}{A}=-a_a\frac{(A-2Z)^2}{A},$$

using $N-Z=A-2Z$.

**Pairing term $B_5$.**

@ cue c-pairing | **Pairing energy**: two protons, or two neutrons, in the same level pair up with opposite angular momenta and are bound a little more strongly. Nuclei with even $Z$ and even $N$ have all nucleons paired and gain extra binding; odd–odd nuclei have two unpaired nucleons and lose it.
@ check | What is the sign of $\delta$ for $^{10}_5\mathrm B$?

The numbers of stable nuclei show the effect:

| $Z$ | $N$ | stable nuclei |
| --- | --- | --- |
| even | even | 165 |
| even | odd | 55 |
| odd | even | 50 |
| odd | odd | 5 |

(The five stable odd–odd nuclei are $^2\mathrm H$, $^6\mathrm{Li}$, $^{10}\mathrm B$, $^{14}\mathrm N$ and $^{180}\mathrm{Ta}$.) The term is

$$B_5=\delta=\begin{cases}+a_pA^{-3/4}&\text{even }Z\text{, even }N\\0&\text{odd }A\\-a_pA^{-3/4}&\text{odd }Z\text{, odd }N.\end{cases}$$

**The formula.** Put the five terms into Eq. (2):

$$\begin{gathered}B(A,Z)=a_vA-a_sA^{2/3}-a_c\frac{Z(Z-1)}{A^{1/3}}\\-a_a\frac{(A-2Z)^2}{A}+\delta.\qquad(5)\end{gathered}$$

@ cue c-semf | Equation (5) is the **semi-empirical mass formula** (Weizsäcker, or Bethe–Weizsäcker, formula). "Semi-empirical" means that the form of each term comes from the model and the constants come from fitting measured masses.
@ check | Which part of the formula comes from fitting measured masses: the form of the terms, or the constants?

Fitted constants (textbook values):

$$\begin{gathered}a_v=15.5,\quad a_s=16.8,\quad a_c=0.7,\\ a_a=23.0,\quad a_p=34\ \text{MeV}.\end{gathered}$$

Putting Eq. (5) into Eq. (1) gives the mass:

$$\begin{gathered}M(A,Z)=ZM_H+(A-Z)m_n-\frac{1}{c^2}\Big[a_vA-a_sA^{2/3}\\-a_c\frac{Z(Z-1)}{A^{1/3}}-a_a\frac{(A-2Z)^2}{A}+\delta\Big].\qquad(6)\end{gathered}$$

**Binding energy per nucleon.** Divide Eq. (5) by $A$:

$$\begin{gathered}\frac BA=a_v-\frac{a_s}{A^{1/3}}-a_c\frac{Z(Z-1)}{A^{4/3}}\\-a_a\frac{(A-2Z)^2}{A^2}+\frac{\delta}{A}.\qquad(7)\end{gathered}$$

This explains the binding-energy curve: $B/A$ rises at small $A$ as the surface term $a_s/A^{1/3}$ shrinks, and falls at large $A$ as the Coulomb term grows.

#### Applications of the mass formula

1. It gives the masses and binding energies of nuclei, especially medium and heavy ones, to within about $1\%$.
2. It predicts the most stable isobar $Z_0$ for each mass number, and so which nuclei undergo $\beta^-$ or $\beta^+$ decay.
3. With mirror nuclei, it gives the nuclear radius from the Coulomb energy.
4. It shows which nuclei can emit alpha particles and why heavy nuclei can undergo fission.

#### Achievements and failures

**Achievements (merits).**

1. It predicts atomic masses and binding energies accurately.
2. It explains the emission of alpha and beta particles in radioactivity.
3. The compound-nucleus theory, based on this model, explains the basic features of fission.

**Failures (demerits).**

1. It does not explain the extra stability of nuclei with 2, 8, 20, 28, 50, 82 or 126 protons or neutrons (the magic numbers).
2. It does not explain the measured magnetic moments of many nuclei.
3. It does not explain nuclear spins.
4. It does not explain the excited states of most nuclei.
5. Its agreement with measured masses is poor for light nuclei.

@ point check | The model treats nucleons as a smooth fluid, so it can give only smooth trends. Effects of single nucleons, such as spin, magnetic moment and magic numbers, need the shell model.

### Check answers

1. Incompressibility: the density of a drop does not depend on its size.
2. $15.5\times100=1550\,\mathrm{MeV}$.
3. $-16.8\times16=-269\,\mathrm{MeV}$.
4. $16.8\times9/(15.5\times27)=0.36$, that is $36\%$.
5. $16.8\times36/(15.5\times216)=0.18$, that is $18\%$.
6. Light nuclei: more of their nucleons are on the surface.
7. Zero: $Z(Z-1)=0$, there is no pair of protons.
8. Zero, since $N=Z=20$.
9. Negative: $Z=5$ and $N=5$ are odd (odd–odd).
10. The constants $a_v$, $a_s$, $a_c$, $a_a$, $a_p$.

### Practice

1. List four similarities between a nucleus and a liquid drop. Use $R=R_0A^{1/3}$ to show that nuclear density does not depend on $A$, and name the property of a liquid that this matches.
2. Using $a_v=15.5$, $a_s=16.8$, $a_c=0.7$, $a_a=23.0$ and $a_p=34\,\mathrm{MeV}$, evaluate each of the five terms and the total binding energy and $B/A$ for $^{62}_{28}\mathrm{Ni}$. Compare with the measured $545.3\,\mathrm{MeV}$.
3. The measured binding energy of $^4_2\mathrm{He}$ is $28.3\,\mathrm{MeV}$. Use the mass formula (constants as in Question 2) to find $B$ for $^4\mathrm{He}$, compare, and use the result to state one merit and two demerits of the liquid drop model.

## Working with the mass formula

@ Unit 6: N27, N28, N29

### Reading

@ point prerequisite | The semi-empirical mass formula: $B=a_vA-a_sA^{2/3}-a_cZ(Z-1)A^{-1/3}-a_a(A-2Z)^2/A+\delta$, with $a_v=15.5$, $a_s=16.8$, $a_c=0.7$, $a_a=23.0$, $a_p=34\,\mathrm{MeV}$ and $\delta=+a_pA^{-3/4}$, $0$ or $-a_pA^{-3/4}$ for even–even, odd-$A$ and odd–odd nuclei.

#### Coulomb and surface energies from first principles

The Coulomb energy can be found directly from Eq. (4) of the previous reading, without $a_c$:

$$E_c=\frac35\,\frac{1}{4\pi\varepsilon_0}\,\frac{Z(Z-1)e^2}{R},\qquad R=R_0A^{1/3}.$$

Work in SI units and convert at the end ($1\,\mathrm{MeV}=1.6\times10^{-13}\,\mathrm J$), or use $e^2/4\pi\varepsilon_0=1.44\,\mathrm{MeV\,fm}$ with $R$ in fm.

The surface energy is $E_s=a_sA^{2/3}$. Some papers write the surface term as $a_3A^{2/3}$ with $a_3=-16.8\,\mathrm{MeV}$; the minus sign only says that the term reduces the binding energy.

@ example x-coulomb | For $^{208}_{82}\mathrm{Pb}$ find the Coulomb and surface energies, with $R_0=1.2\,\mathrm{fm}$, $e^2/4\pi\varepsilon_0=1.44\,\mathrm{MeV\,fm}$, $a_s=16.8\,\mathrm{MeV}$, $208^{1/3}=5.925$ and $208^{2/3}=35.1$.
@ check | What is $R$?
@ check | What is $E_c$?
@ check | What is $E_s$, and which loss is larger?

#### Binding energy from the formula, step by step

1. Write $Z$, $N$, $A$ and decide the pairing case (even–even, odd $A$, odd–odd).
2. Work out $A^{1/3}$, $A^{2/3}$ and $A^{3/4}$.
3. Find each term separately and keep its sign.
4. Add them; divide by $A$ for $B/A$.

@ example p-semfterms | Use the mass formula for $^{40}_{20}\mathrm{Ca}$, an even–even nucleus, with the textbook constants. Take $A^{1/3}=3.420$, $A^{2/3}=11.70$ and $A^{3/4}=15.91$. Keep the sign of each term.
@ check | What are the volume and surface terms?
@ check | What is the Coulomb term?
@ check | What is the asymmetry term?
@ check | What is the pairing term?
@ check | What are $B$ and $B/A$?

If an exam gives no masses, use the formula. If it gives atomic masses, use the mass defect.

#### Mirror nuclei and the nuclear radius

@ cue c-mirror | **Mirror nuclei** have the same odd $A$, with $Z$ and $N$ interchanged; one has $Z$ protons and $Z+1$ neutrons, the other $Z+1$ protons and $Z$ neutrons, so $A=2Z+1$.
@ check | For a mirror pair with $A=39$, what is $Z$ of the neutron-rich member?

**Mass difference, derived.** Call the proton-rich atom $Y$ ($Z+1$ protons, $Z$ neutrons) and the neutron-rich atom $X$ ($Z$ protons, $Z+1$ neutrons). From Eq. (1) of the previous reading,

$$\begin{gathered}M_Y-M_X=\big[(Z+1)M_H+Zm_n-B_Y/c^2\big]\\-\big[ZM_H+(Z+1)m_n-B_X/c^2\big]\\=(M_H-m_n)+\frac{B_X-B_Y}{c^2}.\end{gathered}$$

Now compare the terms of $B_X$ and $B_Y$:

1. Volume and surface terms: same $A$, so equal.
2. Asymmetry term: $(N-Z)^2=1$ for both, so equal.
3. Pairing term: $A$ is odd, so $\delta=0$ for both.
4. Coulomb term: different. $Y$ has $Z+1$ protons and $X$ has $Z$.

So $B_X-B_Y$ is just the extra Coulomb energy of $Y$:

$$\begin{gathered}\Delta E_c=\frac35\frac{e^2}{4\pi\varepsilon_0R}\big[(Z+1)Z-Z(Z-1)\big]\\=\frac35\frac{e^2}{4\pi\varepsilon_0R}\,2Z=\frac35\frac{e^2}{4\pi\varepsilon_0R}\,(A-1).\end{gathered}$$

Therefore the mass difference of the mirror atoms is

$$\begin{gathered}(M_Y-M_X)c^2=\frac35\frac{e^2}{4\pi\varepsilon_0}\frac{A-1}{r_0A^{1/3}}\\-(m_n-M_H)c^2,\qquad(1)\\ (m_n-M_H)c^2=0.782\,\mathrm{MeV}.\end{gathered}$$

**Radius from measured masses.** Rearrange Eq. (1):

$$\begin{gathered}\Delta E_c=(M_Y-M_X)c^2+0.782\,\mathrm{MeV},\\ R=\frac35\frac{e^2}{4\pi\varepsilon_0}\frac{A-1}{\Delta E_c}.\qquad(2)\end{gathered}$$

@ example c-mirror | The mirror atoms $^{13}_7\mathrm N$ ($M_Y=13.005739\,\mathrm u$) and $^{13}_6\mathrm C$ ($M_X=13.003355\,\mathrm u$). Use Eq. (2), $1\,\mathrm u=931.5\,\mathrm{MeV}$ and $13^{1/3}=2.351$.
@ check | What is $(M_Y-M_X)c^2$?
@ check | What is $\Delta E_c$?
@ check | What are $R$ and $r_0$?

@ point check | The proton-rich member of a mirror pair is always the heavier atom, by about 1 to $5\,\mathrm{MeV}$. If given data make it lighter, the data are misprinted: say so and state the values you use.

### Check answers

1. $1.2\times5.925=7.11\,\mathrm{fm}$.
2. $0.6\times82\times81\times1.44/7.11=807\,\mathrm{MeV}$ ($817\,\mathrm{MeV}$ with $Z^2$).
3. $16.8\times35.1=590\,\mathrm{MeV}$; the Coulomb loss is larger.
4. $+15.5\times40=+620.0\,\mathrm{MeV}$ and $-16.8\times11.70=-196.5\,\mathrm{MeV}$.
5. $-0.7\times20\times19/3.420=-77.8\,\mathrm{MeV}$.
6. Zero, since $A-2Z=0$.
7. $+34/15.91=+2.1\,\mathrm{MeV}$ (even–even).
8. $B=620.0-196.5-77.8+2.1=347.8\,\mathrm{MeV}$ ($347.9$ if the terms are not rounded), $B/A=8.70\,\mathrm{MeV}$, within $2\%$ of the value from the measured mass.
9. $A=2Z+1$, so $Z=19$ ($^{39}\mathrm K$; its partner is $^{39}\mathrm{Ca}$).
10. $0.002384\times931.5=2.221\,\mathrm{MeV}$.
11. $2.221+0.782=3.003\,\mathrm{MeV}$.
12. $R=0.6\times1.44\times12/3.003=3.45\,\mathrm{fm}$; $r_0=3.45/2.351=1.47\,\mathrm{fm}$.

### Practice

1. For $^{197}_{79}\mathrm{Au}$ calculate the Coulomb energy and the surface energy ($1/4\pi\varepsilon_0=8.99\times10^9\,\mathrm{N\,m^2\,C^{-2}}$, $e=1.6\times10^{-19}\,\mathrm C$, $R_0=1.2\,\mathrm{fm}$, $a_s=16.8\,\mathrm{MeV}$, $1\,\mathrm{MeV}=1.6\times10^{-13}\,\mathrm J$).
2. Use the mass formula to find the total binding energy of $^{16}_8\mathrm O$, $^{27}_{13}\mathrm{Al}$ and $^{138}_{56}\mathrm{Ba}$ ($a_v=15.5$, $a_s=16.8$, $a_c=0.7$, $a_a=23.0$, $a_p=34\,\mathrm{MeV}$).
3. The atomic masses of the mirror pair $^{11}_6\mathrm C$ and $^{11}_5\mathrm B$ are $11.011434\,\mathrm u$ and $11.009305\,\mathrm u$. Treat the difference in binding energy as a difference in Coulomb energy and find the nuclear radius and $r_0$ ($m_n-M_H=0.000840\,\mathrm u$, $1\,\mathrm u=931.5\,\mathrm{MeV}$, $e^2/4\pi\varepsilon_0=1.44\,\mathrm{MeV\,fm}$).

## Asymmetry, pairing and the most stable isobar

@ Unit 6: N30, N31, N32, N33

### Reading

#### Why heavy nuclei have more neutrons than protons

Two terms of the mass formula depend on how $A$ nucleons are shared between protons and neutrons:

1. The **asymmetry term** $-a_a(N-Z)^2/A$ is largest (zero loss) at $N=Z$. On its own it would make every nucleus have $N=Z$.
2. The **Coulomb term** $-a_cZ(Z-1)/A^{1/3}$ grows roughly as $Z^2$. On its own it would make nuclei with as few protons as possible.

In light nuclei the Coulomb term is small, so the asymmetry term wins and stable nuclei have $N\approx Z$ ($^4\mathrm{He}$, $^{12}\mathrm C$, $^{16}\mathrm O$, $^{40}\mathrm{Ca}$). The Coulomb energy grows as $Z^2/A^{1/3}$, faster than the nuclear attraction, which grows only as $A$ (saturation). In heavy nuclei it pays to replace some protons by neutrons: each neutron adds nuclear attraction without adding Coulomb repulsion. The asymmetry term limits how far this goes. So heavy stable nuclei have $N>Z$; for $^{238}\mathrm U$, $N/Z=146/92=1.59$.

@ cue c-nzline | The stable nuclei lie close to a curve in the $N$–$Z$ plane called the **line of stability**. It follows $N=Z$ for light nuclei and bends towards $N>Z$ for heavy ones.
@ check | Does $^{208}_{82}\mathrm{Pb}$ ($N=126$) lie above or below the line $N=Z$?

@ wide p-nzline | Neutron number against proton number. The dashed line is $N=Z$. The solid curve is the line of stability from the mass formula; heavy stable nuclei lie above $N=Z$.

**Importance of the asymmetry term.** Without it the mass formula would predict that the most stable nuclei are made almost only of neutrons. The term fixes the line of stability together with the Coulomb term, and explains why light stable nuclei have $N\approx Z$.

#### Why even–even nuclei are most stable

When two identical nucleons (two protons or two neutrons) occupy the same level with opposite angular-momentum components $+m$ and $-m$, their wave functions overlap strongly and the short-range attraction binds them extra tightly; the pair has spin 0. In an even–even nucleus every nucleon is paired. An odd-$A$ nucleus has one unpaired nucleon. An odd–odd nucleus has an unpaired proton and an unpaired neutron, which do not gain the pairing energy.

So the binding energy is largest for even–even nuclei and smallest for odd–odd ones. The difference between an even–even and an odd–odd nucleus of the same $A$ is

$$B_{ee}-B_{oo}=2\delta=2a_pA^{-3/4}.$$

This is why 165 stable nuclei are even–even but only 5 are odd–odd.

@ wide x-pairing | Like nucleons pair with opposite spins. A single nucleon left over has no partner and gains no pairing energy.

#### The most stable isobar, derived

@ cue c-stableisobar | Isobars have the same $A$. Among them, the **most stable isobar** is the one with the smallest atomic mass; the others decay towards it by $\beta^-$ or $\beta^+$ decay.
@ check | Isobar X has mass $26.981539\,\mathrm u$ and isobar Y $26.984341\,\mathrm u$. Which is more stable?

**Step 1: write the mass as a function of $Z$ at fixed $A$.** Take Eq. (6) of the liquid-drop reading, replace $Z(Z-1)$ by $Z^2$ (large $Z$), and expand the asymmetry term:

@ just
$$\begin{aligned}(A-2Z)^2&=A^2-4AZ+4Z^2&&\why{square}\\\frac{(A-2Z)^2}{A}&=A-4Z+\frac{4Z^2}{A}&&\why{divide by $A$}\end{aligned}$$
@ end

Then, with energies in place of masses ($Mc^2$),

$$\begin{gathered}M(A,Z)c^2=Z M_Hc^2+(A-Z)m_nc^2-a_vA\\+a_sA^{2/3}+a_c\frac{Z^2}{A^{1/3}}+a_aA-4a_aZ\\+4a_a\frac{Z^2}{A}-\delta.\end{gathered}$$

**Step 2: collect powers of $Z$.**

$$M(A,Z)c^2=\alpha A+\beta Z+\gamma Z^2-\delta,\qquad(1)$$

$$\begin{gathered}\alpha=m_nc^2-a_v+a_a+\frac{a_s}{A^{1/3}},\\ \beta=-4a_a-(m_n-M_H)c^2,\\ \gamma=\frac{4a_a}{A}+\frac{a_c}{A^{1/3}}.\end{gathered}$$

At fixed $A$, Eq. (1) is a parabola in $Z$: the **mass parabola**.

**Step 3: find its lowest point.** Differentiate with respect to $Z$ at constant $A$ and set the result to zero:

$$\begin{gathered}\left(\frac{\partial M}{\partial Z}\right)_A=\beta+2\gamma Z_0=0,\\ Z_0=-\frac{\beta}{2\gamma}=\frac{4a_a+(m_n-M_H)c^2}{2\left(\dfrac{4a_a}{A}+\dfrac{a_c}{A^{1/3}}\right)}.\qquad(2)\end{gathered}$$

**Step 4: simplify.** $(m_n-M_H)c^2=0.78\,\mathrm{MeV}$ is less than $1\%$ of $4a_a\approx92\,\mathrm{MeV}$; neglect it. Multiply the top and bottom by $A/4a_a$:

$$\begin{gathered}Z_0=\frac{4a_a}{\dfrac{8a_a}{A}+\dfrac{2a_c}{A^{1/3}}}=\frac{A}{2+\dfrac{a_c}{2a_a}\dfrac{A}{A^{1/3}}}\\=\frac{A}{2+\dfrac{a_c}{2a_a}A^{2/3}}.\qquad(3)\end{gathered}$$

With $a_c=0.7$ and $a_a=23.0\,\mathrm{MeV}$, $a_c/2a_a=0.0152$, so $Z_0=A/(2+0.0152A^{2/3})$. For small $A$ the term $0.0152A^{2/3}$ is small and $Z_0\approx A/2$ ($N=Z$); for large $A$ it grows and $Z_0<A/2$.

@ point check | Papers write the constants under other names: $a_3$ or $a_c$ for the Coulomb constant, $a_4$, $a_a$ or $a_{\rm sym}$ for the asymmetry constant. The ratio in Eq. (3) is always (Coulomb constant)/(2 × asymmetry constant) when the asymmetry term is written as $a_a(A-2Z)^2/A$.

@ example p-isobar-odd | Find the most stable isobar for $A=27$ with $Z_0=A/(2+0.0152A^{2/3})$.
@ check | What is $Z_0$?
@ check | Which nucleus is the most stable isobar?
@ check | How does $^{27}_{12}\mathrm{Mg}$ decay?

**Odd and even $A$.** For odd $A$, $\delta=0$ for every isobar, so there is one parabola and one stable isobar. For even $A$ the isobars alternate between even–even and odd–odd. They lie on two parabolas, the odd–odd one higher by $2\delta$. An even-$A$ chain can therefore have two stable even–even isobars, and the odd–odd isobar between them can decay either way.

@ example p-isobar-even | Find the most stable isobars for $A=64$ ($64^{2/3}=16.0$, $64^{3/4}=22.6$). The isobars are $^{64}_{28}\mathrm{Ni}$, $^{64}_{29}\mathrm{Cu}$ and $^{64}_{30}\mathrm{Zn}$. Measured masses put $^{64}\mathrm{Cu}$ $1.68\,\mathrm{MeV}$ above $^{64}\mathrm{Ni}$ and $0.58\,\mathrm{MeV}$ above $^{64}\mathrm{Zn}$.
@ check | What is $Z_0$?
@ check | How far above the even–even parabola is the odd–odd one?
@ check | Which isobars are stable, and how does $^{64}\mathrm{Cu}$ decay?

### Check answers

1. Above: $N>Z$.
2. X, the one with the smaller atomic mass; Y decays towards it.
3. $27/(2+0.0152\times9.00)=27/2.137=12.6$.
4. $Z=13$: $^{27}_{13}\mathrm{Al}$, the only stable nucleus with $A=27$.
5. By $\beta^-$, down the parabola towards $Z=13$.
6. $64/(2+0.0152\times16.0)=28.5$.
7. $2\delta=2\times34/22.6=3.0\,\mathrm{MeV}$.
8. $^{64}\mathrm{Ni}$ and $^{64}\mathrm{Zn}$ (even–even). $^{64}\mathrm{Cu}$ (odd–odd) is heavier than both, so it decays both ways: $\beta^-$ to Zn and $\beta^+$ to Ni.

### Practice

1. Use $Z_0=A/(2+0.0152A^{2/3})$ to find $Z_0$ and $N/Z$ for $A=20$ and $A=200$. Explain, in terms of the Coulomb and asymmetry energies, why light stable nuclei have $N\approx Z$ while heavy ones have $N>Z$.
2. Find the pairing energy $\delta=34A^{-3/4}\,\mathrm{MeV}$ for $A=100$ and the binding-energy difference between the even–even and odd–odd isobars. Explain why even–even nuclei are the most stable and why only five odd–odd nuclei are stable.
3. Derive Eq. (2) for $Z_0$ including the term $(m_n-M_H)c^2=0.78\,\mathrm{MeV}$, and show that neglecting this term changes $Z_0$ by less than $1\%$ for $A=100$ ($a_c=0.7$, $a_a=23.0\,\mathrm{MeV}$).
4. Find the most stable isobar for $A=75$ using $a_c=0.7\,\mathrm{MeV}$ and $a_a=23.0\,\mathrm{MeV}$, and name it.

## Magic numbers and the evidence for nuclear shells

@ Unit 7: N34

### Reading

#### Shells in atoms and nuclei

In an atom the electrons fill shells in order of energy, obeying the Pauli principle. Filled shells give the very stable inert gases, with 2, 10, 18, 36, 54 and 86 electrons; the chemistry of an atom is set by its few valence electrons outside the filled shells. Nuclei show the same kind of effect.

@ cue c-magic | **Magic numbers** are the numbers of protons or of neutrons, $$2,\ 8,\ 20,\ 28,\ 50,\ 82,\ 126,$$ for which a nucleus is unusually stable. They mark closed shells of nucleons, as the inert-gas numbers mark closed electron shells.
@ check | Is $Z=50$ magic? Which element is it?

@ cue c-doublymagic | A nucleus in which both $Z$ and $N$ are magic is **doubly magic**: $^4_2\mathrm{He}$, $^{16}_8\mathrm O$, $^{40}_{20}\mathrm{Ca}$, $^{48}_{20}\mathrm{Ca}$, $^{208}_{82}\mathrm{Pb}$. These are the most stable nuclei of their regions.
@ check | Is $^{132}_{50}\mathrm{Sn}$ ($N=82$) doubly magic? (yes or no)

@ wide w-shelves | Closed shells. Levels come in groups with large energy gaps between the groups. When a group is full, the next nucleon must go into a level above a gap, where it is loosely bound.

#### The evidence

In 1948 M. G. Mayer collected the experimental evidence for closed shells. The main items:

1. **Binding energy per nucleon.** $B/A$ jumps up at nucleon numbers 2, 8, 20, 28, 50, 82 and 126 ($^4\mathrm{He}$, $^{16}\mathrm O$ stand above the curve).
2. **Stable isotopes.** Elements with magic $Z$ have many stable isotopes: ${}_{19}\mathrm K$ 3, ${}_{20}\mathrm{Ca}$ 6, ${}_{21}\mathrm{Sc}$ 1; ${}_{49}\mathrm{In}$ 2, ${}_{50}\mathrm{Sn}$ 10, ${}_{51}\mathrm{Sb}$ 2; ${}_{81}\mathrm{Tl}$ 2, ${}_{82}\mathrm{Pb}$ 4, ${}_{83}\mathrm{Bi}$ 1.
3. **Stable isotones.** There are 5, 6 and 7 stable isotones for $N=20$, $50$ and $82$, against 0 or 1 for the neighbouring $N$.
4. **Abundance.** Nuclei with magic numbers are more abundant in the Earth, Sun, stars and meteorites: $^{16}\mathrm O$, $^{40}\mathrm{Ca}$, $^{118}\mathrm{Sn}$, $^{88}\mathrm{Sr}$, $^{89}\mathrm Y$, $^{90}\mathrm{Zr}$ ($N=50$), $^{138}\mathrm{Ba}$, $^{139}\mathrm{La}$, $^{140}\mathrm{Ce}$ ($N=82$), $^{208}\mathrm{Pb}$.
5. **Separation energy of the last neutron.** It is large for magic $N$ and drops sharply for the next neutron (table below).
6. **Neutron emitters.** Some nuclei with one neutron beyond a magic number emit a neutron spontaneously: $^{17}_8\mathrm O_9$, $^{87}_{36}\mathrm{Kr}_{51}$, $^{137}_{54}\mathrm{Xe}_{83}$.
7. **Radioactive series.** The four radioactive series end at $^{208}\mathrm{Pb}$, $^{206}\mathrm{Pb}$, $^{207}\mathrm{Pb}$ ($Z=82$) and $^{209}\mathrm{Bi}$ ($N=126$).
8. **Neutron capture.** Nuclei with magic $N$ have very small neutron-absorption cross-sections (for example $0.41$ for $N=20$ against $2.0$ and $12.0$ for $N=19$ and $21$, in the same units).
9. **Alpha decay.** Alpha-decay energies change smoothly with $A$ except near $Z=82$, $N=126$, where they jump: $^{212}\mathrm{Po}\to{}^{208}\mathrm{Pb}+\alpha$ releases $9\,\mathrm{MeV}$, but $^{210}\mathrm{Po}\to{}^{206}\mathrm{Pb}+\alpha$ only about $6\,\mathrm{MeV}$.
10. **Beta decay** shows similar jumps.
11. **Quadrupole moments.** Nuclei with a magic number of protons or neutrons have $Q\approx0$: they are spherical.

@ wide p-sn | Separation energy of the last neutron for oxygen and calcium isotopes (textbook Table 2.4). It is largest at the magic $N=8$, $20$ and $28$ and drops sharply for $N=9$, $21$ and $29$.

| Nucleus | $N$ | $S_n$ (MeV) | Nucleus | $N$ | $S_n$ (MeV) | Nucleus | $N$ | $S_n$ (MeV) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $^{15}\mathrm O$ | 7 | 13.2 | $^{39}\mathrm{Ca}$ | 19 | 13.3 | $^{47}\mathrm{Ca}$ | 27 | 7.3 |
| $^{16}\mathrm O$ | 8 | 15.7 | $^{40}\mathrm{Ca}$ | 20 | 15.7 | $^{48}\mathrm{Ca}$ | 28 | 9.9 |
| $^{17}\mathrm O$ | 9 | 4.14 | $^{41}\mathrm{Ca}$ | 21 | 8.4 | $^{49}\mathrm{Ca}$ | 29 | 5.1 |

**Significance.** A magic nucleus has a closed shell, so it is extra stable: it is hard to remove a nucleon from it, and hard to add one. The liquid drop model, which treats all nucleons alike, cannot explain this. The magic numbers are the main reason for building the shell model.

### Check answers

1. Yes: tin, which has 10 stable isotopes.
2. Yes: $Z=50$ and $N=82$ are both magic.

### Practice

1. The separation energies of the last neutron in $^{207}\mathrm{Pb}$, $^{208}\mathrm{Pb}$ and $^{209}\mathrm{Pb}$ are $6.74$, $7.37$ and $3.94\,\mathrm{MeV}$. Find which neutron number is magic and explain why $S_n$ drops after it. List three other pieces of evidence for magic numbers.

## The shell model: assumptions, potentials and spin–orbit coupling

@ Unit 7: N35, N36, N37

### Reading

#### The idea and its difficulty

@ cue c-shell | The **shell model** (independent-particle model) treats each nucleon as moving independently in an average potential, filling energy levels in order as electrons do in an atom. Closed shells give the magic numbers.
@ check | In the shell model, what does one nucleon move in?

Two differences from the atom make this surprising. First, an atom has an external centre of force, the nucleus; in a nucleus the nucleons themselves make the potential. Second, a nucleon is about as large as the distance between nucleons, so one would expect it to collide many times during each orbit. How can it move in a well-defined orbit?

@ cue c-pauli | **Pauli blocking** answers this. In a collision, two nucleons must change their energies. All levels below the top are full, so a nucleon could only move up to an empty level near the top, which needs more energy than a collision normally supplies. So the collision cannot happen, and the nucleons orbit as if they were transparent to each other.
@ check | Why can a collision not move a nucleon from a deep level to a nearby one?

@ wide w-pauli | Every seat in the lower rows is taken. A nucleon that is pushed has no free seat nearby, so it stays where it is.

#### Assumptions of the shell model

@ cue c-meanpot | The **mean potential** is the average pull of all the other nucleons on one nucleon. The shell model replaces the many separate forces by this single smooth potential well.
@ check | Does a nucleus have an external centre of force, as an atom does? (yes or no)

1. Nucleons in a nucleus move independently in a common mean potential, the average effect of all the other nucleons.
2. Protons and neutrons fill separate sets of levels.
3. Most nucleons are paired. A pair contributes zero spin and zero magnetic moment, so the pairs form an inert core.
4. The properties of an odd-$A$ nucleus come from its one unpaired nucleon; those of an odd–odd nucleus from its unpaired proton and unpaired neutron.

#### Capacity of a level

A level with orbital quantum number $\ell$ has $2\ell+1$ values of $m_\ell$ and two spin directions, so it holds

$$\begin{gathered}2(2\ell+1)\ \text{nucleons of one kind}:\\ s:2,\ p:6,\ d:10,\ f:14,\ g:18,\ h:22,\ i:26.\end{gathered}$$

Protons and neutrons are counted separately.

#### Choosing the potential

@ wide p-wells | Three shapes of the mean potential $V(r)$. Square well: constant depth $-V_0$ inside $r_0$, sharp edge. Harmonic oscillator: a parabola, no edge. Woods–Saxon: flat inside, falling smoothly to zero near the nuclear radius $R$.

**Square well.** $V(r)=-V_0$ for $r<r_0$ and $0$ outside. Solving the Schrödinger equation gives the level order

$$1s,\ 1p,\ 1d,\ 2s,\ 1f,\ 2p,\ 1g,\ 2d,\ 1h,\ 3s,\ 2f,\ 1i,\ 3p,\ 2g,\dots$$

The largest gaps come after 2, 8, 20, 40, 58, 92 and 138 nucleons. Only 2, 8 and 20 are magic.

**Harmonic oscillator.** $V(r)=\tfrac12m\omega^2r^2-V_0$. The levels are equally spaced, $E=(N+\tfrac32)\hbar\omega$ with $N=0,1,2,\dots$, and each shell $N$ contains the levels with $\ell=N, N-2,\dots$ (down to 0 or 1): $1s$; $1p$; $2s,1d$; $2p,1f$; $3s,2d,1g$; …

**Shell capacity, derived.** In Cartesian form $N=n_x+n_y+n_z$, with each $n\ge0$. Count the ways: if $n_x=k$, then $n_y+n_z=N-k$ has $N-k+1$ solutions. Summing over $k=0$ to $N$ gives $(N+1)+N+\cdots+1=\tfrac12(N+1)(N+2)$ states, and two spin directions double it: $(N+1)(N+2)$. So the shells hold $2, 6, 12, 20, 30, 42, 56$ nucleons, and the closed shells come at $2, 8, 20, 40, 70, 112, 168$. Again only 2, 8 and 20 are magic.

@ example x-ho | Count the states of the oscillator shell $N=2$ by hand: list every $(n_x,n_y,n_z)$ with $n_x+n_y+n_z=2$, then allow two spin directions.
@ check | How many triples $(n_x,n_y,n_z)$ have sum 2?
@ check | How many nucleons does the shell hold?
@ check | Where does the shell close?

| Shell | Levels | Nucleons | Total |
| --- | --- | --- | --- |
| 0 | $1s$ | 2 | 2 |
| 1 | $1p$ | 6 | 8 |
| 2 | $2s, 1d$ | 2 + 10 = 12 | 20 |
| 3 | $2p, 1f$ | 6 + 14 = 20 | 40 |
| 4 | $3s, 2d, 1g$ | 2 + 10 + 18 = 30 | 70 |
| 5 | $3p, 2f, 1h$ | 6 + 14 + 22 = 42 | 112 |

**Woods–Saxon.** A potential between the two, close to the real shape of the nuclear matter:

$$V(r)=-\frac{V_0}{1+e^{(r-R)/d}},\qquad d=0.524\,\mathrm{fm},\quad R=r_0A^{1/3}.$$

It gives closures at 2, 8, 20, 40, 58, 92, 112. The first three magic numbers appear, but 28, 50, 82 and 126 do not. No central potential alone gives them.

#### Spin–orbit coupling

@ cue c-spinorbit | In 1949 Mayer, and independently Haxel, Jensen and Suess, added a strong **spin–orbit coupling**: each nucleon has an extra energy that depends on the angle between its spin $\vec s$ and its orbital angular momentum $\vec\ell$, of the form $V_{so}(r)\,\vec\ell\cdot\vec s$.
@ check | How many $j$ values does an $s$ level ($\ell=0$) have?

**The splitting, derived.** Start from $\vec j=\vec\ell+\vec s$.

@ just
$$\begin{aligned}j^2&=\ell^2+s^2+2\,\vec\ell\cdot\vec s&&\why{square $\vec j$}\\\vec\ell\cdot\vec s&=\tfrac12\left(j^2-\ell^2-s^2\right)&&\why{rearrange}\\&=\tfrac{\hbar^2}{2}\big[j(j{+}1)-\ell(\ell{+}1)-\tfrac34\big]&&\why{eigenvalues}\end{aligned}$$
@ end

With $s=\tfrac12$ there are two forms.

@ cue c-jplus | Spin **parallel** to the orbit: $j=\ell+\tfrac12$. Then $j(j+1)-\ell(\ell+1)-\tfrac34=\ell$, so $\vec\ell\cdot\vec s=+\dfrac{\ell}{2}\hbar^2$. In nuclei this level lies lower.
@ check | What is $j$ for a $d$ nucleon ($\ell=2$) with its spin parallel to its orbit?

@ cue c-jminus | Spin **antiparallel** to the orbit: $j=\ell-\tfrac12$. Then $j(j+1)-\ell(\ell+1)-\tfrac34=-(\ell+1)$, so $\vec\ell\cdot\vec s=-\dfrac{\ell+1}{2}\hbar^2$. In nuclei this level lies higher.
@ check | What are $j$ and the capacity $2j+1$ for a $g$ nucleon ($\ell=4$) with its spin antiparallel?

So each level with $\ell>0$ splits into two, and the gap between them is proportional to

$$\frac{\ell}{2}+\frac{\ell+1}{2}=\frac{2\ell+1}{2}.$$

The splitting grows with $\ell$. The sign of $V_{so}$ is negative in nuclei, so the $j=\ell+\tfrac12$ level goes **down** and $j=\ell-\tfrac12$ goes up (the opposite of atoms). A level with quantum number $j$ holds $2j+1$ nucleons ($m_j=-j,\dots,+j$), and the two parts together still hold $(2\ell+2)+2\ell=2(2\ell+1)$.

@ example w-spinorbit | Split the $1f$ level ($\ell=3$) of the oscillator shell $N=3$, which lies above the closed shell at 20. The splitting is large enough that the lower part falls into the gap below that shell.
@ check | What are the two $j$ values?
@ check | How many nucleons does each hold?
@ check | Which one moves down?
@ check | What closure does it give?

#### The level scheme

For large $\ell$ the lowered $j=\ell+\tfrac12$ level drops into the shell below: $1f_{7/2}$ makes 28, $1g_{9/2}$ joins the shell that closes at 50, $1h_{11/2}$ at 82 and $1i_{13/2}$ at 126.

@ wide p-levels | Shell-model energy levels. Left: oscillator shells. Middle: each level split by the spin–orbit coupling, with the number of nucleons $2j+1$ it holds. Right: the running totals at the large gaps, which are the magic numbers.

| Levels in the shell | Nucleons | Total |
| --- | --- | --- |
| $1s_{1/2}$ | 2 | 2 |
| $1p_{3/2}$, $1p_{1/2}$ | 4 + 2 | 8 |
| $1d_{5/2}$, $2s_{1/2}$, $1d_{3/2}$ | 6 + 2 + 4 | 20 |
| $1f_{7/2}$ | 8 | 28 |
| $2p_{3/2}$, $1f_{5/2}$, $2p_{1/2}$, $1g_{9/2}$ | 4 + 6 + 2 + 10 | 50 |
| $1g_{7/2}$, $2d_{5/2}$, $2d_{3/2}$, $3s_{1/2}$, $1h_{11/2}$ | 8 + 6 + 4 + 2 + 12 | 82 |
| $1h_{9/2}$, $2f_{7/2}$, $2f_{5/2}$, $3p_{3/2}$, $3p_{1/2}$, $1i_{13/2}$ | 10 + 8 + 6 + 4 + 2 + 14 | 126 |

All seven magic numbers now appear. This is the great success of the shell model.

#### Why every magic number is even

Each level holds $2j+1$ nucleons. For a nucleon $j=\ell\pm\tfrac12$ is half-integral, so $2j$ is odd and $2j+1$ is even ($2j+1=2\ell+2$ or $2\ell$). A closed shell is a sum of full levels, a sum of even numbers, so every closure is even. (Without spin–orbit coupling the capacities $2(2\ell+1)$ are even too.) An odd magic number would need a half-full level, which is not a closed shell.

### Check answers

1. The mean potential made by all the other nucleons.
2. The nearby levels are already full (Pauli principle).
3. No: the nucleons make the mean potential themselves.
4. 6: $(2,0,0)$, $(0,2,0)$, $(0,0,2)$, $(1,1,0)$, $(1,0,1)$, $(0,1,1)$.
5. $2\times6=12$, which agrees with $(N+1)(N+2)=3\times4$.
6. At $2+6+12=20$.
7. One, $j=\tfrac12$, so an $s$ level does not split.
8. $j=2+\tfrac12=\tfrac52$.
9. $j=\tfrac72$; it holds 8 nucleons.
10. $\tfrac72$ and $\tfrac52$: $1f_{7/2}$ and $1f_{5/2}$.
11. 8 and 6.
12. $1f_{7/2}$ ($j=\ell+\tfrac12$).
13. $20+8=28$, a magic number.

### Practice

1. List the four assumptions of the shell model. Explain how the Pauli principle allows a nucleon to move in an orbit without colliding, and which assumption explains that every even–even nucleus has spin 0.
2. Use the harmonic-oscillator capacity $(N+1)(N+2)$ to find the closures for $N=0$ to $4$. Then use the spin–orbit splitting to show that moving $1g_{9/2}$ down into the shell below gives the magic number 50 (count $28+4+6+2+10$).
3. How many protons can the $1h_{11/2}$ level hold, and how many the $2p_{1/2}$? Show that every level holds an even number of nucleons and explain why there are no odd magic numbers.

## Predictions and successes of the shell model

@ Unit 7: N38, N39

### Reading

@ point prerequisite | Level order from the previous reading, with closed shells after 2, 8, 20, 28 and 50: $1s_{1/2}$; $1p_{3/2}$, $1p_{1/2}$; $1d_{5/2}$, $2s_{1/2}$, $1d_{3/2}$; $1f_{7/2}$; $2p_{3/2}$, $1f_{5/2}$, $2p_{1/2}$, $1g_{9/2}$. Each level holds $2j+1$ protons and, separately, $2j+1$ neutrons. The letter gives $\ell$: $s=0$, $p=1$, $d=2$, $f=3$, $g=4$, $h=5$.

#### Configurations

@ cue c-config | A **configuration** lists the occupied levels with the number of nucleons in each as a superscript, for protons and neutrons separately, for example $(1s_{1/2})^2(1p_{3/2})^4(1p_{1/2})^1$.
@ check | Write the neutron configuration of $^9_4\mathrm{Be}$ ($N=5$).

#### Rules for the ground-state spin and parity

@ cue c-oddnucleon | Like nucleons pair to zero angular momentum and even parity, so the spin and parity of a nucleus come from its **unpaired nucleons**.
@ check | Which nucleon decides $J$ for $^{29}_{14}\mathrm{Si}$ ($N=15$)?

1. **Even–even nuclei**: all protons and all neutrons are paired, each pair with total angular momentum zero. So $J^P=0^+$, with no known exception.
2. **Odd-$A$ nuclei**: the paired nucleons contribute nothing. The spin $J$ equals the $j$ of the last, unpaired nucleon, and the parity is $(-1)^\ell$ of that nucleon: even ($+$) for $s, d, g$ levels and odd ($-$) for $p, f, h$ levels.
3. **Odd–odd nuclei**: one unpaired proton ($j_p,\ell_p$) and one unpaired neutron ($j_n,\ell_n$). The parity is $(-1)^{\ell_p+\ell_n}$. The spin lies in the range $|j_p-j_n|\le J\le j_p+j_n$; the model alone does not fix which value occurs, and the measured value picks one. (Ask your teacher which coupling rules you need.)

@ example p-fill | Predict $J^P$ for $^{13}_6\mathrm C$ and its mirror $^{13}_7\mathrm N$. Fill the levels in the order of the Background box.
@ check | Which level holds the odd neutron of $^{13}\mathrm C$?
@ check | What is $J^P$ for $^{13}\mathrm C$?
@ check | What is $J^P$ for $^{13}\mathrm N$?

@ example p-fill-s33 | Predict $J^P$ for $^{33}_{16}\mathrm S_{17}$.
@ check | Which level holds the 17th neutron?
@ check | What is $J^P$?

@ example p-fill-n14 | Predict the parity and the possible spins of the odd–odd nucleus $^{14}_7\mathrm N_7$.
@ check | Which levels hold the odd proton and the odd neutron?
@ check | What is the parity?
@ check | Which values of $J$ are possible?

#### Exceptions and pairing in high-$j$ levels

The simple rules fail for some nuclei. $^{75}_{33}\mathrm{As}$ and $^{61}_{28}\mathrm{Ni}$ are predicted $\tfrac52$ (odd nucleon in $1f_{5/2}$) but measured $\tfrac32$. No stable nucleus has a ground-state spin of $\tfrac{11}2$ or $\tfrac{13}2$, although odd nucleons in $1h_{11/2}$ and $1i_{13/2}$ are expected. The rule is changed: nucleons pair preferentially in high-$j$ levels, even at some cost in energy, so a high-$j$ level fills in pairs and the odd nucleon goes to a nearby low-$j$ level. For example $^{137}_{56}\mathrm{Ba}_{81}$ is predicted $\tfrac{11}2$ but has $\tfrac32$: the $1h_{11/2}$ neutrons pair and the odd one sits in $2d_{3/2}$. $^{19}\mathrm F$ ($\tfrac12^+$, not $\tfrac52^+$) and $^{23}\mathrm{Na}$ ($\tfrac32^+$, not $\tfrac52^+$) show that the nucleons outside closed shells also couple to each other.

#### Key features of the shell model

1. Nucleons move independently in a mean potential with a strong spin–orbit term.
2. Protons and neutrons fill separate level schemes; levels are filled in order with $2j+1$ nucleons each.
3. Large gaps between groups of levels give closed shells at 2, 8, 20, 28, 50, 82, 126.
4. Pairs of like nucleons couple to zero, so the properties of a nucleus come from its few nucleons outside closed shells.

#### Achievements (successes)

1. It explains the ground-state spin and parity of all even–even nuclei, without exception.
2. It explains the ground-state spin and parity of most odd-$A$ nuclei.
3. It also explains the spins and parities of odd–odd nuclei.
4. It explains the extra stability of magic nuclei.
5. It explains the main features of magnetic dipole and electric quadrupole moments.
6. It explains other properties, such as nuclear isomerism (long-lived excited states).

#### Failures

1. It fails to give the spins of certain nuclei.
2. It cannot give the energy of the first excited state of even–even nuclei.
3. It fails for the magnetic moments of some nuclei.
4. It fails for the quadrupole moments of many nuclei (large deformations).
5. It fails for the ground states of odd-$A$ nuclei with $150\le A\le190$ and $A\ge220$, where nuclei are strongly deformed.

### Check answers

1. $(1s_{1/2})^2(1p_{3/2})^3$.
2. The 15th neutron; all 14 protons are paired.
3. $1p_{1/2}$: the 7th neutron, after $(1s_{1/2})^2(1p_{3/2})^4$.
4. $J=\tfrac12$, $P=(-1)^1=-$: $\tfrac12^-$.
5. Also $\tfrac12^-$: its 7th proton is in $1p_{1/2}$. Both agree with experiment.
6. $1d_{3/2}$, after $(1s)^2(1p_{3/2})^4(1p_{1/2})^2(1d_{5/2})^6(2s_{1/2})^2$.
7. $\tfrac32^+$ ($\ell=2$), as observed.
8. Both are in $1p_{1/2}$ ($j=\tfrac12$, $\ell=1$).
9. $(-1)^{1+1}=+$.
10. $|\tfrac12-\tfrac12|$ to $\tfrac12+\tfrac12$: $J=0$ or $1$. The measured ground state is $1^+$.

### Practice

1. Use the shell model to predict the ground-state spin and parity of $^{15}_7\mathrm N$, $^{27}_{13}\mathrm{Al}$, $^{41}_{20}\mathrm{Ca}$ and $^{208}_{82}\mathrm{Pb}$. For the odd–odd $^2_1\mathrm H$ give the parity and the possible values of $J$ (measured: 1).
2. Write the proton configuration of $^{39}_{19}\mathrm K$ and predict its ground-state $J^P$. State three successes and two failures of the shell model, and say how it differs from the liquid drop model.
