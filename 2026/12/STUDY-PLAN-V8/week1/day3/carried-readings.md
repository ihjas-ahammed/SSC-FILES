# Readings carried from Day 2

Written and checked for Day 2. Built into the [Day 3 readings](readings.md), except the transformer and direct coupling heading, which moved to [Day 4](../day4/carried-readings.md).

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

## Transformer and direct coupling, and the comparison

@ Electronics II: E4, E5, E6

### Reading

#### Transformer coupling

@ cue xfcouple | In **transformer coupling**, the primary winding of a transformer is the collector load of one stage, and the secondary feeds the base of the next. The transformer blocks d.c. and passes a.c.

@ wide wxfmr | Draw this one. The primary $P$ of the coupling transformer is the collector load of the first stage. The secondary $S$ is connected between the second divider junction and the second base. The output transformer takes the signal to the load.

**Working.** The signal at the first base appears, amplified, across the primary. The changing current induces a voltage in the secondary, which feeds the second stage. That stage amplifies it again.

@ cue c-xfmatch | **Impedance matching** means making the load seen by a source equal to the source's output impedance, so that the most power passes. A transformer does this with its **turns ratio** $n=N_P/N_S$.

**Matching, derived.** An ideal transformer gives $V_P=nV_S$ and, since power in equals power out, $I_P=I_S/n$. The load on the secondary is $R_L=V_S/I_S$. The load seen at the primary is

$$R_L'=\frac{V_P}{I_P}=\frac{nV_S}{I_S/n}=n^2R_L.$$

@ example x-xfmr | With $N_P:N_S=10:1$ and $R_L=100\,\Omega$, the primary sees $10^2\times100=10\,\mathrm{k\Omega}$.

**Frequency response: poor.** At low frequencies the reactance $2\pi fL$ of the primary is small, so the output and gain fall. At high frequencies the capacitance between the turns bypasses the signal. Different frequencies are amplified unequally, which is *frequency distortion*.

**Advantages:** no signal power is lost in a collector resistor; excellent impedance matching; higher gain per stage. **Disadvantages:** poor frequency response; bulky and expensive; hum picked up by the windings.

**Applications:** (1) matching the final power stage to a low-impedance loudspeaker with a step-down transformer; (2) power amplification in general, where maximum power must reach the output device.

#### Direct coupling

@ cue directcouple | In **direct coupling**, the output of one stage is wired straight to the input of the next, with no capacitor or transformer.

@ wide wdirect | Draw this one. Three stages: $T_1$ is npn, $T_2$ is pnp and $T_3$ is npn. Each collector is wired straight to the next base. The only loads are the collector resistors $R_C$.

**Why it is needed.** Some signals change very slowly (below about $10\,\mathrm{Hz}$), such as photoelectric or thermocouple currents. A capacitor or transformer for such frequencies would be very large. A plain wire passes them, including d.c.

**Working.** The weak signal goes to the base of $T_1$. The amplified voltage across its load $R_C$ drives the base of $T_2$ directly. $T_2$ amplifies it and drives $T_3$ in the same way. Alternating npn and pnp transistors (called complementary transistors) keeps the d.c. design simple and reduces temperature drift.

**Advantages:** simple circuit with few resistors; low cost, with no coupling devices; amplifies very low frequencies and d.c. **Disadvantages:** not used for high frequencies; temperature changes shift the operating point, and the next stage amplifies that drift.

#### Comparing the three couplings

**Comparison of the three types of coupling.**

- Frequency response: RC is excellent in the audio range; transformer is poor; direct is best.
- Cost: RC less; transformer more; direct least.
- Space and weight: RC less; transformer more; direct least.
- Impedance matching: RC not good; transformer excellent; direct good.
- Use: RC for voltage amplification; transformer for power amplification; direct for amplifying extremely low frequencies.

### Practice

1. A final stage has an output impedance of $800\,\Omega$ and drives an $8\,\Omega$ loudspeaker. Find the turns ratio of the matching transformer. Name another application of transformer coupling.
2. A thermocouple gives a voltage that changes over several seconds. Which coupling must its amplifier use? Explain why, and give two disadvantages of that coupling.
3. Choose a coupling for (a) a microphone voltage amplifier and (b) the last stage that drives a loudspeaker. Compare your two choices for frequency response, cost, size and impedance matching.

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
