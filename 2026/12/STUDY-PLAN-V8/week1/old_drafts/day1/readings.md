# Week 1 · Day 1

## Potential steps and tunnelling

@ Nanoscience and Technology: 1, 2

### Reading

@ cue d-profile | A **potential-energy profile** shows the energy $V(x)$ that a particle has because of its position $x$. A particle that moves in from the left has total energy $E$. Where $V$ is constant, the **kinetic energy** is $E-V$. This difference decides whether the wave oscillates or decays. The wavefunction $\psi(x)$ obeys the Schrödinger equation

$$-\frac{\hbar^2}{2m}\psi''+V\psi=E\psi,$$

where $m$ is the mass, $\hbar$ is the reduced Planck constant, and $\psi''=d^2\psi/dx^2$ is the curvature of the graph of $\psi$. Rearranged, $\psi''=-\dfrac{2m}{\hbar^2}(E-V)\psi$. So the curvature depends on $E-V$.

@ wide wstep | Draw the apparatus first. The staircase is the potential $V(x)$. In region 1 the kinetic energy is $E$. In region 2 it is $E-V_0$. A wave arrives from the left, part of it reflects, and part of it is transmitted.

@ figure step-water | A water wave meets a raised channel floor. Most of the wave moves on over the step. A smaller wave comes back. A quantum wave behaves the same way at a potential step.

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

@ cue d-probcurrent | **Use the probability current.** The **probability current** measures how much probability crosses a section per unit time. For a wave $Ae^{ikx}$ it is $j=\dfrac{\hbar k}{m}|A|^2$. So the incident, reflected, and transmitted currents are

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

@ figure barrier-wave | The wave fades inside the thin wall. A smaller wave appears on the far side.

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

@ figure stm3d | A sharp metal tip hovers a tiny distance above a sample. The empty gap is the barrier. A small bias voltage pushes electrons across it as a tunnelling current.

@ wide wstm | Label the parts. The tip is the sharp metal probe. The sample is the surface being scanned. The gap $d$ is the empty space between them. The bias $V$ is the small voltage between tip and sample. The current $I$ is the electron flow across the gap. Because $I\propto T\propto e^{-2\kappa d}$, a tiny increase in $d$ sharply reduces $I$.

In a scanning tunnelling microscope, this strong dependence of current on gap width gives a sensitive measure of surface height. A bump of height $0.1\,\mathrm{nm}$ changes $d$ enough to alter $I$ by a large factor.

@ point check | At fixed energy and barrier height, divide the new transmission by the old one. The fixed prefactor cancels, leaving $T_{\rm new}/T_{\rm old}=e^{-2\kappa(d_{\rm new}-d_{\rm old})}$. Use matching length units for $d$ and $\kappa^{-1}$.

### Practice

1. A particle meets an upward step with $E=2V_0$. Find $k_2/k_1$, the reflection probability, and the transmission probability.
2. For a thick barrier with $\kappa=5\,\mathrm{nm}^{-1}$, increase the width by $0.20\,\mathrm{nm}$. Find the factor by which the transmission changes when the prefactor stays fixed.
3. In the step derivation, the matching conditions gave $1+r=t$ and $k_1(1-r)=k_2t$. Take $k_2=3k_1$. Find $r$ and $t$, then check that $R+T=1$.

## Transistor action and faithful amplification

@ Electronics II: 1, 4, 27, 28, 29, 30

### Reading

#### The transistor and its three terminals

@ cue d-bjt | A **bipolar junction transistor** (BJT) has three doped regions: an **emitter** (E), a thin **base** (B), and a **collector** (C). In an NPN transistor the emitter and collector are N-type and the base is P-type. This makes two **junctions**: junction 1 between emitter and base, and junction 2 between base and collector.

@ wide npn | Look at the structure first. The emitter sends electrons into the base. The base is thin, so most electrons cross it. The collector gathers them.

@ figure npn-flow | Most electrons from the emitter cross the thin base and reach the collector. A few leave through the base lead. These few make the base current.

@ cue d-biasdiode | **Forward bias** on a junction means the P side is made more positive than the N side. Current flows easily. **Reverse bias** means the opposite. Almost no current flows. The state of the two junctions gives three **operating regions**.

- **Cutoff:** both junctions are reverse biased. Almost no current flows.
- **Forward-active:** junction 1 is forward biased and junction 2 is reverse biased. The collector current is controlled by the base current.
- **Saturation:** both junctions are forward biased. Increasing the base current no longer increases the collector current.

@ cue d-currentgain | Define the currents before using them. $I_B$, $I_C$, and $I_E$ are the base, collector, and emitter currents. They obey $I_E=I_C+I_B$. The **current gain** of the common-emitter connection is $\beta=I_C/I_B$ in the active region. The **common-base current gain** is $\alpha=I_C/I_E$. Because $I_B$ is much smaller than $I_C$, $\alpha$ is slightly below $1$ and $\beta$ is large. Use $I_B$ and $I_C$ for steady values, and $\Delta I_B$ and $\Delta I_C$ for signal-driven changes. In the forward-active region, $\Delta I_C\approx\beta\Delta I_B$.

@ point prerequisite | In an NPN transistor, active operation needs the base–emitter junction forward biased and the base–collector junction reverse biased. With the usual current directions, $I_E=I_C+I_B$. When leakage is negligible, $I_C\simeq\beta I_B$. Cutoff gives very little collector current. In saturation, both junctions are forward biased and increasing base current no longer gives the calculated active-region collector current.

#### The common-emitter circuit

@ cue d-commonemitter | In a **common-emitter** amplifier, the emitter is the shared reference for the input and the output. The input signal $v_i$ goes between base and emitter. The output $v_o$ is taken between collector and emitter. The supply $V_{CC}$ feeds the collector through the **collector resistor** $R_C$.

@ wide ce | Label the diagram. Input: $v_i$ enters through the coupling capacitor $C_{\rm in}$ to the base. Output: $v_o$ is taken at the collector. Shared reference: the emitter side is common to both. Supply: $+V_{CC}$ at the top. $R_C$ is fixed.

Follow one signal swing. The collector voltage is $v_C=V_{CC}-I_CR_C$.

1. The input signal rises, so $I_B$ rises.
2. $I_C\approx\beta I_B$ rises.
3. The voltage drop $I_CR_C$ across the fixed $R_C$ rises.
4. The collector voltage $V_{CC}-I_CR_C$ falls.

So the output goes down when the input goes up. This is **phase reversal**.

@ cue phase | **Phase reversal** is the $180^\circ$ shift from input to output in the common-emitter voltage stage. When collector current rises, the drop across $R_C$ rises, so the collector voltage falls.

@ wide cewave | The two traces are mirror images about their midlines. The output can be larger than the input and inverted without being distorted. The shape is the same as the input shape. It is only scaled and flipped.

@ figure pipe-valve | A thin control pipe opens a valve in a thick main pipe. A small base current controls a much larger collector current.

#### Bias: setting the operating point first

@ cue d-dcpoint | A transistor needs a steady **DC operating point** before a signal arrives. This is the **bias**. The **zero-signal collector current** is the collector current when no signal is applied. Without bias, the signal would swing the base into cutoff on one half-cycle. The output would then lose that half.

@ wide bias | A voltage divider $R_1$, $R_2$ sets the base voltage $V_B$. The emitter resistor $R_E$ stabilises the current. If $I_C$ rises, the drop across $R_E$ rises. The base–emitter voltage falls, which pushes the current back down.

