# Week 1 · Day 1

## Potential steps and tunnelling

@ Nanoscience and Technology: 1, 2

### Reading

A potential-energy profile shows the energy $V(x)$ due to position $x$. A particle incident from the left has total energy $E$. In a region with constant potential energy, the difference $E-V$ determines whether the wave oscillates or decays. The probability current measures how much probability crosses a section per unit time.

@ cue step | **Potential step** means that $V(x)$ changes abruptly from one constant value to another. Match the wavefunction and its first derivative across a finite step when the mass is constant.

For an upward step from zero to $V_0$ with $E>V_0$, the wave numbers on the left and right are $k_1=\sqrt{2mE}/\hbar$ and $k_2=\sqrt{2m(E-V_0)}/\hbar$. Here $m$ is the particle mass and $\hbar$ is the reduced Planck constant. The fraction of incident probability current that returns is $R=[(k_1-k_2)/(k_1+k_2)]^2$. The transmitted fraction is $T=4k_1k_2/(k_1+k_2)^2$, so $R+T=1$.

@ point method | Divide the wave numbers first: $r=k_2/k_1=\sqrt{(E-V_0)/E}$. Then use $R=[(1-r)/(1+r)]^2$ and $T=1-R$. For a finite upward step with $E>V_0$, $r>0$, so a nonzero fraction gets through.

@ cue barrier | **Tunnelling** is transmission through a finite region where $E<V(x)$. Inside that region the wave decays. A propagating wave can emerge beyond the far boundary.

For a rectangular barrier of width $d$ and height $V_0$, the decay constant is $\kappa=\sqrt{2m(V_0-E)}/\hbar$. In the thick-barrier limit, the transmission has an exponential factor $e^{-2\kappa d}$. A voltage across a narrow gap can produce a net flow of electrons through the barrier. In a scanning tunnelling microscope, the strong dependence of current on gap width gives a sensitive measure of surface height.

@ figure tunnel-tip | The metal tip and sample are separated by a gap. A bias drives a tunnelling current across it. The current drops as the gap widens.

@ point check | At fixed energy and barrier height, divide the new transmission by the old one. The fixed prefactor cancels, leaving $T_{\rm new}/T_{\rm old}=e^{-2\kappa(d_{\rm new}-d_{\rm old})}$. Use matching length units for $d$ and $\kappa^{-1}$.

@ example step | Suppose $E=4V_0/3$. Then $k_2=k_1/2$, so the reflected fraction is $[(1-1/2)/(1+1/2)]^2=1/9$. The transmitted fraction is $8/9$. Reflection and transmission share the incident probability current.

### Practice

1. A particle meets an upward step with $E=2V_0$. Find $k_2/k_1$, the reflection probability, and the transmission probability.
2. For a thick barrier with $\kappa=5\,\mathrm{nm}^{-1}$, increase the width by $0.20\,\mathrm{nm}$. Find the factor by which the transmission changes when the prefactor stays fixed.

## Transistor action and faithful amplification

@ Electronics II: 1, 4, 27, 28, 29, 30

### Reading

A bipolar junction transistor has a base, collector, and emitter. In a common-emitter amplifier the emitter is the reference terminal for the input and output signals. Use $I_B$ and $I_C$ for the steady base and collector currents, and $\Delta I_B$ and $\Delta I_C$ for signal-driven changes. In the forward-active region, $\Delta I_C\approx\beta\Delta I_B$, where $\beta$ is the current gain.

@ point prerequisite | In an NPN transistor, active operation needs the base–emitter junction forward biased and the base–collector junction reverse biased. With the usual current directions, $I_E=I_C+I_B$. When leakage is negligible, $I_C\simeq\beta I_B$. Cutoff gives very little collector current. In saturation, both junctions are forward biased and increasing base current no longer gives the calculated active-region collector current.

For the active-region DC model that includes leakage, $I_C=\beta I_B+(\beta+1)I_{CBO}$. The symbol $I_{CBO}$ is the collector-to-base leakage current measured with the emitter open. The leakage term is normally neglected in simple room-temperature bias calculations.

