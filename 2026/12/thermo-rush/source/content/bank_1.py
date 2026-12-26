r"""Question bank, topics a-c: exact questions, model answers, marking points and unlock steps.

Every answer is a list of blocks. The PDF prints the blocks in order; the app unlocks them one by one.
Markup inside text: $inline math$, $$display math$$, **bold**, *italic*, [[key idea]] (blanked out in the
app's Rebuild round, printed normally in the PDF). Math macros: \dd = upright d, \dbar = inexact d.

S(n, unit, question, [points])            one mark per point
L(code, unit, question, [steps])          step = st(marks, line, small question, right, [wrong], clue, n=range)
"""
from .dsl import S, L, st

# ───────────────────────── Topic a: large systems and the ideal gas ─────────────────────────
S(1, 'a', r"What is meant by the thermodynamic limit? Use the raindrop-on-a-roof analogy to explain.", [
  r"The thermodynamic limit is the limit of a very large system ($N\to\infty$). In it the [[fluctuations]] of macroscopic quantities such as pressure become negligible compared with their average values, so these quantities are steady and well defined.",
  r"**Analogy.** On a tiny roof, rain is felt as separate, random blips of force. On a much larger roof many more drops land each second. The average force grows in proportion to the area, but the fluctuations grow more slowly, so the force looks almost [[steady]].",
  r"The pressure (force per unit area) keeps the same average, and its fluctuations die away as the roof grows. In the same way, the impacts of about $10^{23}$ molecules on a wall add up to a steady gas pressure.",
], fig='rain')

S(2, 'a', r"Distinguish between extensive and intensive thermodynamic variables with two examples of each. How do these variables behave if a system is divided into two equal halves by an imaginary plane?", [
  r"**Extensive** variables are [[proportional]] to the size of the system. Examples: volume $V$, internal energy $U$.",
  r"**Intensive** variables are [[independent]] of the size of the system. Examples: pressure $p$, temperature $T$.",
  r"If the system is cut into two equal halves by an imaginary plane, each half has $V/2$ and $U/2$, so the extensive variables halve. Each half still has the same $p$ and $T$, so the intensive variables do not change.",
], fig='halves')

S(3, 'a', r"Gas in a container is divided into two halves by an imaginary plane. Which of $V$, $U$, $p$ and $T$ change for one half? Justify your answer.", [
  r"$V$ and $U$ change: for one half they become $V/2$ and $U/2$. They are [[extensive]]: one half has half the space and half the molecules, so half the energy.",
  r"$p$ and $T$ do not change. They are [[intensive]]: the plane is only imaginary, so the density and the average molecular energy are the same on both sides.",
  r"Check with the ideal gas law for one half: $p'=\dfrac{(N/2)k_BT}{V/2}=\dfrac{Nk_BT}{V}=p$.",
], fig='halves')

S(4, 'a', r'State the ideal gas equation in terms of the number of molecules $N$ and Boltzmann constant $k_B$. List the two microscopic assumptions that justify calling a gas "ideal," and mention two physical regimes where the ideal gas law fails.', [
  r"$pV=Nk_BT$, where $N$ is the number of molecules, $T$ the absolute temperature and $k_B=1.38\times10^{-23}\ \mathrm{J\,K^{-1}}$.",
  r"**Assumptions:** (i) there are no [[intermolecular forces]]; (ii) the molecules are [[point-like]], with zero size.",
  r"**It fails** (i) in a dense gas (high pressure), where molecular size and forces matter; (ii) in a very cold gas, which liquefies or shows quantum effects.",
])

S(5, 'a', r"State Boyle's law, Charles' law and Gay-Lussac's law. Show how they combine to give $pV \propto T$.", [
  r"For a fixed amount of gas: **Boyle's law**, $p\propto1/V$ at constant [[$T$]]; **Charles' law**, $V\propto T$ at constant [[$p$]]; **Gay-Lussac's law**, $p\propto T$ at constant [[$V$]].",
  r"Go from $(p_1,V_1,T_1)$ to $(p_2,V_2,T_2)$ in two steps. Heat at constant $p_1$ to $T_2$ (Charles): the volume becomes $V'=V_1T_2/T_1$. Then change the volume at constant $T_2$ (Boyle): $p_2V_2=p_1V'$.",
  r"Eliminating $V'$: $\dfrac{p_1V_1}{T_1}=\dfrac{p_2V_2}{T_2}$. So $pV/T$ is constant, that is, $pV\propto T$.",
], fig='gaslaws')

S(6, 'a', r'Why is the ideal gas called "ideal"? State the two assumptions made in the kinetic model.', [
  r"It is called ideal because it is a simplified [[model]]: it rests on assumptions that no real gas satisfies exactly, although most gases come close at low density and high temperature.",
  r"**Assumption 1:** there are no [[forces]] between the molecules, so they neither attract nor repel one another.",
  r"**Assumption 2:** the molecules are point-like. They have zero [[size]], so their own volume is negligible.",
])