In the simple active-region model the zero-signal collector current is $I_C\approx\beta I_B$. A small-signal stage can use a few hundred ohms to roughly $1\,\mathrm{k}\Omega$ for $R_E$. Select the actual value from the required emitter voltage and bias current.

@ cue clipping | **Faithful amplification** preserves the input waveform shape at the output. Bias the transistor in the active region and keep the signal swing clear of cutoff and saturation. A larger signal can flatten one or both peaks.

@ cue d-couplingcap | The **input coupling capacitor** $C_{\rm in}$ passes the signal and blocks the steady DC level. It stops the source's DC voltage or resistance from changing the base bias. Its reactance magnitude is $X_C=1/(2\pi fC)$ at frequency $f$ for capacitance $C$. A steady current ($f=0$) sees an infinite reactance. Lower frequencies are attenuated more than higher ones.

@ figure capacitor-plates | The plates are separated by an insulating dielectric. A steady DC current cannot cross that gap. A changing signal charges and discharges the plates, so AC current can flow in the external leads.

#### Leakage current, derived

@ cue d-leakage | $I_{CBO}$ is the **leakage current** of the collector junction. It is the collector-to-base current when the emitter is open, that is, the emitter lead is not connected to anything. Then $I_E=0$ and only thermally generated carriers cross the reverse-biased junction.

@ wide leak | With the emitter open, the only collector current is the leakage $I_{CBO}$. With the emitter connected, the collector current has two parts: the fraction $\alpha$ of the emitter current that crosses the base, plus the leakage.

Start from the two relations. The first says the collector collects the fraction $\alpha$ of the emitter current, plus the leakage. The second is the current balance of the transistor:

$$I_C=\alpha I_E+I_{CBO},\qquad I_E=I_C+I_B.$$

Substitute $I_E$ from the second into the first:

$$I_C=\alpha(I_C+I_B)+I_{CBO}=\alpha I_C+\alpha I_B+I_{CBO}.$$

Collect the $I_C$ terms on the left:

$$I_C(1-\alpha)=\alpha I_B+I_{CBO}$$

$$I_C=\frac{\alpha}{1-\alpha}I_B+\frac{1}{1-\alpha}I_{CBO}.$$

From $\beta=I_C/I_B$ in the leak-free case, $\beta=\dfrac{\alpha}{1-\alpha}$. Then $\dfrac{1}{1-\alpha}=1+\dfrac{\alpha}{1-\alpha}=\beta+1$. So

$$I_C=\beta I_B+(\beta+1)I_{CBO}.$$

The leakage term is normally neglected in simple room-temperature bias calculations. Use $I_C\approx\beta I_B$ when $(\beta+1)I_{CBO}\ll\beta I_B$.

@ point method | With supply and emitter voltage fixed, use $\Delta v_o=-R_C\Delta I_C$. A milliampere through a kilohm gives one volt. In the capacitor formula, enter $f$ in hertz and $1\,\mu\mathrm F=10^{-6}\,\mathrm F$ to obtain $X_C$ in ohms. The larger series reactance reduces the signal delivered to the same input resistance.

@ example phase | A base-current increase of $3\,\mu\mathrm{A}$ with $\beta=100$ gives a collector-current increase of $0.30\,\mathrm{mA}$. For a simple stage with $R_C=2\,\mathrm{k}\Omega$ and a fixed emitter voltage, the output falls by $0.60\,\mathrm{V}$.

### Practice

1. A common-emitter stage has $\beta=120$, $R_C=2.2\,\mathrm{k}\Omega$, and a fixed emitter voltage. Calculate the collector-current and collector-voltage changes when the base current rises by $5\,\mu\mathrm{A}$.
2. A $1\,\mu\mathrm F$ input coupling capacitor feeds a high-resistance amplifier. Compare the capacitor reactance at $100\,\mathrm{Hz}$ and $1\,\mathrm{kHz}$. Explain which frequency sees greater attenuation from the capacitor.
3. A transistor has $\beta=80$ and $I_{CBO}=2\,\mu\mathrm A$ with $I_B=30\,\mu\mathrm A$. Use $I_C=\beta I_B+(\beta+1)I_{CBO}$. Find $I_C$, and the percentage by which the simple $\beta I_B$ estimate is low.

## Bias, load lines, and the operating point

@ Electronics II: 3, 6, 12, 13, 16, 23, 26

### Reading

@ cue d-laws | Two circuit laws are used throughout. **Ohm's law** says the voltage across a resistor is $V=IR$ for current $I$ and resistance $R$. **Kirchhoff's voltage law** (KVL) says the voltage drops around any closed loop add up to the supply voltage that drives the loop. In the amplifier circuit, let $V_{CC}$ be the DC supply, $V_{CE}$ the collector-to-emitter voltage, and $R_C$ and $R_E$ the collector and emitter resistances. The loop runs from the supply through $R_C$, through the transistor from collector to emitter, through $R_E$, and to ground.

@ wide bias | The voltage divider $R_1$, $R_2$ sets the base voltage $V_B$. The loop that matters for the load line goes up from ground through $R_E$, the transistor, and $R_C$ to $+V_{CC}$.

Apply KVL round that loop:

$$V_{CC}=I_CR_C+V_{CE}+I_ER_E.$$

When the base current is small, $I_E=I_C+I_B\approx I_C$. Then

$$V_{CE}\approx V_{CC}-I_C(R_C+R_E).$$

@ point prerequisite | Kirchhoff's voltage law makes the branch drops add to the supply, and Ohm's law gives each resistor drop as $IR$. With negligible leakage, use $I_{CQ}\approx\beta I_{BQ}$ when the paper supplies the zero-signal base current. In a voltage-divider circuit, take $V_{BE}$ from the question and check whether the base current is small relative to the divider current.

@ cue load | The **d.c. load line** plots the combinations of $V_{CE}$ and $I_C$ permitted by the supply and resistors. Find its intercepts by setting one variable to zero at a time.

@ cue d-cutoffsw | Derive the two intercepts from $V_{CE}=V_{CC}-I_C(R_C+R_E)$. For **cutoff**, the transistor carries no current, so $I_C=0$ and the whole supply appears across it:

$$I_C=0\ \Longrightarrow\ V_{CE}=V_{CC}.$$

@ cue d-satsw | For **saturation**, the transistor acts as a short from collector to emitter, so $V_{CE}\approx0$ and only the resistors limit the current:

$$V_{CE}=0\ \Longrightarrow\ I_C=\frac{V_{CC}}{R_C+R_E}.$$

The straight line between these two points on the $I_C$–$V_{CE}$ axes is the DC load line. Its slope is $-1/(R_C+R_E)$.

@ cue d-qpoint | The **operating point**, or Q-point, is the no-signal pair $(V_{CEQ},I_{CQ})$. It lies where the load line meets the transistor characteristic for the chosen base current. A **transistor characteristic** is the measured curve of $I_C$ against $V_{CE}$ at one fixed $I_B$. The Q-point sets how much output swing is available before cutoff or saturation. A Q-point near the middle of the load line leaves room for both swings.

**Voltage-divider bias.** Take $R_1$ above the base node and $R_2$ below it. When the base draws negligible current, the same current $I_d$ flows through both resistors in series:

$$I_d=\frac{V_{CC}}{R_1+R_2}.$$

The base voltage is the drop across $R_2$ alone:

$$V_B=I_dR_2=V_{CC}\,\frac{R_2}{R_1+R_2}.$$