@ cue phase | **Phase reversal** is the $180^\circ$ shift from input to output in the common-emitter voltage stage. When collector current rises, the drop across $R_C$ rises, so the collector voltage falls.

The bias network sets the steady currents and voltages before a signal arrives. In the simple active-region model the zero-signal collector current is $I_C\approx\beta I_B$. A voltage divider and emitter resistor $R_E$ can make the bias less sensitive to device variation. A small-signal stage can use a few hundred ohms to roughly $1\,\mathrm{k}\Omega$. Select the actual value from the required emitter voltage and bias current.

@ cue clipping | **Faithful amplification** preserves the input waveform shape at the output. Bias the transistor in the active region and keep the signal swing clear of cutoff and saturation. A larger signal can flatten one or both peaks.

The input coupling capacitor passes the signal while keeping the source's DC voltage or resistance from changing the base bias. Its reactance magnitude is $X_C=1/(2\pi fC)$ at frequency $f$ for capacitance $C$. It usually attenuates lower frequencies more than higher ones within the coupling network.

@ figure capacitor-plates | The plates are separated by an insulating dielectric. A steady DC current cannot cross that gap. A changing signal charges and discharges the plates, so AC current can flow in the external leads.

@ point method | With supply and emitter voltage fixed, use $\Delta v_o=-R_C\Delta I_C$. A milliampere through a kilohm gives one volt. In the capacitor formula, enter $f$ in hertz and $1\,\mu\mathrm F=10^{-6}\,\mathrm F$ to obtain $X_C$ in ohms. The larger series reactance reduces the signal delivered to the same input resistance.

@ example phase | A base-current increase of $3\,\mu\mathrm{A}$ with $\beta=100$ gives a collector-current increase of $0.30\,\mathrm{mA}$. For a simple stage with $R_C=2\,\mathrm{k}\Omega$ and a fixed emitter voltage, the output falls by $0.60\,\mathrm{V}$.

### Practice

1. A common-emitter stage has $\beta=120$, $R_C=2.2\,\mathrm{k}\Omega$, and a fixed emitter voltage. Calculate the collector-current and collector-voltage changes when the base current rises by $5\,\mu\mathrm{A}$.
2. A $1\,\mu\mathrm F$ input coupling capacitor feeds a high-resistance amplifier. Compare the capacitor reactance at $100\,\mathrm{Hz}$ and $1\,\mathrm{kHz}$. Explain which frequency sees greater attenuation from the capacitor.

## Bias, load lines, and the operating point

@ Electronics II: 3, 6, 12, 13, 16, 23, 26

### Reading

Let $V_{CC}$ be the DC supply, $V_{CE}$ the collector-to-emitter voltage, and $R_C$ and $R_E$ the collector and emitter resistances. Apply the loop equation $V_{CC}=I_C R_C+V_{CE}+I_E R_E$. When base current is small, $I_E\approx I_C$, so $V_{CE}\approx V_{CC}-I_C(R_C+R_E)$.

@ point prerequisite | Kirchhoff's voltage law makes the branch drops add to the supply, and Ohm's law gives each resistor drop as $IR$. With negligible leakage, use $I_{CQ}\approx\beta I_{BQ}$ when the paper supplies the zero-signal base current. In a voltage-divider circuit, take $V_{BE}$ from the question and check whether the base current is small relative to the divider current.

@ cue load | The **d.c. load line** plots the combinations of $V_{CE}$ and $I_C$ permitted by the supply and resistors. Find its intercepts by setting one variable to zero at a time.

The operating point, or Q-point, is the no-signal pair $(V_{CEQ},I_{CQ})$. It lies where the load line meets the transistor characteristic for the chosen base current. Its position sets how much output swing is available before cutoff or saturation.

With $R_1$ above the base node and $R_2$ below it, the lightly loaded divider gives $V_B\approx V_{CC}R_2/(R_1+R_2)$. Estimate $V_E=V_B-V_{BE}$ and $I_E=V_E/R_E$. If current rises, $V_E$ rises and reduces $V_{BE}$, pushing current back toward its bias value. With appreciable base current, use the divider's Thevenin resistance $R_1\parallel R_2$ in the base loop.