L('P1', 'a', r"One kilogram of nitrogen contains about $2 \times 10^{25}$ molecules. Estimate how long a 3 GHz computer, counting one molecule per clock cycle, would take to count them. What does this show about the need for statistical methods?", [
  st(1, r"**Counting rate.** A 3 GHz clock ticks $3\times10^{9}$ times a second, so the computer counts [[$3\times10^{9}$]] molecules per second.",
     r"How many molecules does a 3 GHz computer count in one second?", r"$3\times10^{9}$", [r"$3\times10^{6}$", r"$3\times10^{12}$"], r"Giga means $10^{9}$."),
  st(1, r"**Time in seconds.** $t=\dfrac{2\times10^{25}}{3\times10^{9}}\approx$ [[$6.7\times10^{15}$ s]].",
     r"Now divide the number of molecules by the rate. How long is that?", r"$6.7\times10^{15}$ s", [r"$6\times10^{34}$ s", r"$1.5\times10^{-16}$ s"], r"When you divide, the powers of ten subtract: 25 − 9."),
  st(1, r"**Time in years.** One year is about $3.2\times10^{7}$ s, so $t\approx$ [[$2\times10^{8}$ years]]: 0.2 billion years, more than 1% of the age of the Universe.",
     r"One year is about $3.2\times10^{7}$ s. Roughly how many years is it?", r"$2\times10^{8}$ years", [r"$2\times10^{5}$ years", r"$2\times10^{22}$ years"], r"Divide again: the powers go 15 − 7."),
  st(1, r"**That is only counting.** To predict the motion we would also need the position and velocity of every molecule, and would have to solve all their equations of motion together. This is [[impossible]] in practice.",
     r"Counting is the easy part. What would an exact calculation of the motion also need?", r"Position and velocity of every molecule", [r"Only the total mass of the gas", r"Only the average speed"], r"Newton’s laws need a starting point for each particle."),
  st(1, r"**What saves us.** With so many molecules the averages are extremely sharp: the relative fluctuations are of order [[$1/\sqrt N$]] $\approx2\times10^{-13}$.",
     r"How big are the fluctuations compared with the average, for $N$ molecules?", r"About $1/\sqrt N$", [r"About $\sqrt N$", r"About $N$"], r"They must shrink as $N$ grows."),
  st(1, r"**Conclusion.** We do not follow molecules one by one. We use [[statistical]] methods (probabilities and averages) and describe the gas by a few macroscopic variables such as $p$, $V$, $T$ and $U$.",
     r"So how do we describe the gas instead?", r"By averages such as $p$ and $T$", [r"By listing every molecular path", r"By ignoring molecular energy"], r"Think of the raindrops on the big roof."),
], fig='counting')

L('P2', 'a', r"Compare classical thermodynamics, kinetic theory and statistical mechanics as approaches to thermal physics.", [
  st(1, r"**Classical thermodynamics** works only with [[macroscopic]] quantities ($p$, $V$, $T$, $U$) and a few general laws. It does not ask what matter is made of.",
     r"Which approach uses only bulk quantities and never asks what matter is made of?", r"Classical thermodynamics", [r"Kinetic theory", r"Statistical mechanics"], r"It grew up before atoms were accepted."),
  st(1, r"Its strength is [[generality]]: the results hold for any large system. Its weakness is that it cannot calculate, for example, a heat capacity from first principles; that has to be measured.",
     r"What can classical thermodynamics not do on its own?", r"Calculate a heat capacity from first principles", [r"Use conservation of energy", r"Describe a large system"], r"It has no microscopic model to calculate with."),
  st(1, r"**Kinetic theory** treats a gas as many moving [[molecules]] and uses the probability distribution of their speeds to derive pressure, diffusion, viscosity and thermal conductivity.",
     r"What does kinetic theory follow in order to explain a gas?", r"The motion of its molecules", [r"Only its volume and temperature", r"The flow of caloric"], r"Kinetic means to do with motion."),
  st(1, r"It needs a molecular model and is mostly limited to gases. It was controversial until the existence of [[atoms]] was accepted.",
     r"Why was kinetic theory controversial at first?", r"The existence of atoms was doubted", [r"It broke conservation of energy", r"It worked only for solids"], r"Nobody had seen the moving particles."),
  st(1, r"**Statistical mechanics** starts from the microscopic states ([[microstates]]) of a system and uses statistics to derive its bulk properties. It covers gases, solids, magnets and radiation, and includes quantum mechanics naturally.",
     r"What is the starting point of statistical mechanics?", r"The microscopic states of the system", [r"Measured heat capacities", r"Boyle’s and Charles’ laws"], r"Statistics of what? Of the ways a system can be arranged."),
  st(1, r"**Together** they are complementary. Thermodynamics gives general relations between bulk quantities; the two microscopic theories explain and calculate them. For example, $pV=Nk_BT$ is taken from [[experiment]] in thermodynamics but derived in the other two.",
     r"In which approach is $pV=Nk_BT$ taken from experiment rather than derived?", r"Classical thermodynamics", [r"Kinetic theory", r"Statistical mechanics"], r"It has no molecules to derive it from."),
], fig='approaches')