Then the emitter voltage is $V_E=V_B-V_{BE}$, where $V_{BE}$ is the base–emitter junction voltage (about $0.7\,\mathrm V$ for silicon, or given in the question). Ohm's law across $R_E$ gives $I_E=V_E/R_E$, and $I_C\approx I_E$. **Why it is stable:** if $I_C$ rises, $V_E=I_ER_E$ rises. $V_B$ is held by the divider, so $V_{BE}=V_B-V_E$ falls. A smaller $V_{BE}$ lowers the base current, which pushes $I_C$ back down.

@ cue d-thevenin | With appreciable base current, the divider is loaded and $V_B$ is lower. Replace the divider with its **Thevenin equivalent**, a single source in series with a single resistance that behaves the same as seen from the base. Its source is the open-circuit divider voltage, and its resistance is $R_1$ and $R_2$ in parallel (supply set to zero):

$$V_{\rm th}=V_{CC}\frac{R_2}{R_1+R_2},\qquad R_{\rm th}=R_1\parallel R_2=\frac{R_1R_2}{R_1+R_2}.$$

Write KVL round the base loop. It goes from the Thevenin source, through $R_{\rm th}$, the base–emitter junction, and $R_E$:

$$V_{\rm th}=I_BR_{\rm th}+V_{BE}+I_ER_E.$$

Put in $I_E=I_B+I_C=(\beta+1)I_B$ and solve for $I_B$:

$$V_{\rm th}-V_{BE}=I_B\left[R_{\rm th}+(\beta+1)R_E\right]$$

$$I_B=\frac{V_{\rm th}-V_{BE}}{R_{\rm th}+(\beta+1)R_E}.$$

@ cue parallel | The **effective AC collector load** is the resistance seen by the signal. If the coupling capacitor acts as a short at the signal frequency and the supply is at AC ground, the collector sees $R_C\parallel R_L=R_CR_L/(R_C+R_L)$, where $R_L$ is the external load.

@ cue d-acground | Derive it. For a signal, the supply is an ideal DC source with zero AC voltage across it, so its terminal is **AC ground**, the same as ground for signals. The coupling capacitor passes the signal, so $R_L$ is connected from the collector to ground. Then $R_C$ and $R_L$ have the same voltage $v$ across them. The currents add at the collector node:

$$i=\frac{v}{R_C}+\frac{v}{R_L}.$$

The effective load is $R_{\rm ac}=v/i$. Divide the equation by $v$ and invert:

$$\frac{1}{R_{\rm ac}}=\frac{1}{R_C}+\frac{1}{R_L}\quad\Longrightarrow\quad R_{\rm ac}=\frac{R_CR_L}{R_C+R_L}.$$

The AC load line through the Q-point has slope $-1/R_{\rm ac}$. It is steeper than the DC line because $R_{\rm ac}<R_C$.

@ point check | For the DC line, open the coupling capacitors. The intercepts are $(V_{CC},0)$ and $(0,V_{CC}/(R_C+R_E))$ in the small-base-current model. For a midband AC calculation, replace the coupling capacitors with shorts and an ideal DC supply with AC ground.

@ example load-example | In a stage with $V_{CC}=10\,\mathrm V$, $R_C=4\,\mathrm{k}\Omega$, and $R_E=1\,\mathrm{k}\Omega$, approximate $I_E=I_C$. The intercepts follow from the formulas. Cutoff: $V_{CE}=V_{CC}=10\,\mathrm V$. Saturation: $I_C=10\,\mathrm V/(4\,\mathrm{k}\Omega+1\,\mathrm{k}\Omega)=2\,\mathrm{mA}$. If $I_C=1.2\,\mathrm{mA}$ at rest, the resistors drop $1.2\,\mathrm{mA}\times5\,\mathrm{k}\Omega=6\,\mathrm V$. KVL then leaves $V_{CE}=10-6=4\,\mathrm V$.

### Practice

1. A voltage divider has $R_1=36\,\mathrm{k}\Omega$, $R_2=12\,\mathrm{k}\Omega$, and $V_{CC}=12\,\mathrm V$. With light base loading, $V_{BE}=0.7\,\mathrm V$, $R_E=1\,\mathrm{k}\Omega$, $R_C=2\,\mathrm{k}\Omega$, and $I_C\approx I_E$, find both intercepts and the Q-point.
2. A collector has $R_C=4.7\,\mathrm{k}\Omega$ and sees a $10\,\mathrm{k}\Omega$ AC load through a large coupling capacitor. Find the effective collector load. Explain how to account for the external load when drawing the DC load line.

## Amplifier stages, coupling, and frequency response

@ Electronics II: 5, 11, 15, 18, 19, 20, 21

### Reading

@ cue d-vgain | A single-stage amplifier uses one active gain stage. A multistage amplifier applies one stage's output to the next. The **voltage gain** of a stage is the ratio of output signal voltage to input signal voltage, $A_v=v_o/v_i$.

@ wide wcascade | Draw it first. The first stage multiplies its input by $A_1$ and the second stage multiplies that result by $A_2$.

Follow the signal through two stages. The first stage output is $v_2=A_1v_1$. The second stage output is $v_3=A_2v_2$. Substitute:

$$v_3=A_2(A_1v_1)\quad\Longrightarrow\quad A=\frac{v_3}{v_1}=A_1A_2.$$

@ cue d-loaded | So the overall voltage gain is the product of the stage gains. The gain of each stage must be the **loaded** gain. The next stage has an input resistance $R_{\rm in2}$, and it forms a voltage divider with the output resistance $R_{\rm out1}$ of the first stage. If the first stage has open-circuit gain $A_{\rm oc}$, the voltage that reaches the second stage input is

$$v_2=A_{\rm oc}v_1\,\frac{R_{\rm in2}}{R_{\rm out1}+R_{\rm in2}},$$

so the loaded gain is $A_1=A_{\rm oc}R_{\rm in2}/(R_{\rm out1}+R_{\rm in2})$. A small $R_{\rm in2}$ lowers $A_1$.

@ point prerequisite | At a resistive signal port, average power is $P=V_{\rm rms}I_{\rm rms}$ and current is voltage divided by resistance. At an active BJT, collector signal current is approximately $\beta$ times base signal current. Use $\beta$ as the amplifier current gain only when the problem takes input current as base current and output current as collector current.

@ cue d-coupling | With **RC coupling**, a capacitor and a resistor join one stage to the next. The capacitor passes the AC output to the next stage and blocks DC, so each stage can have its own bias. The circuit is simple and works well over a broad audio range. In **direct coupling**, the output of one stage connects straight to the input of the next. The next stage receives the preceding stage's DC level as well as its signal. The stages need no coupling capacitor or transformer, which keeps that connection compact. Direct coupling supports very low frequencies and DC, and makes bias drift propagate through the chain.

**Why a coupling capacitor reduces low-frequency gain.** The capacitor in series with the next stage's input resistance $R$ forms a voltage divider. The capacitor's impedance is $1/(j\omega C)$ with $\omega=2\pi f$. The fraction of the signal that reaches $R$ is

$$\frac{v_R}{v_{\rm in}}=\frac{R}{R+\dfrac{1}{j\omega C}}=\frac{1}{1-\dfrac{j}{\omega RC}},$$

$$\left|\frac{v_R}{v_{\rm in}}\right|=\frac{1}{\sqrt{1+\dfrac{1}{(\omega RC)^2}}}.$$