The Thevenin equivalent replaces the divider with a source $V_{\rm th}=V_{CC}R_2/(R_1+R_2)$ in series with $R_{\rm th}=R_1R_2/(R_1+R_2)$. If $\beta$ is available and loading matters, use $I_B=(V_{\rm th}-V_{BE})/[R_{\rm th}+(\beta+1)R_E]$. This follows by substituting $I_E=(\beta+1)I_B$ into the base-loop voltage equation.

@ cue parallel | The **effective AC collector load** is the resistance seen by the signal. If the coupling capacitor acts as a short at the signal frequency and the supply is at AC ground, the collector sees $R_C\parallel R_L=R_CR_L/(R_C+R_L)$, where $R_L$ is the external load.

@ point check | For the DC line, open the coupling capacitors. The intercepts are $(V_{CC},0)$ and $(0,V_{CC}/(R_C+R_E))$ in the small-base-current model. For a midband AC calculation, replace the coupling capacitors with shorts and an ideal DC supply with AC ground.

@ example load-example | In a stage with $V_{CC}=10\,\mathrm V$, $R_C=4\,\mathrm{k}\Omega$, and $R_E=1\,\mathrm{k}\Omega$, approximate $I_E=I_C$. The intercepts are $10\,\mathrm V$ and $2\,\mathrm{mA}$. If $I_C=1.2\,\mathrm{mA}$ at rest, the loop drops $6\,\mathrm V$ across the resistors and leaves $V_{CE}=4\,\mathrm V$.

### Practice

1. A voltage divider has $R_1=36\,\mathrm{k}\Omega$, $R_2=12\,\mathrm{k}\Omega$, and $V_{CC}=12\,\mathrm V$. With light base loading, $V_{BE}=0.7\,\mathrm V$, $R_E=1\,\mathrm{k}\Omega$, $R_C=2\,\mathrm{k}\Omega$, and $I_C\approx I_E$, find both intercepts and the Q-point.
2. A collector has $R_C=4.7\,\mathrm{k}\Omega$ and sees a $10\,\mathrm{k}\Omega$ AC load through a large coupling capacitor. Find the effective collector load. Explain how to account for the external load when drawing the DC load line.

## Amplifier stages, coupling, and frequency response

@ Electronics II: 5, 11, 15, 18, 19, 20, 21

### Reading

A single-stage amplifier uses one active gain stage. A multistage amplifier applies one stage's output to the next. The overall voltage gain is the product of the loaded stage gains. The input resistance of the next stage can reduce the effective load resistance of the preceding stage and thereby reduce its voltage gain.

@ point prerequisite | At a resistive signal port, average power is $P=V_{\rm rms}I_{\rm rms}$ and current is voltage divided by resistance. At an active BJT, collector signal current is approximately $\beta$ times base signal current. Use $\beta$ as the amplifier current gain only when the problem takes input current as base current and output current as collector current.

With RC coupling, a capacitor passes the AC output to the next stage and blocks DC, so each stage can have its own bias. The circuit is simple and works well over a broad audio range. In direct coupling, the next stage receives the preceding stage's DC level as well as its signal. The stages need no coupling capacitor or transformer, which keeps that connection compact. Direct coupling supports very low frequencies and DC, and makes bias drift propagate through the chain.

@ cue response | **Bandwidth** is the interval between the lower and upper cutoff frequencies, $f_L$ and $f_H$. For the usual amplifier response, the gain magnitude at each cutoff is the midband value divided by $\sqrt{2}$.

Coupling and emitter-bypass capacitors reduce gain at low frequency. At high frequency, internal junction and stray capacitances reduce gain. Between the cutoffs, gain is approximately constant. Define voltage gain $A_v=V_o/V_i$, current gain $A_i=I_o/I_i$, and power gain $G_P=P_o/P_i$. When voltage and current are measured at corresponding resistive input and output ports, $G_P=|A_vA_i|$.

The coupling capacitors have larger reactance at low frequency and lose more signal in series. A low-frequency emitter-bypass capacitor also leaves more emitter resistance in the signal path. At high frequency, stray and junction capacitances have smaller reactance and divert signal current. Use $f_H-f_L$ in hertz for bandwidth, with $1\,\mathrm{kHz}=1000\,\mathrm{Hz}$.