L('P3', 'a', r"Discuss the limitations of the ideal gas model, and name the situations in which it fails.", [
  st(1, r"**The model** assumes (i) no intermolecular [[forces]] and (ii) point-like molecules of zero size. Both are good when the molecules are far apart: low density and high temperature.",
     r"When are both ideal-gas assumptions good?", r"Low density, high temperature", [r"High density, low temperature", r"High density, high temperature"], r"The molecules should be far apart and moving fast."),
  st(1, r"**Dense gas.** At high pressure the [[size]] of the molecules and the forces between them can no longer be ignored. A real-gas equation is needed, such as van der Waals’: $\left(p+\dfrac{a}{V_m^2}\right)(V_m-b)=RT$.",
     r"Why does the model fail for a dense gas?", r"Molecular size and forces matter", [r"The molecules stop moving", r"The temperature is undefined"], r"Both assumptions break when molecules are crowded together."),
  st(1, r"**Cold gas.** When a real gas is cooled, the attraction between its molecules makes it condense into a [[liquid]]. An ideal gas has no attraction and would never liquefy.",
     r"What happens to a real gas on cooling that never happens to an ideal gas?", r"It liquefies", [r"Its pressure falls", r"Its molecules slow down"], r"It needs attraction between the molecules."),
  st(1, r"**Relativistic gas.** At extremely high temperature the molecular speeds approach [[$c$]]. The kinetic energy is then no longer $\tfrac12mv^2$, and results such as $U=\tfrac32Nk_BT$ fail.",
     r"In an extremely hot gas, what do the molecular speeds approach?", r"The speed of light", [r"The speed of sound", r"Zero"], r"Relativity becomes important."),
  st(1, r"**Quantum gas.** At very low temperature or very high density the de Broglie [[wavelength]] becomes comparable with the spacing between the molecules, and quantum (Bose–Einstein or Fermi–Dirac) statistics are needed.",
     r"When do quantum effects appear in a gas?", r"When the de Broglie wavelength is about the spacing", [r"When the gas is hot and dilute", r"When the container is very large"], r"The waves of neighbouring molecules must overlap."),
  st(1, r"**Still useful.** At room temperature and atmospheric pressure these corrections are small for most gases, so the ideal gas law is an excellent first [[approximation]].",
     r"How good is the model for the air in a room?", r"An excellent approximation", [r"Useless", r"Exactly true"], r"Air at room conditions is dilute and warm."),
], fig='idealfail')

L('E1', 'a', r"State the ideal gas law. Show how it follows from the three empirical gas laws and name the scientists associated with each. Discuss its assumptions and limits, and the situations in which it fails (relativistic, dense, cold and quantum gases).", [
  st(1, r"**Statement.** For $N$ molecules at pressure $p$, volume $V$ and absolute temperature $T$, $$pV=Nk_BT$$ or $pV=nRT$ for $n$ moles, with $R=N_Ak_B=8.31\ \mathrm{J\,K^{-1}\,mol^{-1}}$.",
     r"State the law for $N$ molecules.", r"$pV=Nk_BT$", [r"$pV=NRT$", r"$pT=Nk_BV$"], r"$R$ goes with moles. Which constant goes with molecules?"),
  st(1, r"**Boyle’s law** (Robert Boyle, 1662): for a fixed amount of gas at constant temperature, $p\propto$ [[$1/V$]].",
     r"Which quantity did Boyle keep constant?", r"Temperature", [r"Pressure", r"Volume"], r"He related $p$ and $V$."),
  st(1, r"**Charles’ law** (Jacques Charles, 1787): at constant pressure, [[$V\propto T$]].",
     r"Which of these is Charles’ law?", r"$V\propto T$ at constant $p$", [r"$p\propto T$ at constant $V$", r"$p\propto 1/V$ at constant $T$"], r"Think of a balloon that shrinks in the fridge."),
  st(1, r"**Gay-Lussac’s law** (Joseph Louis Gay-Lussac, early 1800s): at constant volume, [[$p\propto T$]].",
     r"Whose name goes with $p\propto T$ at constant volume?", r"Gay-Lussac", [r"Boyle", r"Charles"], r"The only name left."),
  st(2, r"**Combining them.** Go from $(p_1,V_1,T_1)$ to $(p_2,V_2,T_2)$ in two steps. Heat at constant $p_1$ to $T_2$: the volume becomes $V'=V_1T_2/T_1$. Then change the volume at constant $T_2$: $p_2V_2=p_1V'$. So $$\frac{p_1V_1}{T_1}=\frac{p_2V_2}{T_2}\quad\Rightarrow\quad pV\propto T$$",
     r"Step one: heat at constant $p_1$ from $T_1$ to $T_2$. What is the new volume?", r"$V_1T_2/T_1$", [r"$V_1T_1/T_2$", r"$V_1T_1T_2$"], r"By Charles’ law, hotter means larger."),
  st(1, r"At the same $p$ and $T$, twice the gas fills twice the volume, so the constant is proportional to [[$N$]]: $pV=Nk_BT$, with $k_B=1.38\times10^{-23}\ \mathrm{J\,K^{-1}}$.",
     r"Why must the constant be proportional to $N$?", r"Twice the gas fills twice the volume", [r"Each molecule gets heavier", r"$T$ doubles when $N$ doubles"], r"Hold $p$ and $T$ fixed and add more gas."),
  st(1, r"**Assumptions.** The gas is called ideal because it rests on two simplifications: (i) no intermolecular [[forces]]; (ii) [[point-like]] molecules of zero size. These are good at low density and high temperature, so most gases obey the law closely at room conditions.",
     r"Which pair are the ideal-gas assumptions?", r"No forces, zero size", [r"No collisions, zero speed", r"No mass, equal speeds"], r"One is about interaction, one about volume."),
  st(2, r"**Where it fails.** *Dense gas:* molecular size and forces matter. *Cold gas:* attraction makes it [[liquefy]]. *Relativistic gas:* at extreme temperature the speeds approach $c$, so $\tfrac12mv^2$ and $U=\tfrac32Nk_BT$ fail. *Quantum gas:* at very low temperature or high density the de Broglie [[wavelength]] is comparable with the molecular spacing.",
     r"Which gas needs quantum (Bose–Einstein or Fermi–Dirac) statistics?", r"A very cold, dense gas", [r"A hot, dilute gas", r"Any gas at room conditions"], r"The de Broglie wavelength must be long and the spacing short."),
], fig='gaslaws', covers=['S4', 'S5', 'S6', 'P3'])