At high frequency this is close to $1$. At low frequency it falls. It equals $1/\sqrt2$ when $\omega RC=1$, which gives the lower cutoff frequency

$$f_L=\frac{1}{2\pi RC}.$$

@ cue response | **Bandwidth** is the interval between the lower and upper cutoff frequencies, $f_L$ and $f_H$. For the usual amplifier response, the gain magnitude at each cutoff is the midband value divided by $\sqrt{2}$.

@ cue d-midband | In the picture, the gain is roughly constant in the middle (the **midband**). It falls below $f_L$ and above $f_H$. The dashed line marks $A_{\rm mid}/\sqrt2$, where the curve crosses the two cutoff frequencies.

Coupling and emitter-bypass capacitors reduce gain at low frequency. At high frequency, internal junction and stray capacitances reduce gain. Between the cutoffs, gain is approximately constant. The coupling capacitors have larger reactance at low frequency and lose more signal in series. A low-frequency emitter-bypass capacitor also leaves more emitter resistance in the signal path. At high frequency, stray and junction capacitances have smaller reactance and divert signal current.

Define voltage gain $A_v=V_o/V_i$, current gain $A_i=I_o/I_i$, and power gain $G_P=P_o/P_i$. At resistive input and output ports, $P=VI$, so

$$G_P=\frac{V_oI_o}{V_iI_i}=A_vA_i.$$

Use $f_H-f_L$ in hertz for bandwidth, with $1\,\mathrm{kHz}=1000\,\mathrm{Hz}$.

@ cue d-decibel | **Decibels, derived.** The **bel** compares two powers by $\log_{10}(P_o/P_i)$. One **decibel** is a tenth of a bel, so the gain in decibels is

$$G_{\rm dB}=10\log_{10}\frac{P_o}{P_i}.$$

For equal resistances $R$ at input and output, $P=V^2/R$, so $P_o/P_i=(V_o/V_i)^2$. Then

$$G_{\rm dB}=10\log_{10}\left(\frac{V_o}{V_i}\right)^2=20\log_{10}\left|\frac{V_o}{V_i}\right|.$$

Logarithms turn products into sums, so cascaded gains in decibels add: $\log(A_1A_2)=\log A_1+\log A_2$. At a cutoff, the voltage gain is $A_{\rm mid}/\sqrt2$, so the power is half the midband power. The gain falls by $10\log_{10}(1/2)\approx-3.01\,\mathrm{dB}$. That is why the cutoffs are called the $3\,\mathrm{dB}$ points.

@ point method | Find $G_P$ as a linear ratio before multiplying by $P_i$. Convert the result to decibels with $10\log_{10}G_P$. An input in microwatts gives an output in microwatts until you convert using $10^6\,\mu\mathrm W=1\,\mathrm W$.

@ example cascade | Two loaded stages have voltage gains of magnitude $8$ and $5$. The cascade gain magnitude is $40$, or $20\log_{10}40\approx32.0\,\mathrm{dB}$ as a voltage-gain level. If a distinct amplifier has power gain $40$ and takes $2\,\mathrm{mW}$ at its input, its output power is $80\,\mathrm{mW}$.

### Practice

1. A stage has a midband gain of $120$, with cutoffs at $80\,\mathrm{Hz}$ and $16\,\mathrm{kHz}$. Find the gain magnitude at either cutoff and the bandwidth.
2. At resistive ports, an amplifier has $|A_v|=18$ and $|A_i|=25$. Calculate its power gain, power gain in decibels, and output power for an input of $80\,\mu\mathrm W$.

## Negative voltage feedback

@ Electronics II: 2, 17, 22, 24

### Reading

@ cue d-feedback | **Feedback** returns a fraction of an amplifier's output to its input. Let $v_s$ be the applied input signal, $v_i$ the amplifier input after the returned signal is mixed in, and $v_o$ the output. The **open-loop gain** is the gain without feedback, $A=v_o/v_i$. A network returns a fraction $m$ of the output, so the returned voltage is $mv_o$. The return fraction and the gain are dimensionless.

Draw the loop first (see the figure beside the next definition). The summing node subtracts the returned signal $mv_o$ from the applied input $v_s$. The amplifier $A$ acts on the difference. The output $v_o$ returns through the network $m$.

@ point prerequisite | A voltage is measured between two nodes. Divide the output amplitude by the input amplitude, both in the same units, to find voltage gain. A resistive divider can return a fixed fraction of the output. A multiplying gain and a returning fraction combine by multiplication around the loop.

@ cue feedback | With **negative feedback**, the returned signal opposes the applied input. In this model $v_i=v_s-mv_o$, so solving $v_o=A(v_s-mv_o)$ gives $A_f=A/(1+Am)$.

**Derive the closed-loop gain.** The summing node subtracts the returned signal:

$$v_i=v_s-mv_o.$$

The amplifier gives $v_o=Av_i$. Substitute $v_i$:

$$v_o=A(v_s-mv_o)=Av_s-Amv_o.$$

Collect the $v_o$ terms on the left:

$$v_o(1+Am)=Av_s\quad\Longrightarrow\quad A_f=\frac{v_o}{v_s}=\frac{A}{1+Am}.$$

@ cue d-loopgain | The product $Am$ is the **loop gain**. The factor $1+Am$ is larger than $1$, so negative feedback lowers the gain.

**Gain stabilisation.** Differentiate $A_f=A/(1+Am)$ with respect to $A$ for fixed $m$:

$$\frac{dA_f}{dA}=\frac{(1+Am)-Am}{(1+Am)^2}=\frac{1}{(1+Am)^2}.$$

Divide by $A_f$ to get the fractional change:

$$\frac{dA_f}{A_f}=\frac{1}{(1+Am)^2}\cdot\frac{1+Am}{A}\,dA=\frac{1}{1+Am}\,\frac{dA}{A}.$$

A change in the open-loop gain is reduced by the factor $1+Am$ in the closed-loop gain.

**Bandwidth.** Suppose that the open-loop gain falls at high frequency as $A(f)=A_0/(1+jf/f_H)$, where $A_0$ is the midband gain and $f_H$ the upper cutoff. Put this in $A_f=A/(1+Am)$:

$$A_f=\frac{\dfrac{A_0}{1+jf/f_H}}{1+\dfrac{mA_0}{1+jf/f_H}}=\frac{A_0}{1+jf/f_H+mA_0}.$$

Factor $1+mA_0$ out of the denominator:

$$A_f=\frac{A_0/(1+mA_0)}{1+j\dfrac{f}{f_H(1+mA_0)}}.$$

This has the same form as the open-loop response. The midband gain is divided by $1+mA_0$, and the upper cutoff is multiplied by it:

$$f_{Hf}=f_H(1+mA_0).$$

Gain falls and bandwidth rises by the same factor, so their product is unchanged.

The remaining effects of voltage-series feedback are stated here. It reduces in-loop distortion by the factor $1+Am$ when the loop remains stable. Input resistance rises, and output resistance falls, because the connection samples output voltage and mixes the returned signal in series with the input. Other feedback connections give other impedance changes.

For a measured gain without feedback and a lower gain with feedback, invert the closed-loop gain. Since $A_f=A/(1+Am)$,

$$\frac{1}{A_f}=\frac{1+Am}{A}=\frac{1}{A}+m\quad\Longrightarrow\quad m=\frac{1}{A_f}-\frac{1}{A}.$$

Use the input at the same output level for both measurements.



