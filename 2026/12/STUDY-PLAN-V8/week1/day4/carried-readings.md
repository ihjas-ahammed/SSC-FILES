# Readings carried from Day 3

Written and checked for Day 2, held on Day 3 by the two-headings rule. Not built yet; see [carried.md](carried.md).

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