# ───────────────────────── Topic b: heat and heat capacity ─────────────────────────
S(7, 'b', r"""Define heat. Why can't we say that a body "contains" a certain quantity of heat? Illustrate your answer using the example of warming cold hands by two different methods.""", [
  r"Heat is thermal energy [[in transit]]: energy that flows from a hotter body to a colder one because of the difference in temperature.",
  r"It exists only while it is being transferred. Once inside a body it is part of the [[internal energy]] and cannot be told apart from energy added as work. So a body contains internal energy, not heat.",
  r"**Cold hands** can be warmed (i) by holding them near a fire, which adds heat, or (ii) by rubbing them together, which does [[work]] and adds no heat from outside. The warm hands are the same in both cases, so we cannot say that they contain a certain amount of heat.",
], fig='hands')

S(8, 'b', r"A 1 kW heater runs for 10 minutes. Calculate the heat produced.", [
  r"Heat produced = power × time: $Q=Pt$.",
  r"$P=1\ \mathrm{kW}=10^{3}\ \mathrm{J\,s^{-1}}$ and $t=10\times60=$ [[600 s]].",
  r"$Q=10^{3}\times600=6\times10^{5}\ \mathrm{J}=$ [[600 kJ]].",
])

S(9, 'b', r"Define heat capacity and give its SI unit. How does it differ from specific heat capacity?", [
  r"The heat capacity $C$ of a body is the heat needed per unit rise in its temperature: $C=\dfrac{\dbar Q}{\dd T}$. SI unit: [[$\mathrm{J\,K^{-1}}$]].",
  r"The specific heat capacity is the heat capacity per unit [[mass]]: $c=C/m$. SI unit: $\mathrm{J\,K^{-1}\,kg^{-1}}$.",
  r"$C$ belongs to a particular body and grows with the amount of material. $c$ belongs to the material itself: a bucket and a cup of water have different $C$ but the same $c$.",
], fig='capladder')

S(10, 'b', r"The heat capacity of 0.125 kg of water is 523 $\mathrm{J\,K^{-1}}$. Find its specific heat capacity.", [
  r"Specific heat capacity is heat capacity per unit mass: $c=C/m$.",
  r"$c=\dfrac{523}{0.125}$",
  r"$c=4184\ \mathrm{J\,K^{-1}\,kg^{-1}}\approx$ [[$4.18\times10^{3}\ \mathrm{J\,K^{-1}\,kg^{-1}}$]].",
])

S(11, 'b', r"Define molar heat capacity. Calculate it for water, given a molar mass of 18 g and $c = 4.184 \times 10^3\ \mathrm{J\,K^{-1}\,kg^{-1}}$.", [
  r"The molar heat capacity is the heat capacity of one [[mole]] of a substance, in $\mathrm{J\,K^{-1}\,mol^{-1}}$.",
  r"It equals the specific heat capacity times the molar mass: $C_m=cM$, with $M=18\ \mathrm{g}=0.018\ \mathrm{kg}$.",
  r"$C_m=4.184\times10^{3}\times0.018=$ [[$75.3\ \mathrm{J\,K^{-1}\,mol^{-1}}$]].",
])

S(12, 'b', r"Define the heat capacity at constant volume ($C_V$) and constant pressure ($C_p$) in terms of partial differentials. Explain physically why $C_p$ greater than $C_V$ for a gas.", [
  r"$C_V=\left(\dfrac{\partial Q}{\partial T}\right)_V$ and $C_p=\left(\dfrac{\partial Q}{\partial T}\right)_p$: the heat needed per unit temperature rise with $V$, or $p$, held constant.",
  r"At constant volume the gas does [[no work]], so all the heat goes into raising its internal energy and hence its temperature.",
  r"At constant pressure the gas expands and also does [[work]] on its surroundings. Extra heat must be supplied for this work, so more heat is needed for the same temperature rise: $C_p>C_V$.",
], fig='cvcp')