@ point method | For known $A$ and $m$, calculate the denominator $1+Am$ and divide $A$ by it. When measured voltages are given, first find the two ratios $A=v_o/v_i$ without feedback and $A_f=v_o/v_s$ with feedback. Gain stabilization, distortion reduction, wider bandwidth, and the impedance changes describe a stable voltage-series feedback circuit.

@ example feedback | If $A=250$ and $m=0.020$, the loop-gain magnitude at midband is $5$ and the closed-loop gain is $250/6\approx41.7$. When the open-loop gain changes to $275$, the new closed-loop value is $275/6.5\approx42.3$.

### Practice

1. An amplifier has open-loop gain $600$ and returns $0.015$ of the output as negative feedback. Find its closed-loop gain. Repeat for an open-loop gain of $660$.
2. For an output of $8\,\mathrm V$, an amplifier needs $0.10\,\mathrm V$ at its input without feedback and $0.40\,\mathrm V$ with feedback. Find both gains and the feedback fraction.

## Positive feedback and oscillators

@ Electronics II: 7, 8, 9, 10, 14, 25

### Reading

@ cue d-oscillator | An **oscillator** converts DC supply power to a periodic output with no input signal. A frequency-selective network returns an output signal to the amplifier. At the intended frequency the returned signal reinforces the input signal after one complete trip through the loop. This is **positive feedback**.

In the block diagram for the cue below, the loop is the same as for negative feedback. The returned signal $\beta_fv_o$ now adds to the input instead of subtracting.

**Derive the closed-loop gain with positive feedback.** The summing node now adds:

$$v_i=v_s+\beta_fv_o,\qquad v_o=Av_i.$$

Substitute and collect:

$$v_o=A(v_s+\beta_fv_o)\quad\Longrightarrow\quad v_o(1-A\beta_f)=Av_s,$$

$$A_f=\frac{v_o}{v_s}=\frac{A}{1-A\beta_f}.$$

An oscillator has an output with no applied input, $v_s=0$. That is possible with $v_o\ne0$ only if the denominator is zero, $1-A\beta_f=0$, that is $A\beta_f=1$. A complex number equal to $1$ has magnitude $1$ and phase $0^\circ$ (mod $360^\circ$). This gives the condition below.

@ point prerequisite | Capacitor reactance falls as frequency rises, while inductor reactance $X_L=2\pi fL$ rises. Two series capacitors give $1/C_T=1/C_1+1/C_2$. In an ideal LC circuit, equating $2\pi fL$ with $1/(2\pi fC_T)$ gives the resonant frequency.

@ cue oscillator | The **Barkhausen condition** for a sustained sinusoid is a loop magnitude $|A\beta_f|=1$ and a net loop phase of $0^\circ$ modulo $360^\circ$. Here $\beta_f$ is the feedback ratio. For self-starting, small-signal loop gain normally exceeds unity at the intended frequency and then falls as amplitude grows.

@ cue d-colpitts | In a **Colpitts oscillator**, the **tank circuit**, a parallel inductor and capacitor that set the frequency, contains an inductor $L$ and a capacitive divider made of $C_1$ and $C_2$. A point between the capacitors supplies the feedback.

@ wide colpitts | The inductor $L$ is across the two series capacitors. The tap between $C_1$ and $C_2$ feeds back to the amplifier.

**Series capacitance.** Two capacitors in series carry the same charge $Q$. The voltages add:

$$V=\frac{Q}{C_1}+\frac{Q}{C_2}=\frac{Q}{C_T},$$

$$\frac{1}{C_T}=\frac{1}{C_1}+\frac{1}{C_2}\quad\Longrightarrow\quad C_T=\frac{C_1C_2}{C_1+C_2}.$$

**Resonant frequency.** At resonance the inductor reactance $X_L=2\pi fL$ equals the capacitor reactance $X_C=1/(2\pi fC_T)$:

$$2\pi f_0L=\frac{1}{2\pi f_0C_T}\quad\Longrightarrow\quad f_0^2=\frac{1}{4\pi^2LC_T},$$

$$f_0=\frac{1}{2\pi\sqrt{LC_T}}.$$

Energy alternates between the tank capacitor's electric field and the inductor's magnetic field. The amplifier replenishes losses from the DC supply. The two ends of the capacitive divider swing oppositely relative to its tap. In a common-emitter Colpitts circuit this phase reversal complements the amplifier's phase reversal, so the loop returns a reinforcing signal. This configuration is suitable for radio-frequency oscillation.

**RC phase-shift oscillator, derived.** The inverting amplifier supplies $180^\circ$. A three-section RC ladder, with a series capacitor $C$ and a shunt resistor $R$ in each section, must supply the other $180^\circ$. Use $Z=1/(j\omega C)$ for each capacitor. Let the amplifier output $V_o$ drive the ladder, with loop currents $I_1$, $I_2$, $I_3$ in the three loops, and the feedback voltage $V_f=I_3R$ across the last resistor. KVL in each loop gives

$$\begin{aligned}V_o&=(Z+R)I_1-RI_2,\\ 0&=-RI_1+(Z+2R)I_2-RI_3,\\ 0&=-RI_2+(Z+2R)I_3.\end{aligned}$$

Solve for $I_3$ by Cramer's rule. The determinant of the coefficients is

$$\begin{aligned}\Delta&=(Z+R)\big[(Z+2R)^2-R^2\big]-R^2(Z+2R)\\&=Z^3+5Z^2R+6ZR^2+R^3,\end{aligned}$$

and the numerator for $I_3$ is $V_oR^2$. So

$$\beta_f=\frac{V_f}{V_o}=\frac{I_3R}{V_o}=\frac{R^3}{Z^3+5Z^2R+6ZR^2+R^3}.$$

Write $Z=-j\alpha R$ with $\alpha=1/(\omega RC)$. Then $Z^2=-\alpha^2R^2$ and $Z^3=j\alpha^3R^3$, so

$$\beta_f=\frac{1}{(1-5\alpha^2)-j(6\alpha-\alpha^3)}.$$

The ladder shifts phase by exactly $180^\circ$ when $\beta_f$ is real and negative, that is when the imaginary part vanishes:

$$6\alpha-\alpha^3=0\quad\Longrightarrow\quad\alpha^2=6,$$

$$\omega_0RC=\frac{1}{\sqrt6}\quad\Longrightarrow\quad f_0=\frac{1}{2\pi RC\sqrt6}.$$

@ cue d-wien | At that frequency $\beta_f=1/(1-30)=-1/29$. The Barkhausen condition $|A\beta_f|=1$ requires an amplifier gain magnitude $|A|=29$, with the amplifier's own $180^\circ$ making the loop phase $360^\circ$. The equal-component **Wien bridge** oscillator instead gives $f_0=1/(2\pi RC)$ at zero network phase and uses a noninverting amplifier with steady gain near $3$.

@ point method | For a target phase-shift frequency, isolate $R=1/(2\pi f_0 C\sqrt6)$. Before calculating either oscillator, use hertz, farads, and henries. One nanofarad is $10^{-9}$ farad and one microhenry is $10^{-6}$ henry.

@ example colpitts | Use $C_1=1\,\mathrm{nF}$, $C_2=3\,\mathrm{nF}$, and $L=20\,\mu\mathrm H$. First, $C_T=\dfrac{1\times3}{1+3}\,\mathrm{nF}=0.75\,\mathrm{nF}=7.5\times10^{-10}\,\mathrm F$. Then $LC_T=(2\times10^{-5})(7.5\times10^{-10})=1.5\times10^{-14}\,\mathrm s^2$ and $\sqrt{LC_T}=1.225\times10^{-7}\,\mathrm s$. So $f_0=1/(2\pi\times1.225\times10^{-7})\approx1.30\,\mathrm{MHz}$. Reducing either capacitor raises the ideal frequency if the inductor is fixed.