The decibel power gain is $10\log_{10}(P_o/P_i)$. For a voltage ratio with equal impedances the same power comparison gives $20\log_{10}|V_o/V_i|$. Gains in decibels add when linear gains multiply.

@ point method | Find $G_P$ as a linear ratio before multiplying by $P_i$. Convert the result to decibels with $10\log_{10}G_P$. An input in microwatts gives an output in microwatts until you convert using $10^6\,\mu\mathrm W=1\,\mathrm W$.

@ example cascade | Two loaded stages have voltage gains of magnitude $8$ and $5$. The cascade gain magnitude is $40$, or $20\log_{10}40\approx32.0\,\mathrm{dB}$ as a voltage-gain level. If a distinct amplifier has power gain $40$ and takes $2\,\mathrm{mW}$ at its input, its output power is $80\,\mathrm{mW}$.

### Practice

1. A stage has a midband gain of $120$, with cutoffs at $80\,\mathrm{Hz}$ and $16\,\mathrm{kHz}$. Find the gain magnitude at either cutoff and the bandwidth.
2. At resistive ports, an amplifier has $|A_v|=18$ and $|A_i|=25$. Calculate its power gain, power gain in decibels, and output power for an input of $80\,\mu\mathrm W$.

## Negative voltage feedback

@ Electronics II: 2, 17, 22, 24

### Reading

Let $v_s$ be the applied input, $v_i$ the amplifier input after summing, and $v_o$ the output. The open-loop voltage gain is $A=v_o/v_i$. A fraction $m$ of the output is returned to the summing point. The return fraction and the gain are dimensionless.

@ point prerequisite | A voltage is measured between two nodes. Divide the output amplitude by the input amplitude, both in the same units, to find voltage gain. A resistive divider can return a fixed fraction of the output. A multiplying gain and a returning fraction combine by multiplication around the loop.

@ cue feedback | With **negative feedback**, the returned signal opposes the applied input. In this model $v_i=v_s-mv_o$, so solving $v_o=A(v_s-mv_o)$ gives $A_f=A/(1+Am)$.

The factor $1+Am$ reduces sensitivity to open-loop gain changes for fixed $m$. The fractional sensitivity of $A_f$ to $A$ is $1/(1+Am)$. Feedback can reduce in-loop distortion and widen bandwidth if the loop remains stable. With voltage sampling and series mixing, input resistance rises and output resistance falls. Other feedback connections give other impedance changes.

For a measured gain without feedback and a lower gain with feedback, rearrange the closed-loop relation as $m=1/A_f-1/A$. Use the input at the same output level for both measurements.

@ point method | For known $A$ and $m$, calculate the denominator $1+Am$ and divide $A$ by it. When measured voltages are given, first find the two ratios $A=v_o/v_i$ without feedback and $A_f=v_o/v_s$ with feedback. Gain stabilization, distortion reduction, wider bandwidth, and the impedance changes describe a stable voltage-series feedback circuit.

@ example feedback | If $A=250$ and $m=0.020$, the loop-gain magnitude at midband is $5$ and the closed-loop gain is $250/6\approx41.7$. When the open-loop gain changes to $275$, the new closed-loop value is $275/6.5\approx42.3$.

### Practice

1. An amplifier has open-loop gain $600$ and returns $0.015$ of the output as negative feedback. Find its closed-loop gain. Repeat for an open-loop gain of $660$.
2. For an output of $8\,\mathrm V$, an amplifier needs $0.10\,\mathrm V$ at its input without feedback and $0.40\,\mathrm V$ with feedback. Find both gains and the feedback fraction.

## Positive feedback and oscillators

@ Electronics II: 7, 8, 9, 10, 14, 25

### Reading

An oscillator converts DC supply power to a periodic output. A frequency-selective network returns an output signal to the amplifier. At the intended frequency the returned signal reinforces the input signal after one complete trip through the loop.