L('P4', 'b', r"Calculate the molar heat capacities $C_V$ and $C_p$ of helium from $c_V = 3.12\ \mathrm{kJ\,K^{-1}\,kg^{-1}}$ and $c_p = 5.19\ \mathrm{kJ\,K^{-1}\,kg^{-1}}$ (molar mass 4 g). Compare them with $(3/2)R$ and $(5/2)R$.", [
  st(1, r"**Method.** Molar heat capacity = specific heat capacity × molar mass: $C=cM$, with $M=4\ \mathrm{g}=$ [[$4\times10^{-3}$ kg]].",
     r"How do you turn a specific heat capacity into a molar one?", r"Multiply by the molar mass", [r"Divide by the molar mass", r"Multiply by $R$"], r"Check the units: J K⁻¹ kg⁻¹ times kg mol⁻¹."),
  st(1, r"$C_V=3.12\times10^{3}\times4\times10^{-3}=$ [[12.48]] $\mathrm{J\,K^{-1}\,mol^{-1}}$.",
     r"Work out $C_V$ in J K⁻¹ mol⁻¹.", r"12.48", [], r"It is 3120 × 0.004.", n=[12.4, 12.55]),
  st(1, r"$C_p=5.19\times10^{3}\times4\times10^{-3}=$ [[20.76]] $\mathrm{J\,K^{-1}\,mol^{-1}}$.",
     r"Now $C_p$, in the same units.", r"20.76", [], r"It is 5190 × 0.004.", n=[20.7, 20.85]),
  st(1, r"**Compare.** With $R=8.314\ \mathrm{J\,K^{-1}\,mol^{-1}}$: $\tfrac32R=$ [[12.47]] and $\tfrac52R=20.79\ \mathrm{J\,K^{-1}\,mol^{-1}}$.",
     r"What is $\tfrac32R$ in J K⁻¹ mol⁻¹?", r"12.47", [r"8.31", r"20.79"], r"One and a half times 8.314."),
  st(1, r"The measured values agree with these to about 0.1%, so helium behaves as an ideal [[monatomic]] gas.",
     r"What does this agreement tell us about helium?", r"It behaves as an ideal monatomic gas", [r"It is a diatomic gas", r"Its molecules attract strongly"], r"Which kind of gas has $C_V=\tfrac32R$?"),
  st(1, r"**Check.** $C_p-C_V=8.28\approx$ [[$R$]], and $\gamma=C_p/C_V=1.66\approx\tfrac53$.",
     r"For one mole of ideal gas, what should $C_p-C_V$ equal?", r"$R$", [r"$\tfrac32R$", r"$\gamma$"], r"Try 20.76 − 12.48."),
])

L('P5', 'b', r"The molar heat capacity of gold is 25.4 $\mathrm{J\,mol^{-1}\,K^{-1}}$ and its density is $19.3 \times 10^3\ \mathrm{kg\,m^{-3}}$. Molar mass of gold is 197 g. Calculate (a) the specific heat capacity, (b) the heat capacity per unit volume, and (c) the heat capacity of $4 \times 10^6$ kg of gold.", [
  st(1, r"**(a) Specific heat capacity.** [[Divide]] the molar value by the molar mass: $c=C_m/M$, with $M=197\ \mathrm{g}=0.197$ kg.",
     r"To go from molar to specific heat capacity, what do you do with the molar mass?", r"Divide by it", [r"Multiply by it", r"Subtract it"], r"25.4 J warms 0.197 kg. How much for 1 kg?"),
  st(1, r"$c=\dfrac{25.4}{0.197}\approx$ [[129]] $\mathrm{J\,K^{-1}\,kg^{-1}}$.",
     r"25.4 ÷ 0.197 = ? (J K⁻¹ kg⁻¹)", r"129", [], r"Roughly 25 divided by one fifth.", n=[128, 130]),
  st(1, r"**(b) Per unit volume.** Multiply by the mass in 1 m³, which is the density: $C/V=$ [[$\rho c$]].",
     r"Which product gives the heat capacity of one cubic metre?", r"$\rho c$", [r"$c/\rho$", r"$\rho/c$"], r"Units: (kg m⁻³) × (J K⁻¹ kg⁻¹)."),
  st(1, r"$\rho c=19.3\times10^{3}\times129\approx$ [[$2.49\times10^{6}$]] $\mathrm{J\,K^{-1}\,m^{-3}}$.",
     r"So what is $\rho c$, in J K⁻¹ m⁻³?", r"$2.49\times10^{6}$", [r"$2.49\times10^{3}$", r"$150$"], r"19 300 × 129."),
  st(2, r"**(c) $4\times10^{6}$ kg of gold.** $C=$ [[$mc$]] $=4\times10^{6}\times129\approx5.2\times10^{8}\ \mathrm{J\,K^{-1}}$.",
     r"Which formula gives the heat capacity of $4\times10^{6}$ kg?", r"$C=mc$", [r"$C=m/c$", r"$C=c/m$"], r"More gold needs more heat, and $c$ is for 1 kg."),
])