### Practice

1. Find the ideal frequency of a Colpitts oscillator with $L=33\,\mu\mathrm H$, $C_1=1\,\mathrm{nF}$, and $C_2=2.2\,\mathrm{nF}$.
2. In an equal-component RC phase-shift oscillator, each capacitor is $22\,\mathrm{nF}$ and the target is $1\,\mathrm{kHz}$. Find the resistance per section and state the phase and gain conditions for sustained oscillation.

## Thermal equilibrium and quasistatic change

@ Thermodynamics: 2, 3, 4, 9, 13, 22

### Reading

@ cue d-system | A **system** is the matter or region under study. Its **boundary** separates it from its **surroundings**. A **state variable** such as pressure $p$, volume $V$, or temperature $T$ describes the state and does not depend on how the state was reached. **Heat** is energy that passes across the boundary because of a temperature difference. **Thermal contact** lets energy pass as heat. **Thermal equilibrium** between two bodies means that there is no net heat flow between them when they are in thermal contact.

@ cue equilibrium | The **zeroth law** states that if $A$ and $B$ are each separately in thermal equilibrium with $C$, then $A$ and $B$ are in thermal equilibrium with each other. This property lets one thermometer compare different bodies.

@ cue d-equil3 | Thermodynamic equilibrium includes three conditions. **Thermal equilibrium** means equal temperature. **Mechanical equilibrium** means that pressures balance and no net force moves the boundary. **Chemical equilibrium** means that no net material transfer or reaction is driven by a chemical-potential difference. For a stationary simple system without external gradients, the macroscopic variables then stay steady. Thermal equilibrium alone settles the question of heat flow.

@ point check | Equal temperature means zero net heat flow on thermal contact. A pressure difference can still drive the movement of a fluid through an open valve. When the valve remains closed, the partition can hold a pressure difference mechanically.

@ cue piston | A **quasistatic process** proceeds through states arbitrarily close to equilibrium. Move a frictionless piston with a sequence of small pressure changes and let the system settle between them. Friction and heat transfer across a finite temperature difference can still generate entropy, so slow motion alone does not ensure reversibility.

@ figure weighted-piston | Each small weight raises the external pressure by its weight divided by piston area. After each addition, allow the piston and gas to settle before adding the next weight.

**Why small weights work.** Let the piston have area $A$, and the weights have mass $m$ in total on the piston. The weights add a downward force $mg$, so the external pressure is

$$p_{\rm ext}=p_0+\frac{mg}{A}.$$

Adding one weight at a time changes $p_{\rm ext}$ by a small amount $\delta p=\dfrac{m_1g}{A}$ for each weight $m_1$. After each step the gas pressure $p$ adjusts until $p=p_{\rm ext}$. A single heavy mass applies the whole $\Delta p$ at once. The gas is then far from equilibrium while it moves. Splitting the mass into many small weights, and letting the piston settle between additions, keeps $p\approx p_{\rm ext}$ at every stage. In the limit of very many weights of vanishing size, the process is quasistatic.

@ example equilibrium | Place a thermometer in thermal contact with body $A$ until it stabilizes. It gives $300\,\mathrm K$. The thermometer acts as body $C$. It later stabilizes at $300\,\mathrm K$ in contact with body $B$. So $A$ and $C$ are in equilibrium, and $B$ and $C$ are in equilibrium. If the measurement does not appreciably change either body, the zeroth law says $A$ and $B$ are in equilibrium. Bringing them into thermal contact produces no net heat flow.

### Practice

1. Tanks $A$ and $B$ are at the same temperature but at different pressures. A valve connects them. Identify which equilibrium condition held before opening the valve, and explain what can change afterward.
2. A gas is compressed by placing a heavy mass on a piston at once. Describe how to approximate the same compression using small weights so that the states remain near equilibrium.

## Ensembles and reservoirs

@ Thermodynamics: 14, 26

### Reading

@ cue d-micro | A **microstate** specifies a microscopic configuration compatible with the model, such as the position and momentum of every particle. A **macrostate** describes the system through a few measured quantities, such as temperature and volume. Many microstates belong to one macrostate. Let $\Omega$ be the number of microstates that a macrostate allows. A **reservoir** is a very large body that exchanges energy, or particles, with the system without its own temperature, or chemical potential, changing. The **chemical potential** $\mu$ is the energy cost per added particle at fixed entropy and volume, and it governs particle flow in the same way that temperature governs heat flow.

@ cue ensembles | A statistical **ensemble** is a collection of hypothetical copies subject to the same macroscopic constraints. Select the ensemble by asking what the boundary lets pass.

In the **microcanonical ensemble**, the system is isolated and $E$, $V$, and $N$ are fixed: energy, volume, and particle number. Every accessible microstate with that energy is equally likely. In the **canonical ensemble**, a heat reservoir fixes $T$ and the system can exchange energy. A rigid sealed boundary keeps $V$ and $N$ fixed. In the **grand canonical ensemble**, the system exchanges energy and particles with the reservoir. The reservoir fixes $T$ and the chemical potential $\mu$, while $V$ is fixed.

**Why a heat bath gives the Boltzmann factor.** Let the system plus reservoir be isolated with total energy $E_t$. If the system is in microstate $i$ with energy $E_i$, the reservoir holds $E_t-E_i$. The probability of microstate $i$ is proportional to the number of reservoir microstates, $\Omega_R(E_t-E_i)$. The reservoir is large, so $E_i\ll E_t$ and we expand the logarithm. Use $S_R=k_B\ln\Omega_R$ and $1/T=\partial S_R/\partial E$:

$$\ln\Omega_R(E_t-E_i)\approx\ln\Omega_R(E_t)-E_i\frac{\partial\ln\Omega_R}{\partial E}$$

$$=\ln\Omega_R(E_t)-\frac{E_i}{k_BT}.$$

Take the exponential:

$$P_i\propto e^{-E_i/k_BT}.$$

So energy can fluctuate, with $T$ set by the bath. If particles are also exchanged, the same argument with $\mu$ gives $P_i\propto e^{-(E_i-\mu N_i)/k_BT}$.

@ figure bath-vial | The rigid, capped vial exchanges heat with the water bath through its wall. The cap and wall retain the sample particles and keep the volume fixed.

@ point method | First look for a path across the boundary for energy and particles. An insulated, sealed, rigid vessel allows neither exchange and holds $E$, $V$, and $N$ fixed. A heat bath allows $E$ to fluctuate at fixed reservoir temperature. Adding a particle reservoir also allows $N$ to fluctuate.

@ example ensembles | A rigid sealed vial in a large constant-temperature bath exchanges energy through the wall. Its volume and particle number stay fixed, so the canonical ensemble applies. If a membrane also allows particles to exchange with a large reservoir at fixed chemical potential, the grand canonical ensemble applies.

### Practice

1. Identify the ensemble for a closed, rigid vessel inside an ideal thermal insulator. State which quantities are fixed.
2. Compare a rigid sealed container in a heat bath with a same-sized container in contact with both a heat reservoir and a particle reservoir. Which quantities can fluctuate in each?

## Work, isobaric change, and the first law

@ Thermodynamics: 1, 10, 15, 21, 23, 25

### Reading