@ point prerequisite | Capacitor reactance falls as frequency rises, while inductor reactance $X_L=2\pi fL$ rises. Two series capacitors give $1/C_T=1/C_1+1/C_2$. In an ideal LC circuit, equating $2\pi fL$ with $1/(2\pi fC_T)$ gives the resonant frequency.

@ cue oscillator | The **Barkhausen condition** for a sustained sinusoid is a loop magnitude $|A\beta_f|=1$ and a net loop phase of $0^\circ$ modulo $360^\circ$. Here $\beta_f$ is the feedback ratio. For self-starting, small-signal loop gain normally exceeds unity at the intended frequency and then falls as amplitude grows.

In a Colpitts oscillator, the tank circuit contains an inductor $L$ and a capacitive divider made of $C_1$ and $C_2$. The tank uses the series-equivalent capacitance $C_T=C_1C_2/(C_1+C_2)$, and its ideal resonant frequency is $f_0=1/(2\pi\sqrt{LC_T})$. A point between the capacitors supplies feedback. This configuration is suitable for radio-frequency oscillation.

Energy alternates between the tank capacitor's electric field and the inductor's magnetic field. The amplifier replenishes losses from the DC supply. The two ends of the capacitive divider swing oppositely relative to its tap. In a common-emitter Colpitts circuit this phase reversal complements the amplifier's phase reversal, so the loop returns a reinforcing signal.

For the classic inverting RC phase-shift oscillator, the amplifier supplies $180^\circ$ and a three-section RC network supplies the other $180^\circ$ at the design frequency. In the standard equal-section model with negligible additional loading, $f_0=1/(2\pi RC\sqrt 6)$ and the minimum amplifier gain magnitude is about $29$. The equal-component Wien bridge instead gives $f_0=1/(2\pi RC)$ at zero network phase and uses a noninverting amplifier with steady gain near $3$.

@ point method | For a target phase-shift frequency, isolate $R=1/(2\pi f_0 C\sqrt6)$. Before calculating either oscillator, use hertz, farads, and henries. One nanofarad is $10^{-9}$ farad and one microhenry is $10^{-6}$ henry.

@ example colpitts | Use $C_1=1\,\mathrm{nF}$, $C_2=3\,\mathrm{nF}$, and $L=20\,\mu\mathrm H$. The series capacitance is $0.75\,\mathrm{nF}$, so the ideal resonance is about $1.30\,\mathrm{MHz}$. Reducing either capacitor raises the ideal frequency if the inductor is fixed.

### Practice

1. Find the ideal frequency of a Colpitts oscillator with $L=33\,\mu\mathrm H$, $C_1=1\,\mathrm{nF}$, and $C_2=2.2\,\mathrm{nF}$.
2. In an equal-component RC phase-shift oscillator, each capacitor is $22\,\mathrm{nF}$ and the target is $1\,\mathrm{kHz}$. Find the resistance per section and state the phase and gain conditions for sustained oscillation.

## Thermal equilibrium and quasistatic change

@ Thermodynamics: 2, 3, 4, 9, 13, 22

### Reading

A system is the matter or region under study. Its boundary separates it from its surroundings. Thermal contact lets energy pass as heat. Thermal equilibrium between two bodies means that there is no net heat flow between them when they are in thermal contact.

@ cue equilibrium | The **zeroth law** states that if $A$ and $B$ are each separately in thermal equilibrium with $C$, then $A$ and $B$ are in thermal equilibrium with each other. This property lets one thermometer compare different bodies.

Thermodynamic equilibrium includes thermal, mechanical, and chemical equilibrium. For a stationary simple system without external gradients, temperature and pressure balance and there is no net material transfer or reaction driven by a chemical-potential difference. The macroscopic variables stay steady. Thermal equilibrium alone settles the question of heat flow.

@ point check | Equal temperature means zero net heat flow on thermal contact. A pressure difference can still drive the movement of a fluid through an open valve. When the valve remains closed, the partition can hold a pressure difference mechanically.

@ cue piston | A **quasistatic process** proceeds through states arbitrarily close to equilibrium. Move a frictionless piston with a sequence of small pressure changes and let the system settle between them. Friction and heat transfer across a finite temperature difference can still generate entropy, so slow motion alone does not ensure reversibility.