L('P7', 'b', r"Estimate the energy needed to heat the water for a bath. Take 150 kg of water heated by 30 K and use $c = 4184\ \mathrm{J\,K^{-1}\,kg^{-1}}$.", [
  st(2, r"**Formula.** $Q=$ [[$mc\,\Delta T$]], with $m=150$ kg, $c=4184\ \mathrm{J\,K^{-1}\,kg^{-1}}$ and $\Delta T=30$ K.",
     r"Which formula gives the energy needed?", r"$Q=mc\,\Delta T$", [r"$Q=mc/\Delta T$", r"$Q=c\,\Delta T/m$"], r"More mass and a bigger rise both need more energy."),
  st(1, r"The heat capacity of the water is $mc=150\times4184\approx$ [[$6.28\times10^{5}$]] $\mathrm{J\,K^{-1}}$.",
     r"First find $mc$ in J K⁻¹.", r"$6.28\times10^{5}$", [r"$27.9$", r"$6.28\times10^{3}$"], r"150 × 4184: about 600 thousand."),
  st(2, r"$Q=6.28\times10^{5}\times30\approx1.9\times10^{7}\ \mathrm{J}=$ [[19 MJ]].",
     r"Multiply by 30 K. How many MJ? (1 MJ = 10⁶ J)", r"18.8", [], r"0.628 × 30.", n=[18.5, 19.1]),
  st(1, r"**In everyday units.** $1\ \mathrm{kWh}=3.6\times10^{6}$ J, so this is about [[5.2 kWh]]: a 3 kW heater would need roughly 1 h 45 min.",
     r"1 kWh is $3.6\times10^{6}$ J. How many kWh is this?", r"About 5.2", [r"About 52", r"About 0.52"], r"19 ÷ 3.6."),
])

L('P8', 'b', r"World power consumption is 13 TW. One ton of oil gives 42 GJ. How much oil would be burned per second if all power came from oil?", [
  st(1, r"**Power is energy per second.** $13\ \mathrm{TW}=$ [[$1.3\times10^{13}$]] $\mathrm{J\,s^{-1}}$.",
     r"What is 13 TW in joules per second?", r"$1.3\times10^{13}$", [r"$1.3\times10^{10}$", r"$1.3\times10^{16}$"], r"Tera means $10^{12}$."),
  st(1, r"**Energy per ton.** $42\ \mathrm{GJ}=$ [[$4.2\times10^{10}$]] J.",
     r"What is 42 GJ in joules?", r"$4.2\times10^{10}$", [r"$4.2\times10^{7}$", r"$4.2\times10^{13}$"], r"Giga means $10^{9}$."),
  st(3, r"**Rate of burning** = energy needed per second ÷ energy per ton $=\dfrac{1.3\times10^{13}}{4.2\times10^{10}}\approx$ [[310]] tons per second.",
     r"Divide the two. How many tons each second?", r"310", [], r"13 000 ÷ 42.", n=[300, 320]),
  st(1, r"That is about [[$2.7\times10^{7}$]] tons a day, or nearly $10^{10}$ tons a year.",
     r"A day has 86 400 s. Roughly how many tons a day?", r"$2.7\times10^{7}$", [r"$2.7\times10^{4}$", r"$2.7\times10^{10}$"], r"310 × 86 400."),
])