@ cue d-firstlaw | A **closed system** exchanges energy but not matter with its surroundings. Let $Q$ be heat entering it and $W_{\rm by}$ the work it does on its surroundings. **Internal energy** $U$ is the total microscopic energy of the system. The **first law** is conservation of energy for the system:

$$\Delta U=Q-W_{\rm by}.$$

If a text uses work done on the system, $W_{\rm on}=-W_{\rm by}$ and the equivalent form is $\Delta U=Q+W_{\rm on}$. The first law does not say which way heat flows, or how efficient an engine can be. A separate principle is needed to predict the preferred direction of heat transfer or the limits of a heat engine.

**Work from a moving piston, derived.** Let a gas at pressure $p$ push a piston of area $A$ through a small distance $dx$. The force on the piston is $F=pA$. The work the gas does is

$$\delta W_{\rm by}=F\,dx=pA\,dx=p\,dV,$$

since the volume increases by $dV=A\,dx$. Adding up from volume $V_1$ to $V_2$ along the path gives the work.

@ cue area | An **indicator diagram** is a pressure–volume plot. For quasistatic piston work, $W_{\rm by}=\int_{V_1}^{V_2}p\,dV$. Area under the path has units of pascal times cubic metre, or joules. The order of the limits fixes the sign.

@ cue d-isobaric | An **isobaric** process holds pressure $p$ constant, so $p$ comes out of the integral:

$$W_{\rm by}=\int_{V_1}^{V_2}p\,dV=p(V_2-V_1).$$

@ cue d-statefn | That is the area of a rectangle of height $p$ and width $V_2-V_1$ on the indicator diagram. Internal energy is a **state function**: the change depends on the initial and final states only. Heat and work depend on the path between those states, so two paths between the same states can have different $Q$ and $W_{\rm by}$ but the same $Q-W_{\rm by}$.

@ point check | Heat entering the gas is positive. Heat leaving is negative. The signed work done by the gas is positive in expansion and negative in compression. When a problem gives the work done on the gas, use that value with the plus sign in $\Delta U=Q+W_{\rm on}$.

@ example area | A gas expands quasistatically from $1.0$ to $3.0\,\mathrm L$ at $150\,\mathrm{kPa}$. Since $1\,\mathrm{kPa}\,\mathrm L=1\,\mathrm J$, $W_{\rm by}=p\,\Delta V=150\,\mathrm{kPa}\times2.0\,\mathrm L=300\,\mathrm J$. If $500\,\mathrm J$ enters as heat, $\Delta U=Q-W_{\rm by}=500-300=200\,\mathrm J$, so the internal energy increases by $200\,\mathrm J$.

### Practice

1. A gas at constant $180\,\mathrm{kPa}$ expands from $2.0$ to $3.5\,\mathrm L$. It absorbs $420\,\mathrm J$ as heat. Find $W_{\rm by}$ and $\Delta U$.
2. A closed gas is compressed. The surroundings do $160\,\mathrm J$ of work on it and the gas transfers $60\,\mathrm J$ of heat to the surroundings. Use both work conventions to find the same $\Delta U$.

## Heat capacities of an ideal gas

@ Thermodynamics: 8, 27

### Reading

@ cue d-idealgas | Let $n$ be the amount of gas in moles and $R$ the molar gas constant. An **ideal gas** obeys $pV=nRT$, with absolute temperature $T$ in kelvin, and its internal energy depends only on temperature. Here $C_V$ and $C_p$ are molar heat capacities with units $\mathrm{J\,mol^{-1}\,K^{-1}}$.

@ cue capacity | **Molar heat capacity** gives the heat input per mole per kelvin along a specified process. Constant-volume heating does no piston work. Constant-pressure heating can also move a piston.

**At constant volume**, $dV=0$, so no work is done, $\delta W=p\,dV=0$. The first law gives $\delta Q_V=dU$. By the definition of $C_V$, $\delta Q_V=nC_V\,dT$. So

$$dU=nC_V\,dT.$$

For an ideal gas $U$ depends only on $T$, so this relation for $dU$ holds along every path, not only at constant volume.

**At constant pressure**, the first law gives $\delta Q_p=dU+p\,dV$. Differentiate $pV=nRT$ at fixed $p$ to get $p\,dV=nR\,dT$. Then

$$\delta Q_p=nC_V\,dT+nR\,dT.$$

By the definition of $C_p$, $\delta Q_p=nC_p\,dT$. Equate the two expressions and cancel the common factor $n\,dT$:

$$C_p=C_V+R\quad\Longrightarrow\quad C_p-C_V=R.$$

The **heat-capacity ratio** is $\gamma=C_p/C_V$. For a monatomic ideal gas, $U=\tfrac32nRT$, so $C_V=\dfrac{dU}{n\,dT}=\tfrac32R$, $C_p=\tfrac52R$, and $\gamma=5/3$.

@ point method | The common factor $n\,dT$ gives $C_p-C_V=R$. For constant heat capacities over the chosen interval, compute $Q_V=nC_V\Delta T$ and $Q_p=nC_p\Delta T$. A temperature rise has the same numerical value in kelvins and degrees Celsius, but use absolute temperature in $pV=nRT$.

@ example capacity | A monatomic ideal gas has $C_V=3R/2$ in this model. At constant pressure its molar heat capacity is $C_p=C_V+R=5R/2$. For two moles heated by $10\,\mathrm K$, the boundary work at constant pressure is $W=p\,\Delta V=nR\,\Delta T=2\times8.314\times10\approx166\,\mathrm J$. This is the extra heat compared with heating through the same temperature rise at fixed volume: $Q_p-Q_V=n(C_p-C_V)\Delta T=nR\,\Delta T$.

### Practice

1. For $0.50\,\mathrm{mol}$ of ideal gas with $C_V=20.8\,\mathrm{J\,mol^{-1}\,K^{-1}}$, find the heat input for a $15\,\mathrm K$ rise at fixed volume and at fixed pressure. Take $R=8.314\,\mathrm{J\,mol^{-1}\,K^{-1}}$.
2. An ideal gas has $C_p=29.1\,\mathrm{J\,mol^{-1}\,K^{-1}}$. Find $C_V$ and $\gamma$ using $R=8.314\,\mathrm{J\,mol^{-1}\,K^{-1}}$.

## Isothermal and adiabatic slopes

@ Thermodynamics: 5, 6, 11, 12, 16, 19, 20, 24, 29

### Reading

@ cue slopes | An **isotherm** follows states at one temperature. An **adiabat** follows a process with zero heat transfer. For the pressure–volume slopes here, the gas is ideal and the adiabatic path is reversible, with approximately constant $\gamma=C_p/C_V$.

**Isotherm.** At fixed $T$, $pV=nRT$ is constant. Differentiate $pV=\text{constant}$:

$$p\,dV+V\,dp=0\quad\Longrightarrow\quad\left(\frac{\partial p}{\partial V}\right)_T=-\frac{p}{V}.$$

The internal energy stays fixed along an isotherm, because $U$ depends only on $T$. So $\Delta U=0$ and $Q=W_{\rm by}$. Use $p=nRT/V$ in the work integral:

$$W_{\rm by}=\int_{V_1}^{V_2}\frac{nRT}{V}\,dV=nRT\ln\frac{V_2}{V_1}=Q.$$

**Adiabat.** For a reversible path with $Q=0$, the first law gives $0=dU+p\,dV=nC_V\,dT+p\,dV$. Differentiate $pV=nRT$ in general: $p\,dV+V\,dp=nR\,dT$, so $dT=(p\,dV+V\,dp)/(nR)$. Put this in the first law:

$$\frac{C_V}{R}\,(p\,dV+V\,dp)+p\,dV=0.$$

Multiply by $R$ and use $C_V+R=C_p$:

$$C_V\,V\,dp+(C_V+R)\,p\,dV=0,$$

$$C_V\,V\,dp+C_p\,p\,dV=0.$$

Divide by $C_V\,pV$, using $\gamma=C_p/C_V$:

$$\frac{dp}{p}+\gamma\frac{dV}{V}=0.$$

Integrate: $\ln p+\gamma\ln V=\text{constant}$, so

$$pV^\gamma=\text{constant}.$$

Now differentiate this at the same state. For any curve $pV^a=\text{constant}$ the same step as above gives $dp/dV=-a\,p/V$. For the isotherm $a=1$ and for the adiabat $a=\gamma$:

$$\left(\frac{\partial p}{\partial V}\right)_T=-\frac{p}{V},\qquad\left(\frac{\partial p}{\partial V}\right)_{\rm ad}=-\gamma\frac{p}{V}.$$

Since $\gamma>1$, the adiabat is steeper at the same state.

@ cue d-bulk | The **bulk modulus** under a specified constraint is $B=-V\,dp/dV$. It measures resistance to compression. The corresponding **compressibility** is $1/B$. From the slopes above:

$$B_T=p,\qquad B_{\rm ad}=\gamma p.$$

@ point method | The isothermal bulk modulus is $B_T=p$ and the reversible adiabatic bulk modulus is $B_{\rm ad}=\gamma p$. The adiabatic slope has greater magnitude at the same $p,V$ when $\gamma>1$. Use the natural logarithm of the dimensionless ratio $V_2/V_1$ for isothermal work, with both volumes in the same units.

@ example slopes | At $p=120\,\mathrm{kPa}$ and $V=3\,\mathrm L$, a gas with $\gamma=1.4$ has isothermal slope $-p/V=-120/3=-40\,\mathrm{kPa/L}$ and reversible adiabatic slope $-\gamma p/V=-1.4\times40=-56\,\mathrm{kPa/L}$. The bulk moduli are $B_T=p=120\,\mathrm{kPa}$ and $B_{\rm ad}=\gamma p=168\,\mathrm{kPa}$.

### Practice

1. At $p=200\,\mathrm{kPa}$ and $V=5\,\mathrm L$, compare slopes and bulk moduli for an ideal gas with $\gamma=1.40$. Use both derivatives at that same state.
2. One mole of ideal gas expands quasistatically at $310\,\mathrm K$ from $2.0$ to $4.0\,\mathrm L$. Find the heat absorbed and the change in internal energy. Take $R=8.314\,\mathrm{J\,mol^{-1}\,K^{-1}}$.

## Adiabatic state changes and work

@ Thermodynamics: 7, 17, 18, 28, 30

### Reading

@ cue d-adiabatic | For an **adiabatic** process $Q=0$, so the closed-system first law $\Delta U=Q-W_{\rm by}$ gives $W_{\rm by}=-\Delta U$. For a fixed amount of ideal gas and approximately constant $C_V$, $\Delta U=nC_V(T_2-T_1)$, so

$$W_{\rm by}=nC_V(T_1-T_2).$$

Compression raises internal energy when the surroundings do work on the gas.

@ cue compression | For a **reversible adiabatic path**, combine $nC_V\,dT=-p\,dV$ with $pV=nRT$. Separate variables to obtain $TV^{\gamma-1}=\mathrm{constant}$, using $R/C_V=\gamma-1$.

The result can be put in the other state variables. We showed $pV^\gamma=\text{constant}$ for a reversible adiabat in the previous reading. Eliminate $p$ with $p=nRT/V$:

$$\frac{nRT}{V}\,V^\gamma=nR\,TV^{\gamma-1}=\text{constant},$$

$$T_1V_1^{\gamma-1}=T_2V_2^{\gamma-1}\quad\Longrightarrow\quad\frac{T_2}{T_1}=\left(\frac{V_1}{V_2}\right)^{\gamma-1}.$$

Eliminate $V$ using $V=nRT/p$ instead:

$$\frac{T_2}{T_1}=\left(\frac{p_2}{p_1}\right)^{(\gamma-1)/\gamma}.$$

Temperatures must be absolute in these ratios. For the final pressure, $p_1V_1^\gamma=p_2V_2^\gamma$ gives $p_2=p_1(V_1/V_2)^\gamma$.

**Work along the reversible adiabat, derived.** Put $p=KV^{-\gamma}$ with $K=p_1V_1^\gamma=p_2V_2^\gamma$ in $W_{\rm by}=\int p\,dV$:

$$W_{\rm by}=K\int_{V_1}^{V_2}V^{-\gamma}\,dV=\frac{K}{1-\gamma}\left(V_2^{1-\gamma}-V_1^{1-\gamma}\right).$$

Now $KV_2^{1-\gamma}=p_2V_2$ and $KV_1^{1-\gamma}=p_1V_1$, so

$$W_{\rm by}=\frac{p_2V_2-p_1V_1}{1-\gamma}=\frac{p_1V_1-p_2V_2}{\gamma-1}.$$

It is positive for an expansion and negative for a compression along this path. It agrees with $nC_V(T_1-T_2)$, because $C_V=R/(\gamma-1)$ and $pV=nRT$.

@ point method | If the volume ratio is given, calculate $p_2=p_1(V_1/V_2)^\gamma$ and $T_2=T_1(V_1/V_2)^{\gamma-1}$. To obtain a temperature change, subtract the initial absolute temperature from the final one. Convert a starting Celsius temperature by adding $273.15$. The NTP calculation uses $273.15\,\mathrm K$ for its initial temperature.

A quick process can exchange little heat, but the reversible state relations need a stronger assumption. In a tyre-burst estimate, the standard PYQ model treats the selected gas as undergoing an ideal isentropic pressure drop to the surroundings. Actual venting is irreversible and the tyre is an open system while air leaves.

@ point check | In the tyre model, use the ambient final pressure of one atmosphere and treat the given initial pressure as absolute unless the paper specifies gauge pressure. For endpoint work in the piston problems, pair kilopascals with litres to obtain joules.

@ example compression | For an ideal gas compressed reversibly and adiabatically from $4.0$ to $3.0\,\mathrm L$ at $T_1=300\,\mathrm K$ and $\gamma=1.4$, the ratio is $T_2/T_1=(4/3)^{0.4}=1.122$. Thus $T_2\approx337\,\mathrm K$. With $n=0.10\,\mathrm{mol}$ and $C_V=20.8\,\mathrm{J\,mol^{-1}\,K^{-1}}$, the work done by the gas is $W_{\rm by}=nC_V(T_1-T_2)=0.10\times20.8\times(300-337)\approx-76\,\mathrm J$. The sign is negative because the surroundings do work on the gas.

### Practice

1. A fixed amount of ideal gas at $295\,\mathrm K$ and $110\,\mathrm{kPa}$ is compressed reversibly and adiabatically to $0.60$ times its initial volume. With $\gamma=1.40$, find the final absolute pressure and temperature.
2. An ideal gas starts at $150\,\mathrm{kPa}$ and $2.0\,\mathrm L$ and expands reversibly and adiabatically to $3.0\,\mathrm L$. Use $\gamma=1.40$. Find the final pressure and the work done by the gas.