@ figure weighted-piston | Each small weight raises the external pressure by its weight divided by piston area. After each addition, allow the piston and gas to settle before adding the next weight.

@ example equilibrium | Place a thermometer in thermal contact with body $A$ until it stabilizes. It gives $300\,\mathrm K$. It later stabilizes at $300\,\mathrm K$ in contact with body $B$. If the measurement does not appreciably change either body, bringing $A$ and $B$ into thermal contact produces no net heat flow.

### Practice

1. Tanks $A$ and $B$ are at the same temperature but at different pressures. A valve connects them. Identify which equilibrium condition held before opening the valve, and explain what can change afterward.
2. A gas is compressed by placing a heavy mass on a piston at once. Describe how to approximate the same compression using small weights so that the states remain near equilibrium.

## Ensembles and reservoirs

@ Thermodynamics: 14, 26

### Reading

A microstate specifies a microscopic configuration compatible with the model. A macrostate describes the system through a few measured quantities, such as temperature and volume.

@ cue ensembles | A statistical **ensemble** is a collection of hypothetical copies subject to the same macroscopic constraints. Select the ensemble by asking what the boundary lets pass.

In the microcanonical ensemble, the system is isolated and $E$, $V$, and $N$ are fixed: energy, volume, and particle number. In the canonical ensemble, a heat reservoir fixes $T$ and the system can exchange energy. A rigid sealed boundary keeps $V$ and $N$ fixed. In the grand canonical ensemble, the system exchanges energy and particles with the reservoir. The reservoir fixes $T$ and the chemical potential $\mu$, which governs particle exchange, while $V$ is fixed.

@ figure bath-vial | The rigid, capped vial exchanges heat with the water bath through its wall. The cap and wall retain the sample particles and keep the volume fixed.

@ point method | First look for a path across the boundary for energy and particles. An insulated, sealed, rigid vessel allows neither exchange and holds $E$, $V$, and $N$ fixed. A heat bath allows $E$ to fluctuate at fixed reservoir temperature. Adding a particle reservoir also allows $N$ to fluctuate.

@ example ensembles | A rigid sealed vial in a large constant-temperature bath exchanges energy through the wall. Its volume and particle number stay fixed, so the canonical ensemble applies. If a membrane also allows particles to exchange with a large reservoir at fixed chemical potential, the grand canonical ensemble applies.

### Practice

1. Identify the ensemble for a closed, rigid vessel inside an ideal thermal insulator. State which quantities are fixed.
2. Compare a rigid sealed container in a heat bath with a same-sized container in contact with both a heat reservoir and a particle reservoir. Which quantities can fluctuate in each?

## Work, isobaric change, and the first law

@ Thermodynamics: 1, 10, 15, 21, 23, 25

### Reading

Let $Q$ be heat entering a closed system and $W_{\rm by}$ be work done by the system. Use the convention $\Delta U=Q-W_{\rm by}$, where $U$ is internal energy. If a text uses work done on the system, $W_{\rm on}=-W_{\rm by}$ and the equivalent form is $\Delta U=Q+W_{\rm on}$. The first law expresses energy conservation. A separate principle is needed to predict the preferred direction of heat transfer or the limits of a heat engine.

@ cue area | An **indicator diagram** is a pressure–volume plot. For quasistatic piston work, $W_{\rm by}=\int_{V_1}^{V_2}p\,dV$. Area under the path has units of pascal times cubic metre, or joules. The order of the limits fixes the sign.

An isobaric process holds pressure $p$ constant. Expansion at that pressure gives $W_{\rm by}=p(V_2-V_1)$. Internal energy is a state function: the change depends on the initial and final states. Heat and work depend on the path between those states.

@ point check | Heat entering the gas is positive. Heat leaving is negative. The signed work done by the gas is positive in expansion and negative in compression. When a problem gives the work done on the gas, use that value with the plus sign in $\Delta U=Q+W_{\rm on}$.

@ example area | A gas expands quasistatically from $1.0$ to $3.0\,\mathrm L$ at $150\,\mathrm{kPa}$. Since $1\,\mathrm{kPa}\,\mathrm L=1\,\mathrm J$, the rectangular area gives $W_{\rm by}=300\,\mathrm J$. If $500\,\mathrm J$ enters as heat, the internal energy increases by $200\,\mathrm J$.