L('E2', 'b', r'Define heat as "energy in transit" and discuss its two key implications. Define heat capacity, specific heat capacity and molar heat capacity, with worked examples for water. Explain why a gas has two heat capacities, $C_V$ and $C_p$, and why $C_p > C_V$.', [
  st(1, r"**Definition.** Heat is thermal energy [[in transit]]: energy transferred from a hotter body to a colder one because of the temperature difference. Its unit is the joule.",
     r"Complete the definition: heat is thermal energy …", r"in transit", [r"stored in a body", r"at rest"], r"It exists only while it moves."),
  st(1, r"**Implication 1: direction.** Heat flows spontaneously from hot to [[cold]], never from cold to hot by itself.",
     r"Which way does heat flow by itself?", r"From hot to cold", [r"From cold to hot", r"From large body to small body"], r"Leave a cup of tea on the table."),
  st(1, r"**Implication 2: a body does not contain heat.** Once transferred, the energy is part of the [[internal energy]]. Cold hands can be warmed by a fire (heat) or by rubbing (work). The warm hands are the same either way, so nothing in them can be labelled “heat”.",
     r"After heating, what do we call the energy inside the body?", r"Internal energy", [r"Heat content", r"Caloric"], r"Symbol $U$."),
  st(1, r"**Heat capacity:** heat needed per unit rise in temperature, $C=\dfrac{\dbar Q}{\dd T}$, in $\mathrm{J\,K^{-1}}$. *Example:* 0.125 kg of water needs 523 J for each kelvin, so $C=523\ \mathrm{J\,K^{-1}}$.",
     r"0.125 kg of water needs 523 J per kelvin. What is 523 J K⁻¹?", r"Its heat capacity $C$", [r"Its specific heat capacity $c$", r"Its molar heat capacity"], r"No “per kg” and no “per mole” in the unit."),
  st(1, r"**Specific heat capacity:** heat capacity per unit [[mass]], $c=C/m$. For water $c=523/0.125=4184\ \mathrm{J\,K^{-1}\,kg^{-1}}$.",
     r"523 ÷ 0.125 = ? (J K⁻¹ kg⁻¹)", r"4184", [], r"Dividing by one eighth is multiplying by 8.", n=[4150, 4200]),
  st(1, r"**Molar heat capacity:** heat capacity per [[mole]], $C_m=cM$. For water $4184\times0.018=75.3\ \mathrm{J\,K^{-1}\,mol^{-1}}$.",
     r"4184 × 0.018 = ? (J K⁻¹ mol⁻¹)", r"75.3", [], r"A little more than 4000 × 0.018 = 72.", n=[75, 75.6]),
  st(2, r"**Two heat capacities.** A gas expands a lot when heated, so the heat needed depends on what is held constant: $$C_V=\left(\frac{\partial Q}{\partial T}\right)_V,\qquad C_p=\left(\frac{\partial Q}{\partial T}\right)_p$$",
     r"Why does a gas need two heat capacities?", r"The heat needed depends on what is held constant", [r"It has two kinds of molecule", r"Its mass changes when heated"], r"Look at the small letters $V$ and $p$."),
  st(2, r"**Why $C_p>C_V$.** At constant volume no work is done, and all the heat raises $U$. At constant pressure the gas also does [[work]] on the surroundings as it expands, so more heat is needed for the same temperature rise. For one mole of ideal gas the extra is $R$ per kelvin.",
     r"At constant pressure, where does the extra heat go?", r"Into work done by the gas", [r"Into making molecules heavier", r"Into the thermometer"], r"The piston moves."),
], fig='cvcp', first=True, covers=['S7', 'S9', 'S10', 'S11', 'S12'])

# ───────────────────────── Topic c: thermal equilibrium and the zeroth law ─────────────────────────
S(13, 'c', r"Define thermal equilibrium and the process of thermalization. Explain why thermalization represents an irreversible process.", [
  r"Two bodies in thermal contact are in **thermal equilibrium** when no net [[heat]] flows between them: their temperatures are equal and their energies no longer change with time.",
  r"**Thermalization** is the process by which bodies at different temperatures exchange heat until they reach thermal [[equilibrium]].",
  r"It runs one way only. Hot and cold water mix to give lukewarm water, but lukewarm water never separates by itself into hot and cold. The reverse is never seen, so thermalization is [[irreversible]] and defines an arrow of time.",
], fig='thermalize')

S(14, 'c', r'State the zeroth law of thermodynamics. Why is it described as "thermometers work"?', [
  r"**Zeroth law:** two systems, each separately in thermal equilibrium with a [[third]], are in equilibrium with each other.",
  r"Let the third system be a [[thermometer]]. If it gives the same reading in equilibrium with A and with B, then A and B are in thermal equilibrium with each other, even if they have never touched.",
  r"So the reading measures a real shared property, temperature, and can be used to compare different bodies. This is what we mean when we say that thermometers work.",
], fig='zeroth')

S(15, 'c', r"Why must the heat capacity of a thermometer be much smaller than that of the object being measured?", [
  r"To give a reading, the thermometer must come to thermal equilibrium with the object, so the two [[exchange heat]].",
  r"The final temperature is $T_f=\dfrac{C_{\rm o}T_{\rm o}+C_{\rm t}T_{\rm t}}{C_{\rm o}+C_{\rm t}}$ (o = object, t = thermometer).",
  r"If $C_{\rm t}\ll C_{\rm o}$, then $T_f\approx$ [[$T_{\rm o}$]]: the thermometer takes very little heat and hardly disturbs the object. Otherwise the measurement itself would change the temperature being measured.",
], fig='lever')