### Practice

1. A gas at constant $180\,\mathrm{kPa}$ expands from $2.0$ to $3.5\,\mathrm L$. It absorbs $420\,\mathrm J$ as heat. Find $W_{\rm by}$ and $\Delta U$.
2. A closed gas is compressed. The surroundings do $160\,\mathrm J$ of work on it and the gas transfers $60\,\mathrm J$ of heat to the surroundings. Use both work conventions to find the same $\Delta U$.

## Heat capacities of an ideal gas

@ Thermodynamics: 8, 27

### Reading

Let $n$ be the amount of gas in moles and $R$ the molar gas constant. An ideal gas obeys $pV=nRT$, with absolute temperature $T$. Its internal energy depends only on temperature. Here $C_V$ and $C_p$ are molar heat capacities with units $\mathrm{J\,mol^{-1}\,K^{-1}}$.

@ cue capacity | **Molar heat capacity** gives the heat input per mole per kelvin along a specified process. Constant-volume heating does no piston work. Constant-pressure heating can also move a piston.

At constant volume, the first law gives $dU=nC_V\,dT$. For an ideal gas that relation for $dU$ also applies along other paths. At constant pressure, $p\,dV=nR\,dT$, so $\delta Q_p=nC_V\,dT+nR\,dT$. Comparing with $\delta Q_p=nC_p\,dT$ gives the ideal-gas relation between $C_p$, $C_V$, and $R$. The heat-capacity ratio is $\gamma=C_p/C_V$.

@ point method | The common factor $n\,dT$ gives $C_p-C_V=R$. For constant heat capacities over the chosen interval, compute $Q_V=nC_V\Delta T$ and $Q_p=nC_p\Delta T$. A temperature rise has the same numerical value in kelvins and degrees Celsius, but use absolute temperature in $pV=nRT$.

@ example capacity | A monatomic ideal gas has $C_V=3R/2$ in this model. At constant pressure its molar heat capacity is $5R/2$. For two moles heated by $10\,\mathrm K$, the boundary work at constant pressure is $2R(10\,\mathrm K)$, about $166\,\mathrm J$. This is the extra heat compared with heating through the same temperature rise at fixed volume.

### Practice

1. For $0.50\,\mathrm{mol}$ of ideal gas with $C_V=20.8\,\mathrm{J\,mol^{-1}\,K^{-1}}$, find the heat input for a $15\,\mathrm K$ rise at fixed volume and at fixed pressure. Take $R=8.314\,\mathrm{J\,mol^{-1}\,K^{-1}}$.
2. An ideal gas has $C_p=29.1\,\mathrm{J\,mol^{-1}\,K^{-1}}$. Find $C_V$ and $\gamma$ using $R=8.314\,\mathrm{J\,mol^{-1}\,K^{-1}}$.

## Isothermal and adiabatic slopes

@ Thermodynamics: 5, 6, 11, 12, 16, 19, 20, 24, 29

### Reading

@ cue slopes | An **isotherm** follows states at one temperature. An **adiabat** follows a process with zero heat transfer. For the pressure–volume slopes here, the gas is ideal and the adiabatic path is reversible, with approximately constant $\gamma=C_p/C_V$.

On an ideal-gas isotherm, $pV=nRT$ is constant. At fixed temperature, differentiation gives $(\partial p/\partial V)_T=-p/V$. The gas's internal energy stays fixed along this path. For a quasistatic ideal-gas expansion, the heat absorbed is $Q=W_{\rm by}=nRT\ln(V_2/V_1)$.

Along the reversible adiabat, $pV^\gamma$ is constant. For a curve $pV^a=\mathrm{constant}$, differentiation gives $dp/dV=-ap/V$. Compare $a=1$ for an isotherm with $a=\gamma$ for an adiabat at the same state. The bulk modulus under a specified constraint is $B=-V\,dp/dV$. The corresponding compressibility is $1/B$.

@ point method | The isothermal bulk modulus is $B_T=p$ and the reversible adiabatic bulk modulus is $B_{\rm ad}=\gamma p$. The adiabatic slope has greater magnitude at the same $p,V$ when $\gamma>1$. Use the natural logarithm of the dimensionless ratio $V_2/V_1$ for isothermal work, with both volumes in the same units.

@ example slopes | At $p=120\,\mathrm{kPa}$ and $V=3\,\mathrm L$, a gas with $\gamma=1.4$ has isothermal slope $-40\,\mathrm{kPa/L}$ and reversible adiabatic slope $-56\,\mathrm{kPa/L}$. The bulk moduli are $120$ and $168\,\mathrm{kPa}$ respectively.

### Practice

1. At $p=200\,\mathrm{kPa}$ and $V=5\,\mathrm L$, compare slopes and bulk moduli for an ideal gas with $\gamma=1.40$. Use both derivatives at that same state.
2. One mole of ideal gas expands quasistatically at $310\,\mathrm K$ from $2.0$ to $4.0\,\mathrm L$. Find the heat absorbed and the change in internal energy. Take $R=8.314\,\mathrm{J\,mol^{-1}\,K^{-1}}$.

## Adiabatic state changes and work

@ Thermodynamics: 7, 17, 18, 28, 30

### Reading

For an adiabatic process $Q=0$, so the closed-system first law gives $W_{\rm by}=-\Delta U$. For a fixed amount of ideal gas and approximately constant $C_V$, $W_{\rm by}=nC_V(T_1-T_2)$. Compression raises internal energy when the surroundings do work on the gas.

@ cue compression | For a **reversible adiabatic path**, combine $nC_V\,dT=-p\,dV$ with $pV=nRT$. Separate variables to obtain $TV^{\gamma-1}=\mathrm{constant}$, using $R/C_V=\gamma-1$.

Substituting the ideal-gas equation gives $pV^\gamma=\mathrm{constant}$ and $T_2/T_1=(p_2/p_1)^{(\gamma-1)/\gamma}$. Temperatures and pressures in the ratio must be absolute. Integrating $p=K V^{-\gamma}$ gives a second expression, $W_{\rm by}=(p_1V_1-p_2V_2)/(\gamma-1)$. It is positive for an expansion and negative for a compression along this path.

@ point method | If the volume ratio is given, calculate $p_2=p_1(V_1/V_2)^\gamma$ and $T_2=T_1(V_1/V_2)^{\gamma-1}$. To obtain a temperature change, subtract the initial absolute temperature from the final one. Convert a starting Celsius temperature by adding $273.15$. The NTP calculation uses $273.15\,\mathrm K$ for its initial temperature.

A quick process can exchange little heat, but the reversible state relations need a stronger assumption. In a tyre-burst estimate, the standard PYQ model treats the selected gas as undergoing an ideal isentropic pressure drop to the surroundings. Actual venting is irreversible and the tyre is an open system while air leaves.

@ point check | In the tyre model, use the ambient final pressure of one atmosphere and treat the given initial pressure as absolute unless the paper specifies gauge pressure. For endpoint work in the piston problems, pair kilopascals with litres to obtain joules.

@ example compression | For an ideal gas compressed reversibly and adiabatically from $4.0$ to $3.0\,\mathrm L$ at $T_1=300\,\mathrm K$ and $\gamma=1.4$, the ratio is $T_2/T_1=(4/3)^{0.4}$. Thus $T_2\approx337\,\mathrm K$. With $n=0.10\,\mathrm{mol}$ and $C_V=20.8\,\mathrm{J\,mol^{-1}\,K^{-1}}$, the work done by the gas is about $-76\,\mathrm J$.

### Practice

1. A fixed amount of ideal gas at $295\,\mathrm K$ and $110\,\mathrm{kPa}$ is compressed reversibly and adiabatically to $0.60$ times its initial volume. With $\gamma=1.40$, find the final absolute pressure and temperature.
2. An ideal gas starts at $150\,\mathrm{kPa}$ and $2.0\,\mathrm L$ and expands reversibly and adiabatically to $3.0\,\mathrm L$. Use $\gamma=1.40$. Find the final pressure and the work done by the gas.