L('P6', 'c', r"Two bodies with heat capacities $C_1$ and $C_2$ and initial temperatures $T_1$ and $T_2$ are placed in thermal contact. Show that $T_f = (C_1T_1 + C_2T_2)/(C_1 + C_2)$. Show that $T_f \approx T_1 + C_2(T_2 - T_1)/C_1$ when $C_1 \gg C_2$.", [
  st(1, r"**Idea.** No heat is lost to the surroundings, so the heat lost by one body is [[gained]] by the other: $Q_1+Q_2=0$.",
     r"The pair is isolated. What must be true of the heat each body receives?", r"$Q_1+Q_2=0$", [r"$Q_1=Q_2$", r"$T_1+T_2=0$"], r"Energy is conserved: one gains what the other loses."),
  st(1, r"With final temperature $T_f$ and constant heat capacities, [[$$C_1(T_f-T_1)+C_2(T_f-T_2)=0$$]]",
     r"Body 1 goes from $T_1$ to $T_f$. How much heat does it receive?", r"$C_1(T_f-T_1)$", [r"$C_1(T_f+T_1)$", r"$C_1T_f/T_1$"], r"$Q=C\,\Delta T$, final minus initial."),
  st(1, r"Collect the terms in $T_f$: $(C_1+C_2)\,T_f=C_1T_1+C_2T_2$, so [[$$T_f=\frac{C_1T_1+C_2T_2}{C_1+C_2}$$]]",
     r"Collect the terms in $T_f$. What multiplies it?", r"$C_1+C_2$", [r"$C_1C_2$", r"$C_1-C_2$"], r"Expand the brackets first."),
  st(1, r"**Large $C_1$.** Subtract $T_1$ from both sides: $$T_f-T_1=\frac{C_2(T_2-T_1)}{C_1+C_2}$$",
     r"Now find $T_f-T_1$ exactly.", r"$\dfrac{C_2(T_2-T_1)}{C_1+C_2}$", [r"$\dfrac{C_1(T_2-T_1)}{C_1+C_2}$", r"$\dfrac{C_2T_2}{C_1+C_2}$"], r"Put $T_1$ over the same denominator; the $C_1T_1$ terms cancel."),
  st(1, r"If $C_1\gg C_2$, then $C_1+C_2\approx$ [[$C_1$]], and $$T_f\approx T_1+\frac{C_2(T_2-T_1)}{C_1}$$",
     r"When $C_1\gg C_2$, what is $C_1+C_2$ close to?", r"$C_1$", [r"$C_2$", r"$0$"], r"Add a cup to a swimming pool."),
  st(1, r"**Meaning.** The body with the large heat capacity hardly changes temperature. This is why a [[thermometer]] must have a much smaller heat capacity than the object it measures.",
     r"Which body barely changes temperature?", r"The one with the large heat capacity", [r"The one with the small heat capacity", r"Neither: both change equally"], r"The correction term is divided by $C_1$."),
], fig='lever', first=True)

L('E3', 'c', r"Discuss thermal equilibrium and thermalization. State the zeroth law and explain how it justifies the measurement of temperature. List the properties of a good thermometer. Explain how thermal processes define an arrow of time.", [
  st(1, r"**Thermal contact.** When a hot body touches a cold one, heat flows from hot to [[cold]]: the hot body cools and the cold body warms.",
     r"A hot and a cold body touch. What flows, and which way?", r"Heat, from hot to cold", [r"Heat, from cold to hot", r"Temperature, from hot to cold"], r"Energy flows; temperature does not."),
  st(1, r"**Thermal equilibrium** is reached when there is no net [[heat flow]]: the temperatures are equal, and the macroscopic properties stop changing with time.",
     r"How do you know that equilibrium has been reached?", r"There is no net heat flow", [r"Both bodies reach 0 K", r"Both have the same energy"], r"Equal temperature does not mean equal energy."),
  st(1, r"**Thermalization** is the process of reaching thermal equilibrium. For constant heat capacities the common temperature is $T_f=\dfrac{C_1T_1+C_2T_2}{C_1+C_2}$.",
     r"What is the process of reaching equilibrium called?", r"Thermalization", [r"Thermometry", r"Condensation"], r"The equilibrium is thermal …"),
  st(1, r"**Zeroth law.** Two systems, each separately in thermal equilibrium with a [[third]], are in equilibrium with each other.",
     r"A is in equilibrium with C, and B is in equilibrium with C. Then …", r"A and B are in equilibrium with each other", [r"A and B must have the same energy", r"C must be hotter than A and B"], r"Same temperature as the same thing."),
  st(2, r"**Why this allows measurement.** Let the third system be a thermometer. If it reads the same with A and with B, then A and B would be in equilibrium with each other. The reading therefore labels a property they share, their [[temperature]]. In short, “thermometers work”.",
     r"The thermometer reads the same for A and for B. What have A and B in common?", r"The same temperature", [r"The same heat capacity", r"The same internal energy"], r"It is what the scale is marked in."),
  st(1, r"**Using it.** Leave the thermometer in contact until it reaches equilibrium. Then read a property that varies with temperature: the length of a liquid column, an electrical resistance, or the pressure of a gas.",
     r"Which of these can serve as the thermometer’s reading?", r"The resistance of a platinum wire", [r"The mass of the wire", r"The colour of the case"], r"It must change with temperature."),
  st(2, r"**A good thermometer** has (i) a heat capacity much [[smaller]] than the object’s, so that it does not disturb the temperature; (ii) good thermal contact and a quick response; (iii) a property that changes smoothly, measurably and always in the same direction with $T$; (iv) reproducible readings over the range needed.",
     r"Why should a thermometer have a small heat capacity?", r"So it does not disturb the object’s temperature", [r"So it never reaches equilibrium", r"So it stores more heat"], r"It must take some heat from the object to warm up."),
  st(1, r"**Arrow of time.** Hot and cold water mix to give lukewarm water, but lukewarm water never separates into hot and cold. A film of it run backwards looks wrong. Thermalization is [[irreversible]], so thermal processes single out a direction of time.",
     r"A film shows lukewarm water separating into hot and cold. What do you conclude?", r"The film is running backwards", [r"The water was stirred", r"Energy was not conserved"], r"Energy could still be conserved, yet we never see it."),
], fig='thermalize', first=True, covers=['S13', 'S14', 'S15'])
