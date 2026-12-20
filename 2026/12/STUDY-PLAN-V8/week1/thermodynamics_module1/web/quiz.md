# Web reader quiz data: Thermodynamics Module 1

Options for the web reader only (the PDFs keep the open checks). `build_reader.py` reads this file.

- `## n` is reading n of `../readings.md`.
- `C<k> <key> | (a) | (b) | (c) | (d)`: the options of check k of that reading (2 to 4 options, key a–d).
  The stem is the `@ check` line; the explanation shown after Evaluate is answer k of its Check answers block.
- `P<k>` starts practice problem k. The problem is printed as written in the reading, with an answer box.
  `? <key> | stem | options…` are the self-evaluation MCQs shown only after the student taps Evaluate;
  `= …` is the model answer shown after the self-evaluation MCQs are checked.
- Every numerical key was recomputed in Python (2026-12-20). Distractors are real mistakes
  (a unit not converted, °C used for K, a missing factor, the other side of a sign convention).

## 1

C1 b | part of the system | the boundary | the surroundings | none of the three
C2 a | open | closed | isolated
C3 a | Yes, its mass stays fixed | No, its mass can change
C4 d | heat only | matter only | work only | nothing
C5 c | $p$, $V$ and $n$ | $U$, $V$ and $T$ | $p$, $V$ and $T$ | $p$, $T$ and $m$
C6 a | Yes | No
C7 a | pure substance | homogeneous mixture | heterogeneous mixture
C8 c | pure substance | homogeneous mixture | heterogeneous mixture

P1
? a | What did you name as the system? | the air inside the tyre | the rubber of the tyre | the tyre and the rim together | the air around the car
? c | What did you name as the boundary? | the outer tread of the tyre | the road under the wheel | the inner surface of the tyre and valve | the metal rim alone
? b | When the tyre is pumped up, the boundary is | fixed, since rubber is rigid | movable, since the tyre swells | not needed for a tyre | imaginary, with no real surface
= A **thermodynamic system** is the part of the Universe selected for study; everything near it that can affect it is its **surroundings**, and the **boundary** separates the two. Tyre: the system is the air inside; the boundary is the inner surface of the tyre (with the valve); the surroundings are the rubber, the rim, the pump and the atmosphere. The tyre swells as it is pumped, so the boundary is **movable**.

P2
? a | (a) A human body is | open | closed | isolated
? b | (b) A sealed pressure cooker on a flame is | open | closed | isolated
? c | (c) An ideal sealed vacuum flask of tea is | open | closed | isolated
? a | (d) A kettle boiling with its lid off is | open | closed | isolated
= (a) **Open**: food, air and water enter and leave, and heat flows out. (b) **Closed**: heat enters from the flame, but no matter leaves the sealed cooker. (c) **Isolated**: neither matter nor energy crosses the walls. (d) **Open**: steam leaves and heat enters.

P3
? a | Is the bulb a hydrostatic system? | yes: fixed mass and composition | no: it holds three phases | no: the bulb is sealed | only if it is all vapour
? b | Which kind of hydrostatic system is it? | homogeneous mixture | pure substance | heterogeneous mixture
? c | Which coordinates describe it? | $p$, $V$ and $n$ | $U$, $p$ and $m$ | $p$, $V$ and $T$ | $T$ and $\rho$ only
= Yes, it is a hydrostatic system: constant mass and composition, a uniform pressure, and no gravitational, electric or magnetic effects. It is a **pure substance** (one compound, water, in three phases). Its equilibrium states are described by $p$, $V$ and $T$.

## 2

C1 b | a thermometer for $p$, a gauge for $T$ | a pressure gauge for $p$, a thermometer for $T$ | a pressure gauge for both | a thermometer for both
C2 c | $10^{20}$ | $3\times10^{20}$ | $6\times10^{20}$ | $1.2\times10^{21}$
C3 d | the temperature of the gas | the volume of the gas | the number of molecules | the pressure on the wall
C4 b | kinetic theory | statistical mechanics | classical thermodynamics
C5 a | amount, volume, pressure, temperature | the speed and position of each molecule | the volume and the fastest molecule | the pressure alone
C6 b | the amount of air | the volume | the composition | none of them
C7 b | Yes | No

P1
? b | A correct difference between the two descriptions: | the macroscopic one needs more numbers | the macroscopic one uses a few measurable quantities | the microscopic one uses $p$, $V$ and $T$ | the microscopic one needs no model of matter
? c | Kinetic theory starts from | the triple point of water | the microstates of the whole system | molecules moving at random and colliding | the first law of thermodynamics
? a | Statistical mechanics starts from | the microstates of the whole system | the speed of one molecule | the pressure of the gas | the heat capacity of the gas
= Macroscopic: a few quantities ($p$, $V$, $T$, $n$) suggested by the senses and measured with ordinary instruments, with no assumption about the structure of matter. Microscopic: the position and velocity of every molecule, about $10^{23}$ numbers, which need a model of matter and cannot be measured one by one. **Kinetic theory** starts from molecules moving at random and colliding, and gives the pressure and $pV=Nk_BT$. **Statistical mechanics** starts from the microstates of the whole system and uses statistics; for large $N$ it gives the laws of thermodynamics.

P2
? d | Which is NOT one of the four characteristics? | no special assumption about the structure of matter | only a few are needed | they can be measured directly | they need the speed of each molecule
? b | How is the pressure in the syringe obtained? | by counting molecular impacts | directly, with a pressure gauge | from the speed of one molecule | from the number of molecules
= (1) No special assumption about the structure of matter: a gauge reads the syringe pressure whether or not atoms exist. (2) Only a few are needed: $p$ with $V$ and $T$ describes the gas. (3) Suggested by our senses: we feel the plunger push back. (4) Measured directly: a pressure gauge reads $p$.

P3
? c | Which list describes the contents of the jar? | the speed of every molecule | its colour and smell | amount and composition, $V$, $p$, $T$ | the temperature alone
? a | The piston is pushed in. Which quantity is changed directly? | the volume | the composition | the amount of air | the amount of vapour
= The quantity and composition of the mixture (air with a little alcohol vapour), its volume, its pressure and its temperature. Pushing the piston in changes the **volume** directly; the pressure and temperature then change as a result.

## 3

C1 b | the number $N$ | the density $N/V$ | the volume $V$ | the total energy
C2 a | $10^{-2}$ | $10^{-4}$ | $10^{2}$ | $10^{-1}$
C3 d | $10^{-20}$ | $10^{10}$ | $10^{-5}$ | $10^{-10}$
C4 b | $600\,\mathrm J$ | $200\,\mathrm J$ | $1800\,\mathrm J$ | $300\,\mathrm J$
C5 a | intensive | extensive
C6 c | molecules move very slowly | the gas is at high pressure | no forces between molecules | molecules attract strongly
C7 b | Yes | No
C8 d | $2.33\times10^{2}\,\mathrm{Pa}$ | $1.16\times10^{5}\,\mathrm{Pa}$ | $4.66\times10^{5}\,\mathrm{Pa}$ | $2.33\times10^{5}\,\mathrm{Pa}$
C9 b | $6.02\times10^{23}$ | $2.41\times10^{23}$ | $1.51\times10^{24}$ | $2.41\times10^{20}$
C10 c | $1.16\times10^{5}\,\mathrm{Pa}$ | $4.66\times10^{5}\,\mathrm{Pa}$ | $2.33\times10^{5}\,\mathrm{Pa}$ | $0\,\mathrm{Pa}$

P1
? b | Which list holds only intensive variables? | mass, volume, heat capacity | temperature, density, specific heat capacity | temperature, volume, internal energy | density, mass, specific heat capacity
? d | Which list holds only extensive variables? | temperature, mass, volume | density, volume, internal energy | specific heat capacity, mass, volume | mass, volume, heat capacity
? a | Two identical $2\,\mathrm L$ samples at $300\,\mathrm K$ are joined. The result is | $4\,\mathrm L$ at $300\,\mathrm K$ | $4\,\mathrm L$ at $600\,\mathrm K$ | $2\,\mathrm L$ at $600\,\mathrm K$ | $2\,\mathrm L$ at $300\,\mathrm K$
= **Extensive** variables scale with the size of the system; **intensive** ones do not. Extensive: mass, volume, internal energy, heat capacity (each doubles when two copies are joined). Intensive: temperature, density, specific heat capacity (each stays the same; density and specific heat capacity are ratios of two extensive quantities). Joining two identical samples gives $4\,\mathrm L$ at $300\,\mathrm K$.

P2
? c | Which pair of equations of state is right? | $pV=nk_BT$ and $pV=NRT$ | $pV=RT/n$ and $pV=k_BT/N$ | $pV=nRT$ and $pV=Nk_BT$ | $pV=nR/T$ and $pV=Nk_B/T$
? a | The value of $k_B$ is | $1.381\times10^{-23}\,\mathrm{J\,K^{-1}}$ | $8.314\,\mathrm{J\,K^{-1}}$ | $6.022\times10^{23}\,\mathrm{J\,K^{-1}}$ | $1.381\times10^{23}\,\mathrm{J\,K^{-1}}$
? b | The volume of $0.25\,\mathrm{mol}$ at $2.0\times10^5\,\mathrm{Pa}$ and $320\,\mathrm K$ is | $33.3\,\mathrm L$ | $3.33\,\mathrm L$ | $0.333\,\mathrm L$ | $13.3\,\mathrm L$
= $pV=nRT$ (moles) and $pV=Nk_BT$ (molecules), with $R=8.314\,\mathrm{J\,mol^{-1}\,K^{-1}}$ and $k_B=1.381\times10^{-23}\,\mathrm{J\,K^{-1}}$. $V=nRT/p=0.25\times8.314\times320/(2.0\times10^5)=3.33\times10^{-3}\,\mathrm{m^3}=3.33\,\mathrm L$.

## 4

C1 c | $1.0\times10^{3}\,\mathrm J$ | $3.0\times10^{4}\,\mathrm J$ | $6.0\times10^{4}\,\mathrm J$ | $2.5\times10^{2}\,\mathrm J$
C2 a | from the $40\,^\circ\mathrm C$ block to the $300\,\mathrm K$ block | from the $300\,\mathrm K$ block to the $40\,^\circ\mathrm C$ block | no heat flows between them | heat flows both ways equally
C3 b | $3.36\times10^{4}\,\mathrm{J\,K^{-1}}$ | $2100\,\mathrm{J\,K^{-1}}$ | $525\,\mathrm{J\,K^{-1}}$ | $8400\,\mathrm{J\,K^{-1}}$
C4 c | $261.5\,\mathrm{J\,K^{-1}\,kg^{-1}}$ | $1046\,\mathrm{J\,K^{-1}\,kg^{-1}}$ | $4184\,\mathrm{J\,K^{-1}\,kg^{-1}}$ | $4.184\,\mathrm{J\,K^{-1}\,kg^{-1}}$
C5 d | $2.32\times10^{5}\,\mathrm{J\,K^{-1}\,mol^{-1}}$ | $7.53\,\mathrm{J\,K^{-1}\,mol^{-1}}$ | $4.18\times10^{3}\,\mathrm{J\,K^{-1}\,mol^{-1}}$ | $75.3\,\mathrm{J\,K^{-1}\,mol^{-1}}$
C6 a | $450\,\mathrm{J\,K^{-1}}$ | $1800\,\mathrm{J\,K^{-1}}$ | $900\,\mathrm{J\,K^{-1}}$ | $225\,\mathrm{J\,K^{-1}}$
C7 c | $2.7\times10^{4}\,\mathrm J$ | $9.0\times10^{3}\,\mathrm J$ | $1.8\times10^{4}\,\mathrm J$ | $3.6\times10^{4}\,\mathrm J$
C8 b | $3.3\times10^{4}\,\mathrm{J\,K^{-1}\,mol^{-1}}$ | $24.3\,\mathrm{J\,K^{-1}\,mol^{-1}}$ | $12.2\,\mathrm{J\,K^{-1}\,mol^{-1}}$ | $2.43\,\mathrm{J\,K^{-1}\,mol^{-1}}$
C9 b | Yes, it pushes a piston out | No, its volume is fixed
C10 d | it raises the temperature further | it leaks out through the walls | it raises the pressure of the gas | it does work pushing back the atmosphere
C11 a | $12.5\,\mathrm{J\,K^{-1}\,mol^{-1}}$ | $780\,\mathrm{J\,K^{-1}\,mol^{-1}}$ | $3.12\,\mathrm{J\,K^{-1}\,mol^{-1}}$ | $20.8\,\mathrm{J\,K^{-1}\,mol^{-1}}$
C12 c | $12.5\,\mathrm{J\,K^{-1}\,mol^{-1}}$ | $1300\,\mathrm{J\,K^{-1}\,mol^{-1}}$ | $20.8\,\mathrm{J\,K^{-1}\,mol^{-1}}$ | $5.19\,\mathrm{J\,K^{-1}\,mol^{-1}}$
C13 a | $8.3$, equal to $R$ | $33.3$, four times $R$ | $4.2$, half of $R$ | $0$, no difference

P1
? a | Why is "contains a lot of heat" wrong? | heat is energy in transit, not stored | heat is stored only in liquids | the stone holds no energy at all | heat is measured in kelvin
? b | Which way does heat flow? | from the lake to the stone | from the stone to the lake | no heat flows | it depends on the masses
? c | What does temperature tell you that heat does not? | how much energy the body holds | the heat capacity of the body | which way heat will flow | the mass of the body
= **Heat** is energy in transit because of a temperature difference; a body contains internal energy, not heat, and nothing in the stone records whether it was warmed by heat or by work. Heat flows from the stone ($80\,^\circ\mathrm C$) to the lake ($15\,^\circ\mathrm C$). **Temperature** decides the direction of heat flow; it does not say how much heat can be given, which depends on mass and material.

P2
? c | The relation between them is | $c=Cm$ | $C=c/m$ | $C=mc$ | $C=c+m$
? a | The heat capacity of the kettle is | $308\,\mathrm{J\,K^{-1}}$ | $481\,\mathrm{J\,K^{-1}}$ | $385\,\mathrm{J\,K^{-1}}$ | $30.8\,\mathrm{J\,K^{-1}}$
? d | The heat it takes in is | $2.93\times10^{4}\,\mathrm J$ | $7.7\times10^{3}\,\mathrm J$ | $308\,\mathrm J$ | $2.16\times10^{4}\,\mathrm J$
= $C=\text{đ}Q/dT$ (in $\mathrm{J\,K^{-1}}$); $c=C/m$ (in $\mathrm{J\,K^{-1}\,kg^{-1}}$), so $C=mc$. Kettle: $C=0.80\times385=308\,\mathrm{J\,K^{-1}}$; $Q=C\,\Delta T=308\times70=2.16\times10^4\,\mathrm J$.

P3
? b | Which is larger, and why? | $C_V$: the volume cannot change | $C_p$: the gas also does work as it expands | $C_V$: the pressure rises | they are equal for a gas
? a | The molar $C_V$ and $C_p$ of nitrogen ($\mathrm{J\,K^{-1}\,mol^{-1}}$) | $20.8$ and $29.1$ | $742$ and $1040$ | $2.65\times10^{4}$ and $3.71\times10^{4}$ | $0.742$ and $1.04$
? c | Their difference is about | $298\,\mathrm{J\,K^{-1}\,mol^{-1}}$ | $0$ | $8.3\,\mathrm{J\,K^{-1}\,mol^{-1}}$, equal to $R$ | $50\,\mathrm{J\,K^{-1}\,mol^{-1}}$
= Sketch 1: gas in a rigid box (constant volume, no work), giving $C_V$. Sketch 2: gas under a free piston (constant pressure, the gas pushes back the atmosphere), giving $C_p$. At constant pressure extra heat is needed for the work, so $C_p>C_V$. Nitrogen: $C_V=742\times0.028=20.8$ and $C_p=1040\times0.028=29.1\,\mathrm{J\,K^{-1}\,mol^{-1}}$; difference $8.3\,\mathrm{J\,K^{-1}\,mol^{-1}}\approx R$.

## 5

C1 c | $280\,\mathrm K$ | $325\,\mathrm K$ | $370\,\mathrm K$ | $650\,\mathrm K$
C2 b | both stay at their own temperatures | heat flows from $B$ to $A$ until they are equal | heat flows from $A$ to $B$ until they are equal | $B$ cools until it is colder than $A$
C3 a | zero | from the larger body to the smaller | from the first body to the second | constant, but not zero
C4 b | $345\,\mathrm K$ | $300.6\,\mathrm K$ | $389.4\,\mathrm K$ | $290\,\mathrm K$
C5 d | $1.8\times10^{5}\,\mathrm J$ | $4.9\times10^{5}\,\mathrm J$ | $5.0\times10^{3}\,\mathrm J$ | $4.5\times10^{4}\,\mathrm J$
C6 c | heat flows from $A$ to $B$ | heat flows from $B$ to $A$ | no net heat flows | both cool to $C$'s temperature
C7 a | the thermometer | block $A$ | block $B$ | the room air
C8 b | Yes | No
C9 b | from $A$ to $B$ | from $B$ to $A$ | no net flow | cannot be told

P1
? a | (a) With an adiabatic wall, after a long time | both keep their own temperatures | both reach $315\,\mathrm K$ | the cold tank warms a little | the hot tank cools to $290\,\mathrm K$
? d | (b) With a diathermic wall, after a long time | both keep their own temperatures | the hot tank gets hotter | heat flows from $290$ to $340\,\mathrm K$ | both reach one common temperature
? b | With the adiabatic wall, a tank's state can still be changed by | heat through the wall | work, such as a moving piston | nothing at all | heat from the other tank
= (a) **Adiabatic** wall: no heat passes, so the tanks stay at $290\,\mathrm K$ and $340\,\mathrm K$ however long we wait; a tank's state can be changed only by work (a piston, a paddle). (b) **Diathermic** wall: heat flows from the $340\,\mathrm K$ tank to the $290\,\mathrm K$ tank until both reach one common temperature; a tank's state can be changed by heat or by work.

P2
? c | The condition for thermal equilibrium is | equal pressure | equal heat capacity | equal temperature | equal mass
? b | The final temperature is | $332.5\,\mathrm K$ | $303.6\,\mathrm K$ | $323.1\,\mathrm K$ | $295.0\,\mathrm K$
= **Thermal equilibrium**: the macroscopic properties stop changing and there is no net heat flow; the condition is **equal temperature**. $C_1=0.30\times900=270\,\mathrm{J\,K^{-1}}$, $C_2=0.50\times4184=2092\,\mathrm{J\,K^{-1}}$; $T_f=(270\times370+2092\times295)/(270+2092)=303.6\,\mathrm K$.

P3
? a | The zeroth law says | two systems each in equilibrium with a third are in equilibrium with each other | heat flows from a hot body to a cold one by itself | energy is conserved in every thermal process | the temperature of a reservoir never changes
? c | The thermometer plays the role of | the first system | the reservoir | the third system | the surroundings
? d | Why must the thermometer have a small heat capacity? | so it can read above $100\,^\circ\mathrm C$ | so it holds more heat | so it costs less to make | so it does not change the body's temperature
= **Zeroth law**: two systems, each separately in thermal equilibrium with a third, are in thermal equilibrium with each other. The thermometer is the third system: it reads the same value on $A$ and on $B$, so $A$ and $B$ are in equilibrium and share one property, their **temperature**; this defines temperature and makes every calibrated thermometer consistent. Its heat capacity must be small so that touching the body does not change the temperature it measures.

## 6

C1 c | the volume of the gas | the mass of the gas | the pressure of the gas | the length of the bulb
C2 c | one | two | three | four
C3 a | every real gas then behaves like an ideal gas | the pressure is then easier to read | the bulb is then at the triple point | the volume then becomes zero
C4 b | $210\,\mathrm K$ | $355\,\mathrm K$ | $273\,\mathrm K$ | $380\,\mathrm K$
C5 b | $5.46\times10^{4}\,\mathrm{Pa}$ | $2.93\times10^{4}\,\mathrm{Pa}$ | $4.00\times10^{4}\,\mathrm{Pa}$ | $1.46\times10^{4}\,\mathrm{Pa}$
C6 b | a bucket of water | a lake
C7 a | $3.0\times10^{-5}\,\mathrm K$ | $3.3\times10^{4}\,\mathrm K$ | $1.2\times10^{14}\,\mathrm K$ | $3.0\times10^{-4}\,\mathrm K$
C8 d | $0.070\,\mathrm K$ | $1.4\,\mathrm K$ | $2.5\times10^{8}\,\mathrm K$ | $14\,\mathrm K$

P1
? b | What is kept fixed in a constant-volume gas thermometer? | the pressure of the gas | the volume of the gas | the temperature of the bulb | the level of the reservoir
? a | The bath temperature on this gas's scale is | $384\,\mathrm K$ | $194\,\mathrm K$ | $273\,\mathrm K$ | $342\,\mathrm K$
? d | Which limit gives the ideal-gas temperature? | $T\to0$ | $V\to0$ | $p\to\infty$ | $p_{\rm tp}\to0$
= A bulb of gas at fixed volume sits in the bath; the mercury reservoir is moved until the mercury touches a fixed mark, and the difference in levels gives the gas pressure, which is proportional to $T$. $T=273.16\times2.25/1.60=384\,\mathrm K$. Repeat with less and less gas: $T=273.16\,\mathrm K\times\lim_{p_{\rm tp}\to0}(p/p_{\rm tp})$ is the same for every gas.

P2
? c | The rise in the tank's temperature is about | $200\,\mathrm K$ | $1.6\times10^{3}\,\mathrm K$ | $3.2\times10^{-6}\,\mathrm K$ | $3.2\times10^{-3}\,\mathrm K$
? a | Why does the tank act as a reservoir? | its heat capacity is so large that $\Delta T=Q/C$ is tiny | it is hotter than the block | it is perfectly insulated | it holds no internal energy
= A **reservoir** is a body so large that it can give or take any ordinary amount of heat with no noticeable change in temperature. The block gives $Q=8.0\times(500-300)=1600\,\mathrm J$; the tank warms by $1600/5.0\times10^8=3.2\times10^{-6}\,\mathrm K$, too small to notice, because its heat capacity is so large.

## 7

C1 a | a microstate | a macrostate
C2 b | a microstate | a macrostate
C3 c | $12$ | $4$ | $6$ | $2$
C4 b | $6$ | $20$ | $15$ | $64$
C5 d | $0.17$ | $0.50$ | $0.05$ | $0.31$
C6 a | $0.016$ | $0.17$ | $0.50$ | $0.10$
C7 a | Yes | No
C8 b | $T$, $V$ and $N$ | $E$, $V$ and $N$ | $T$, $V$ and $\mu$ | $E$, $p$ and $T$
C9 a | Yes | No
C10 c | the energy $E$ | the volume $V$ | the chemical potential $\mu$ | the temperature $T$
C11 a | $1.25$ | $0.75$ | $0.25$ | $5.0$
C12 c | $0.5$ | $2.0$ | $1.5$ | $1.0$
C13 b | $\tfrac12$ | $\tfrac13$ | $\tfrac23$ | $\tfrac14$
C14 d | $\varepsilon$ | $\varepsilon/2$ | $2\varepsilon/3$ | $\varepsilon/3$

P1
? c | The multiplicities for 0, 1, 2, 3, 4, 5 heads are | 1, 4, 6, 4, 1, 1 | 1, 2, 3, 3, 2, 1 | 1, 5, 10, 10, 5, 1 | 5, 10, 15, 10, 5, 1
? a | The total number of microstates is | $32$ | $25$ | $10$ | $120$
? b | The probability of exactly two heads is | $0.20$ | $0.31$ | $0.40$ | $0.10$
? d | Which of these is a macrostate? | H, T, T, H, T in that order | T, T, H, H, T in that order | H, H, H, T, T in that order | two heads out of five
= Macrostates $n=0,\dots,5$ heads with $\Omega(n)=5!/[n!(5-n)!]=1,5,10,10,5,1$. Total $2^5=32$ microstates; $P(2)=10/32=0.31$. A **microstate** says which way up each coin lies (H, T, T, H, T); a **macrostate** gives only the count (two heads), and 10 microstates belong to that macrostate.

P2
? b | (a) A sealed, rigid, perfectly insulated flask | canonical | microcanonical | grand canonical
? a | (b) A sealed rigid vial in a large water bath | canonical | microcanonical | grand canonical
? c | (c) A small imaginary region inside a large room of gas | canonical | microcanonical | grand canonical
? d | The canonical ensemble differs from the microcanonical in that | its volume can change | its particle number can change | it has no fixed temperature | its energy can change while $T$ is fixed
= (a) **Microcanonical**: isolated, fixed $E$, $V$, $N$. (b) **Canonical**: energy exchanged with the bath, fixed $T$, $V$, $N$. (c) **Grand canonical**: energy and particles cross the imaginary surface, fixed $T$, $V$, $\mu$. A microcanonical copy is isolated with fixed energy and equally likely microstates; a canonical copy exchanges energy with a reservoir, so its energy can change, $T$ is fixed, and a microstate of energy $E_i$ has probability proportional to $e^{-E_i/k_BT}$.

## 8

C1 b | Yes | No
C2 c | the pressure | the volume | the temperature | the density
C3 b | Yes | No
C4 b | Yes | No
C5 a | Yes | No
C6 b | thermal | mechanical | chemical
C7 b | Yes | No
C8 a | zero | twice the start value | the start value of $f$ | it depends on the loop
C9 c | they are very small amounts | they are always positive | their integrals depend on the path | they are measured in joules
C10 a | Yes | No
C11 c | $0$ | $1$ | $2$ | $4$
C12 a | $x^2y$ | $2xy$ | $xy^2$ | $x^2+y$
C13 b | $4\times10^{-5}$ | $10^{-3}$ | $10^{-4}$ | $1.0$
C14 d | to make $\kappa$ negative for a gas | because $p$ is measured below $1\,\mathrm{atm}$ | because $V$ rises as $p$ rises | to make $\kappa$ positive, since $V$ falls as $p$ rises
C15 a | $1.2\times10^{6}\,\mathrm{Pa}$ | $1.2\times10^{-12}\,\mathrm{Pa}$ | $8.3\times10^{-7}\,\mathrm{Pa}$ | $1.2\times10^{3}\,\mathrm{Pa}$
C16 b | $3.6\times10^{6}\,\mathrm{Pa}$ | $3.7\times10^{6}\,\mathrm{Pa}$ | $1.2\times10^{6}\,\mathrm{Pa}$ | $1.3\times10^{6}\,\mathrm{Pa}$

P1
? b | The three conditions are | thermal, electrical and chemical | thermal, mechanical and chemical | mechanical, magnetic and thermal | chemical, optical and mechanical
? b | Which equilibrium is missing between the two tanks? | thermal | mechanical | chemical | none: all three hold
? c | When the valve is opened | nothing changes: $T$ is equal | heat flows, but no gas moves | gas flows to the $2\,\mathrm{atm}$ tank until $p$ is equal | gas flows to the $5\,\mathrm{atm}$ tank until $p$ is equal
= **Thermal** (uniform temperature; fails when one end of a box is heated), **mechanical** (no unbalanced force or pressure difference; fails when a free piston has different pressures on its two sides), **chemical** (no net reaction or diffusion; fails while sugar dissolves). The tanks are at one temperature, so thermal equilibrium holds (and chemical, same gas); the pressures differ, so there is no mechanical equilibrium. When the valve opens, gas flows from the $5\,\mathrm{atm}$ tank to the $2\,\mathrm{atm}$ tank until the pressures are equal.

P2
? a | Setting $dV=0$ gives | $dp=(\beta/\kappa)\,dT$ | $dp=(\kappa/\beta)\,dT$ | $dp=\beta\kappa\,dT$ | $dp=-(\beta/\kappa)\,dT$
? c | The pressure rise is | $4.29\times10^{5}\,\mathrm{Pa}$ | $1.03\times10^{7}\,\mathrm{Pa}$ | $1.71\times10^{6}\,\mathrm{Pa}$ | $9.3\times10^{-6}\,\mathrm{Pa}$
? d | The final pressure is | $1.71\times10^{6}\,\mathrm{Pa}$ | $1.01\times10^{5}\,\mathrm{Pa}$ | $5.30\times10^{5}\,\mathrm{Pa}$ | $1.82\times10^{6}\,\mathrm{Pa}$
= Constant volume: $0=\beta V\,dT-\kappa V\,dp$, so $dp=(\beta/\kappa)\,dT$ and $\Delta p=(\beta/\kappa)\Delta T$ for nearly constant $\beta$, $\kappa$. $\beta/\kappa=2.1\times10^{-4}/4.9\times10^{-10}=4.29\times10^5\,\mathrm{Pa\,K^{-1}}$; $\Delta T=4\,\mathrm K$; $\Delta p=1.71\times10^6\,\mathrm{Pa}$; $p_f=1.013\times10^5+1.71\times10^6=1.82\times10^6\,\mathrm{Pa}$ (about $18\,\mathrm{atm}$).

## 9

C1 a | Yes | No
C2 b | as heat | as work
C3 c | $200\,\mathrm J$ | $-200\,\mathrm J$ | $400\,\mathrm J$ | $300\,\mathrm J$
C4 b | $140\,\mathrm J$ | $300\,\mathrm J$ | $220\,\mathrm J$ | $80\,\mathrm J$
C5 d | $450\,\mathrm J$ | $-150\,\mathrm J$ | $300\,\mathrm J$ | $150\,\mathrm J$
C6 c | $150\,\mathrm J$ | $80\,\mathrm J$ | $300\,\mathrm J$ | $0\,\mathrm J$
C7 b | $0\,\mathrm J$ | $250\,\mathrm J$ | $-250\,\mathrm J$ | $125\,\mathrm J$
C8 a | $200\,\mathrm J$ | $2.0\times10^{5}\,\mathrm J$ | $500\,\mathrm J$ | $300\,\mathrm J$
C9 b | $700\,\mathrm J$ | $300\,\mathrm J$ | $500\,\mathrm J$ | $-300\,\mathrm J$
C10 d | $6.68\times10^{5}\,\mathrm J$ | $0.668\,\mathrm J$ | $167\,\mathrm J$ | $668\,\mathrm J$
C11 a | $1700\,\mathrm J$ | $1.7\times10^{6}\,\mathrm J$ | $850\,\mathrm J$ | $425\,\mathrm J$
C12 c | $0.12\,\mathrm J$ | $60\,\mathrm J$ | $120\,\mathrm J$ | $1.2\times10^{5}\,\mathrm J$
C13 b | $1820\,\mathrm J$ | $1580\,\mathrm J$ | $1700\,\mathrm J$ | $120\,\mathrm J$

P1
? b | The mathematical form, with work done on the system, is | $\Delta U=\Delta Q-\Delta W$ | $\Delta U=\Delta Q+\Delta W$ | $\Delta Q=\Delta U+\Delta W$ | $\Delta U=\Delta W-\Delta Q$
? a | A limitation of the first law: | it does not give the direction of a process | it does not conserve energy | it does not apply to gases | it does not define internal energy
? c | $\Delta U$ when $40\,\mathrm J$ of heat is lost and $90\,\mathrm J$ of work is done on it | $130\,\mathrm J$ | $-130\,\mathrm J$ | $50\,\mathrm J$ | $-50\,\mathrm J$
= Energy is conserved, and heat and work are both forms of energy: $\Delta U=\Delta Q+\Delta W$, $dU=\text{đ}Q+\text{đ}W$, with $\Delta Q>0$ for heat supplied to the system and $\Delta W>0$ for work done on it. Significance: heat is energy; $U$ is a function of state; no perpetual-motion machine of the first kind. Limitations: it gives no direction for a process and no limit on turning heat into work. $\Delta U=-40+90=50\,\mathrm J$.

P2
? d | (a) In a cyclic process | $\Delta Q=0$ | $\Delta W=0$ | $W_{\rm by}=0$ | $\Delta U=0$
? b | (b) In a thermally isolated process | $\Delta U=\Delta Q$ | $\Delta U=\Delta W$ | $\Delta U=0$ | $\Delta W=0$
? a | (c) In heating at constant volume | $\Delta U=\Delta Q$ | $\Delta U=\Delta W$ | $\Delta Q=0$ | $\Delta U=0$
? c | The net work done by the gas in the cycle is | $0\,\mathrm J$ | $-420\,\mathrm J$ | $420\,\mathrm J$ | $840\,\mathrm J$
= (a) Cycle: $\Delta U=0$, so the net work done by the system equals the net heat it takes in. (b) Thermally isolated: $\text{đ}Q=0$, so $\Delta U=\Delta W$. (c) Constant volume: $\text{đ}W=0$, so $\Delta U=\Delta Q$. Net work done by the gas $=420\,\mathrm J$.

P3
? b | The blank is | mass | energy | momentum | temperature
? d | How does the first law show that heat is a form of energy? | heat is measured in kelvin | heat always flows from hot to cold | heat and temperature are the same | heat and work add up to the change in $U$
= Energy. Heat and work together account for every change in the internal energy, $\Delta U=\Delta Q+\Delta W$, so heat is counted in the same energy balance as work. Joule's experiments showed that a fixed amount of work always gives the same heating.

P4
? a | The work done is | $0\,\mathrm J$ | $150\,\mathrm J$ | $-150\,\mathrm J$ | $75\,\mathrm J$
? c | The change in internal energy is | $0\,\mathrm J$ | $-150\,\mathrm J$ | $150\,\mathrm J$ | $300\,\mathrm J$
? b | At constant volume, when heat is given to a system, $U$ | falls by the same amount | rises by the same amount | stays the same | rises by half of it
= The container is rigid, so $dV=0$ and no work is done: $W=0$. $\Delta U=\Delta Q=150\,\mathrm J$. When heat is given and no work is done, the internal energy rises by the heat supplied.

P5
? c | An isolated system exchanges | matter only | energy only | neither matter nor energy | both matter and energy
? a | Its change in internal energy over any time is | zero | the heat it gives out | the work it does | rising with time
? d | Parts inside it can still change temperature because | heat enters from outside | work is done on it | its total energy grows | heat flows between its parts
= An **isolated system** exchanges neither matter nor energy with its surroundings. $\text{đ}Q=0$ and $\text{đ}W=0$, so $\Delta U=0$ over any time. Energy can still move between its parts (heat flows from hot parts to cold parts inside), so local temperatures change while the total internal energy stays fixed.

P6
? b | The work done by the gas is | $0.90\,\mathrm J$ | $91.2\,\mathrm J$ | $152\,\mathrm J$ | $60.8\,\mathrm J$
? d | The change in its internal energy is | $341\,\mathrm J$ | $250\,\mathrm J$ | $189\,\mathrm J$ | $159\,\mathrm J$
= $W_{\rm by}=p\,\Delta V=1.5\times1.013\times10^5\times0.6\times10^{-3}=91.2\,\mathrm J$. $\Delta U=\Delta Q-W_{\rm by}=250-91.2=159\,\mathrm J$.

P7
? a | The heat absorbed is | $6600\,\mathrm J$ | $6.6\,\mathrm J$ | $660\,\mathrm J$ | $6.6\times10^{4}\,\mathrm J$
? c | The work done by the steam is | $271\,\mathrm J$ | $5.41\,\mathrm J$ | $541\,\mathrm J$ | $1810\,\mathrm J$
? b | The increase in internal energy is | $7141\,\mathrm J$ | $6059\,\mathrm J$ | $6600\,\mathrm J$ | $6329\,\mathrm J$
= $Q=mL=3.0\times10^{-3}\times2.20\times10^6=6600\,\mathrm J$. $W_{\rm by}=p\,m(v_2-v_1)=2.0\times1.013\times10^5\times3.0\times(892-1.06)\times10^{-6}=541\,\mathrm J$. $\Delta U=6600-541=6059\,\mathrm J$.

## 10

C1 b | positive | negative | zero
C2 c | the pressure of the system | the heat absorbed | the work done by the system | the change in internal energy
C3 a | $900\,\mathrm J$ | $300\,\mathrm J$ | $600\,\mathrm J$ | $1200\,\mathrm J$
C4 b | $900\,\mathrm J$ | $300\,\mathrm J$ | $600\,\mathrm J$ | $400\,\mathrm J$
C5 c | $900\,\mathrm J$ | $300\,\mathrm J$ | $600\,\mathrm J$ | $1200\,\mathrm J$
C6 a | $8.0$ | $2.0$ | $4.0$ | $16$
C7 c | $11.1\,\mathrm J$ | $488\,\mathrm J$ | $1.12\times10^{3}\,\mathrm J$ | $811\,\mathrm J$
C8 a | Yes | No
C9 a | zero | equal to the external work | equal to $p\,dV$ | equal to the heat absorbed
C10 d | $400\,\mathrm J$ | $365\,\mathrm J$ | $435\,\mathrm J$ | $35\,\mathrm J$
C11 c | $365\,\mathrm J$ | $400\,\mathrm J$ | $435\,\mathrm J$ | $35\,\mathrm J$
C12 a | $7.41\times10^{-6}\,\mathrm{m^3}$ | $7.41\times10^{-3}\,\mathrm{m^3}$ | $5.4\times10^{4}\,\mathrm{m^3}$ | $1.35\times10^{5}\,\mathrm{m^3}$
C13 c | $500\,\mathrm{Pa}$ | $5.07\times10^{4}\,\mathrm{Pa}$ | $5.07\times10^{7}\,\mathrm{Pa}$ | $1.01\times10^{5}\,\mathrm{Pa}$
C14 d | $0.27\,\mathrm J$ | $130\,\mathrm J$ | $5.3\times10^{-9}\,\mathrm J$ | $0.13\,\mathrm J$

P1
? b | The work done on the gas for a small change is | $\text{đ}W=p\,dV$ | $\text{đ}W=-p\,dV$ | $\text{đ}W=V\,dp$ | $\text{đ}W=-V\,dp$
? c | (a) Constant pressure first, then constant volume: work by the gas | $250\,\mathrm J$ | $375\,\mathrm J$ | $500\,\mathrm J$ | $0\,\mathrm J$
? a | (b) Constant volume first, then constant pressure: work by the gas | $250\,\mathrm J$ | $375\,\mathrm J$ | $500\,\mathrm J$ | $0\,\mathrm J$
? d | The two results show that | work is a function of state | the gas does no work | the two paths are equal | work depends on the path
= Force on the piston $F=pA$; a move $dx$ changes the volume by $dV=A\,dx$; work by the gas $F\,dx=p\,dV$, so work on the gas $\text{đ}W=-p\,dV$. (a) $250\,\mathrm{kPa}\times2.0\,\mathrm L=500\,\mathrm J$ (the constant-volume leg does no work). (b) $125\,\mathrm{kPa}\times2.0\,\mathrm L=250\,\mathrm J$. Same end states, different work: work depends on the path, so it is not a function of state.

P2
? c | The area under a $p$–$V$ curve represents | pressure | volume | work | temperature
? a | For a clockwise cycle, the net work done by the gas is | the area enclosed by the cycle | zero, since the gas returns | the area under the upper path only | the area under the lower path only
= An **indicator diagram** ($p$–$V$ diagram) plots $p$ against $V$; each point is an equilibrium state and a quasistatic process is a curve. The area under a curve is **work**. Uses: it shows the states and the path at a glance; the area gives the work done; it shows that work depends on the path; its slope tells the kind of process. For a clockwise cycle the net work done by the gas is the enclosed area.

P3
? b | Which one appears as $p\,dV$ in the first law? | internal work | external work | both together | neither
? a | The internal work is | $50\,\mathrm J$ | $600\,\mathrm J$ | $650\,\mathrm J$ | $550\,\mathrm J$
? c | The heat absorbed is | $550\,\mathrm J$ | $600\,\mathrm J$ | $650\,\mathrm J$ | $50\,\mathrm J$
= **External work** is done by the system as a whole on its surroundings and crosses the boundary; it is the $p\,dV$ term. **Internal work** is done by one part of the system on another (molecules moving apart against attraction); it stays inside as part of $\Delta U$. Internal work $=50\,\mathrm J$; $\Delta Q=\Delta U+W_{\rm by}=50+600=650\,\mathrm J$.

P4
? a | (a) $pV$ constant along the path | $668\,\mathrm J$ | $6.59\,\mathrm J$ | $1100\,\mathrm J$ | $810\,\mathrm J$
? d | (b) A straight line on the $p$–$V$ diagram | $668\,\mathrm J$ | $405\,\mathrm J$ | $1216\,\mathrm J$ | $810\,\mathrm J$
? b | Why do the answers differ? | the end states differ | work depends on the path between them | $pV$ differs at the two ends | the straight line has no area
= $pV=6.0\,\mathrm{L\,atm}$ at both ends. (a) $W=p_1V_1\ln(V_2/V_1)=6.0\ln3=6.59\,\mathrm{L\,atm}=668\,\mathrm J$. (b) Trapezium: $\tfrac12(3.0+1.0)\times4.0=8.0\,\mathrm{L\,atm}=810\,\mathrm J$. Work is the area under the path, and the straight line lies above the hyperbola.

P5
? c | The work done on the lead is | $W=\kappa Vp_f$ | $W=\kappa Vp_f^2$ | $W=\tfrac12\kappa Vp_f^2$ | $W=\tfrac12Vp_f/\kappa$
? a | The volume of the lead is | $4.42\times10^{-6}\,\mathrm{m^3}$ | $4.42\times10^{-3}\,\mathrm{m^3}$ | $5.65\times10^{5}\,\mathrm{m^3}$ | $2.26\times10^{-4}\,\mathrm{m^3}$
? d | The work done on the lead is | $3.3\times10^{-11}\,\mathrm J$ | $0.67\,\mathrm J$ | $334\,\mathrm J$ | $0.33\,\mathrm J$
= $\text{đ}W=-p\,dV$ and $dV=-\kappa V\,dp$ at constant $T$, so $\text{đ}W=\kappa Vp\,dp$ and $W=\tfrac12\kappa V(p_f^2-p_i^2)$. $V=0.050/11300=4.42\times10^{-6}\,\mathrm{m^3}$; $p_f=800\times1.013\times10^5=8.10\times10^7\,\mathrm{Pa}$; $W=\tfrac12\times2.3\times10^{-11}\times4.42\times10^{-6}\times(8.10\times10^7)^2=0.33\,\mathrm J$.

## 11

C1 c | the volume | the temperature | the pressure | the internal energy
C2 a | the volume | the temperature | the pressure | the heat
C3 b | $665\,\mathrm J$ | $333\,\mathrm J$ | $1580\,\mathrm J$ | $166\,\mathrm J$
C4 a | $6.24\,\mathrm L$ | $62.4\,\mathrm L$ | $0.624\,\mathrm L$ | $7.90\,\mathrm L$
C5 c | $7.90\,\mathrm L$ | $0.166\,\mathrm L$ | $1.66\,\mathrm L$ | $3.33\,\mathrm L$
C6 c | $V\,\Delta p$ | $nR\,\Delta T$ | zero | $nC_V\,\Delta T$
C7 a | $2.91\times10^{3}\,\mathrm J$ | $1.46\times10^{3}\,\mathrm J$ | $4.07\times10^{3}\,\mathrm J$ | $1.46\times10^{4}\,\mathrm J$
C8 b | $0.80\,\mathrm{atm}$ | $1.25\,\mathrm{atm}$ | $1.0\,\mathrm{atm}$ | $1.75\,\mathrm{atm}$

P1
? a | The quantity held constant is | the pressure | the volume | the temperature | the internal energy
? c | Its value is | $8.31\times10^{3}\,\mathrm{Pa}$ | $2.49\times10^{2}\,\mathrm{Pa}$ | $9.98\times10^{4}\,\mathrm{Pa}$ | $1.20\times10^{5}\,\mathrm{Pa}$
? b | The new volume is | $0.018\,\mathrm{m^3}$ | $0.035\,\mathrm{m^3}$ | $0.025\,\mathrm{m^3}$ | $0.042\,\mathrm{m^3}$
= An **isobaric process** is a change at constant pressure; for an ideal gas $V_1/T_1=V_2/T_2$. $p=nRT/V=8.314\times300/0.025=9.98\times10^4\,\mathrm{Pa}$ (held constant). $V_2=0.025\times420/300=0.035\,\mathrm{m^3}$.

P2
? d | The work done in an isobaric process is | $nRT\ln(V_2/V_1)$ | zero | $nC_V(T_2-T_1)$ | $p(V_2-V_1)=nR(T_2-T_1)$
? a | The work for $3.0\,\mathrm{mol}$ heated from $290$ to $340\,\mathrm K$ | $1.25\,\mathrm{kJ}$ | $0.42\,\mathrm{kJ}$ | $8.48\,\mathrm{kJ}$ | $3.74\,\mathrm{kJ}$
= $W_{\rm by}=\int_{V_1}^{V_2}p\,dV=p(V_2-V_1)=nR(T_2-T_1)$, since $p$ is constant and $pV=nRT$. $W=3.0\times8.314\times50=1.25\times10^3\,\mathrm J$.

P3
? b | The slope of an isobaric line is | infinite | zero | $-p/V$ | $-\gamma p/V$
? c | The slope of an isochoric line is | zero | $-p/V$ | infinite | $1$
? a | The work done when the sealed rigid flask is heated is | zero | $p\,\Delta V$ | $nR\,\Delta T$ | $nC_p\,\Delta T$
= Isobaric: constant $p$, $V/T$ constant, $W=p\,\Delta V$, a horizontal line (slope 0). Isochoric: constant $V$, $p/T$ constant, $W=0$ and $Q=\Delta U$, a vertical line (slope infinite). The sealed rigid flask cannot expand, so the work done is zero.

P4
? d | An isobaric expansion is drawn as | a vertical line upward | a hyperbola to the right | a horizontal line to the left | a horizontal line to the right
? b | An isochoric cooling is drawn as | a vertical line upward | a vertical line downward | a horizontal line to the left | a falling curve
? c | The work in the isobaric expansion is shaded as | the area to the left of the line | no area at all | the rectangle under the line to the $V$ axis | the triangle above the line
= From the common state $A$: isobaric expansion, horizontal arrow to the right; isobaric compression, horizontal arrow to the left; isochoric heating, vertical arrow up; isochoric cooling, vertical arrow down. The work in the isobaric expansion is the rectangle between the line and the $V$ axis, of height $p$ and width $V_2-V_1$.

## 12

C1 b | $1.67$ | $1.40$ | $0.71$ | $2.50$
C2 a | $27.7\,\mathrm{J\,mol^{-1}\,K^{-1}}$ | $6.40\,\mathrm{J\,mol^{-1}\,K^{-1}}$ | $36.0\,\mathrm{J\,mol^{-1}\,K^{-1}}$ | $2.49\,\mathrm{J\,mol^{-1}\,K^{-1}}$
C3 d | $21.3\,\mathrm{J\,mol^{-1}\,K^{-1}}$ | $27.7\,\mathrm{J\,mol^{-1}\,K^{-1}}$ | $8.31\,\mathrm{J\,mol^{-1}\,K^{-1}}$ | $36.0\,\mathrm{J\,mol^{-1}\,K^{-1}}$
C4 a | $8.3$, equal to $R$ | $63.7$, their sum | $1.3$, equal to $\gamma$ | $0$, they are equal
C5 c | $RT$ | $\tfrac32RT$ | $\tfrac12RT$ | $\tfrac52RT$
C6 b | two | three | five | six
C7 c | three | one | two | five
C8 a | $20.8\,\mathrm{J\,mol^{-1}\,K^{-1}}$ | $29.1\,\mathrm{J\,mol^{-1}\,K^{-1}}$ | $5.94\,\mathrm{J\,mol^{-1}\,K^{-1}}$ | $12.5\,\mathrm{J\,mol^{-1}\,K^{-1}}$
C9 c | $8.3\times10^{3}\,\mathrm J$ | $-1.16\times10^{4}\,\mathrm J$ | $-8.3\times10^{3}\,\mathrm J$ | $-2.1\times10^{2}\,\mathrm J$
C10 b | $8.3\times10^{3}\,\mathrm J$ | $1.16\times10^{4}\,\mathrm J$ | $2.9\times10^{2}\,\mathrm J$ | $3.3\times10^{3}\,\mathrm J$

P1
? a | Why is $(\partial U/\partial V)_T=0$ for an ideal gas? | $U$ depends only on $T$ | the volume is fixed | the pressure is fixed | $C_V$ is zero
? c | For one mole, $(\partial V/\partial T)_p$ equals | $R/V$ | $p/R$ | $R/p$ | $RT/p$
? b | $C_p>C_V$ because | at constant pressure $U$ rises more | at constant pressure the gas also does work $R\,dT$ per mole | at constant volume heat is lost | $R$ is negative
= $\text{đ}Q=dU+p\,dV$ with $dU=(\partial U/\partial T)_VdT+(\partial U/\partial V)_TdV$ gives $C_V=(\partial U/\partial T)_V$ and $C_p-C_V=[(\partial U/\partial V)_T+p](\partial V/\partial T)_p$. For an ideal gas $(\partial U/\partial V)_T=0$ ($U$ depends on $T$ only) and $(\partial V/\partial T)_p=R/p$ from $V=RT/p$, so $C_p-C_V=p\cdot R/p=R$. At constant pressure the gas expands and does work $p\,dV=R\,dT$ per mole, so it needs more heat per kelvin.

P2
? d | For a monatomic ideal gas | $C_V=\tfrac52R$, $\gamma=1.4$ | $C_V=3R$, $\gamma=\tfrac43$ | $C_V=R$, $\gamma=2$ | $C_V=\tfrac32R$, $\gamma=\tfrac53$
? b | A comment true for every ideal gas: | $C_V$ grows with pressure | $C_p-C_V=R$ | $\gamma$ is always $\tfrac53$ | $C_p=C_V$
? a | Heat for $3.0\,\mathrm{mol}$ of argon, $25\,\mathrm K$, constant volume | $935\,\mathrm J$ | $1559\,\mathrm J$ | $312\,\mathrm J$ | $623\,\mathrm J$
? c | The same at constant pressure | $935\,\mathrm J$ | $2183\,\mathrm J$ | $1559\,\mathrm J$ | $520\,\mathrm J$
= $C_V=dU/dT=\tfrac32R=12.5$, $C_p=C_V+R=\tfrac52R=20.8\,\mathrm{J\,mol^{-1}\,K^{-1}}$, $\gamma=\tfrac53$. Comments: $C_p-C_V=R$ for every ideal gas; $C_V$ and $C_p$ depend only on the degrees of freedom; $\gamma$ falls from $\tfrac53$ towards 1 for more complex molecules. Argon: $Q_V=3.0\times12.47\times25=935\,\mathrm J$; $Q_p=3.0\times20.79\times25=1559\,\mathrm J$.

P3
? a | $C_V$ per mole of the air is | $20.8\,\mathrm{J\,mol^{-1}\,K^{-1}}$ | $29.1\,\mathrm{J\,mol^{-1}\,K^{-1}}$ | $8.31\,\mathrm{J\,mol^{-1}\,K^{-1}}$ | $5.94\,\mathrm{J\,mol^{-1}\,K^{-1}}$
? c | The change in internal energy is | $2.10\times10^{5}\,\mathrm J$ | $5.99\times10^{4}\,\mathrm J$ | $1.50\times10^{5}\,\mathrm J$ | $-1.50\times10^{5}\,\mathrm J$
? d | The heat supplied is | $1.50\times10^{5}\,\mathrm J$ | $5.99\times10^{4}\,\mathrm J$ | $1.07\times10^{5}\,\mathrm J$ | $2.10\times10^{5}\,\mathrm J$
= $C_V=R/(\gamma-1)=8.314/0.4=20.8$, $C_p=29.1\,\mathrm{J\,mol^{-1}\,K^{-1}}$; $\Delta T=6.0\,\mathrm K$. $\Delta U=nC_V\Delta T=1200\times20.8\times6.0=1.50\times10^5\,\mathrm J$ (any path for an ideal gas). $Q=nC_p\Delta T=2.10\times10^5\,\mathrm J$.

## 13

C1 a | Yes | No
C2 a | Method A | Method B | both equally | neither
C3 c | $0.4\,\mathrm{kPa}$ | $2\,\mathrm{kPa}$ | $0.2\,\mathrm{kPa}$ | $200\,\mathrm{kPa}$
C4 b | Yes | No
C5 a | Yes | No
C6 b | Yes | No
C7 b | $4.99\times10^{3}\,\mathrm J$ | $2.74\times10^{3}\,\mathrm J$ | $1.19\times10^{3}\,\mathrm J$ | $7.48\times10^{3}\,\mathrm J$
C8 c | $2.49\times10^{3}\,\mathrm J$ | $7.48\times10^{3}\,\mathrm J$ | $4.99\times10^{3}\,\mathrm J$ | $2.74\times10^{3}\,\mathrm J$
C9 d | the reversible one; the extra raises $U$ | both need the same work | the sudden one; the extra raises $U$ for good | the sudden one; the extra leaves as heat

P1
? b | A quasistatic process passes through | a few chosen states | a continuous sequence of equilibrium states | non-equilibrium states only | states that cannot be drawn
? c | (a) A quasistatic compression is made by | dropping a large weight at once | letting the gas rush into a vacuum | adding grains of sand one at a time | stirring the gas with a paddle
? a | (b) A quasistatic heating from $300\,\mathrm K$ to $350\,\mathrm K$ uses | a series of reservoirs, each $dT$ hotter | one reservoir at $350\,\mathrm K$ | a flame under the body | one reservoir at $400\,\mathrm K$
= A **quasistatic process** is so slow that the system passes through a continuous sequence of equilibrium states. Features: infinitely slow, with infinitesimal driving differences; equilibrium at every stage; a continuous curve on the $p$–$V$ diagram with $W_{\rm by}=\int p\,dV$; an idealization. (a) Add fine grains of sand to the piston one at a time. (b) Touch the body to a series of reservoirs from $300\,\mathrm K$ to $350\,\mathrm K$, each only $dT$ hotter than the last.

P2
? d | An essential condition for reversibility is | the process must be quick | heat must flow across a finite $\Delta T$ | friction must be present | no dissipation, such as friction
? a | (a) Frictionless piston, sand added one grain at a time | reversible | irreversible
? b | (b) A gas rushes into an evacuated chamber | reversible | irreversible
? b | (c) Water is stirred by a paddle | reversible | irreversible
? b | (d) A block slides to rest on a rough floor | reversible | irreversible
= Reversible: can be undone by an infinitesimal change, restoring system and surroundings; irreversible: leaves a change in the surroundings. Conditions: quasistatic; no dissipation; heat only across an infinitesimal $\Delta T$; no free expansion or mixing. (a) Reversible (quasistatic, frictionless). (b) Irreversible (free expansion through non-equilibrium states). (c) Irreversible (work dissipated into heat). (d) Irreversible (friction).

## 14

C1 a | diathermic walls with a reservoir, and a slow change | insulated walls and a quick change | rigid walls and a closed valve | a heavy piston and a quick change
C2 b | $37.5\,\mathrm{kPa\,L^{-1}}$ | $-37.5\,\mathrm{kPa\,L^{-1}}$ | $-600\,\mathrm{kPa\,L^{-1}}$ | $-26.7\,\mathrm{kPa\,L^{-1}}$
C3 b | $225\,\mathrm{kPa}$ | $100\,\mathrm{kPa}$ | $150\,\mathrm{kPa}$ | $66.7\,\mathrm{kPa}$
C4 d | $-37.5\,\mathrm{kPa\,L^{-1}}$ | $-25.0\,\mathrm{kPa\,L^{-1}}$ | $-11.1\,\mathrm{kPa\,L^{-1}}$ | $-16.7\,\mathrm{kPa\,L^{-1}}$
C5 b | the heat is larger | they are equal | the work is larger | the heat is zero
C6 a | $4.80\times10^{3}\,\mathrm J$ | $2.08\times10^{3}\,\mathrm J$ | $4.37\times10^{3}\,\mathrm J$ | $1.44\times10^{4}\,\mathrm J$
C7 b | $0\,\mathrm J$ | $4.80\times10^{3}\,\mathrm J$ | $-4.80\times10^{3}\,\mathrm J$ | $4.37\times10^{3}\,\mathrm J$
C8 c | $4.80\times10^{3}\,\mathrm J$ | $-4.80\times10^{3}\,\mathrm J$ | zero | $4.37\times10^{3}\,\mathrm J$
C9 b | $1.37\times10^{3}\,\mathrm J$ | $-1.37\times10^{3}\,\mathrm J$ | $-123\,\mathrm J$ | $-596\,\mathrm J$
C10 a | $1.37\,\mathrm{kJ}$ on it; $1.37\,\mathrm{kJ}$ of heat leaves | $1.37\,\mathrm{kJ}$ on it; no heat leaves | none on it; $1.37\,\mathrm{kJ}$ of heat enters | $2.74\,\mathrm{kJ}$ on it; $1.37\,\mathrm{kJ}$ of heat leaves

P1
? c | How is an isothermal process carried out? | quickly, in an insulated cylinder | in a rigid sealed tank | slowly, with diathermic walls in contact with a reservoir | by dropping a weight on the piston
? a | Why is $\Delta U=0$ for an ideal gas? | $U$ depends only on $T$, which is fixed | no heat enters the gas | no work is done | the volume is fixed
? b | Of two isotherms, the one at the higher temperature is | the one nearer the axes | the one farther from the axes | the steeper one everywhere | either one: they cannot be compared
= Keep the gas in a cylinder with diathermic walls in contact with a large reservoir and make the change slowly, so heat flows to keep $T$ fixed. Along it $pV=nRT=$ constant ($p_1V_1=p_2V_2$). $U$ of an ideal gas depends only on $T$, so $\Delta U=0$ and $\Delta Q=W_{\rm by}$. Isotherms are rectangular hyperbolas; the higher-temperature one lies farther from the axes.

P2
? d | In terms of pressures the work is | $nRT\ln(p_2/p_1)$ | $nRT(p_1-p_2)$ | $nR\ln(p_1/p_2)$ | $nRT\ln(p_1/p_2)$
? b | The work for $2.0\,\mathrm{mol}$ at $310\,\mathrm K$, $3.0\to1.0\,\mathrm{atm}$ | $2.83\,\mathrm{kJ}$ | $5.66\,\mathrm{kJ}$ | $-5.66\,\mathrm{kJ}$ | $15.5\,\mathrm{kJ}$
= $W_{\rm by}=\int_{V_1}^{V_2}(nRT/V)\,dV=nRT\ln(V_2/V_1)$; with $p_1V_1=p_2V_2$, $W_{\rm by}=nRT\ln(p_1/p_2)$. $W=2.0\times8.314\times310\times\ln3=5.66\times10^3\,\mathrm J$.

P3
? a | $\Delta Q$ equals | $nRT\ln(V_2/V_1)$ | $nC_V(T_2-T_1)$ | $nRT(V_2-V_1)$ | zero
? c | Where does the heat go? | into raising $U$ | into raising $T$ | all into work done by the gas | it leaves again at once as heat
= $\Delta U=0$, so $\Delta Q=W_{\rm by}=nRT\ln(V_2/V_1)$. All the heat absorbed is turned into work done by the gas on its surroundings (in a compression, all the work done on the gas leaves as heat).

P4
? b | Work done by $1\,\mathrm{mol}$ at $57\,^\circ\mathrm C$, volume $\times5$ | $0.76\,\mathrm{kJ}$ | $4.42\,\mathrm{kJ}$ | $1.92\,\mathrm{kJ}$ | $13.7\,\mathrm{kJ}$
? a | The heat absorbed is | $4.42\,\mathrm{kJ}$ | zero | $-4.42\,\mathrm{kJ}$ | $8.84\,\mathrm{kJ}$
? c | Work done on $3.0\,\mathrm{mol}$ at $15\,^\circ\mathrm C$, $9.0\to3.0\,\mathrm L$ | $0.41\,\mathrm{kJ}$ | $2.63\,\mathrm{kJ}$ | $7.89\,\mathrm{kJ}$ | $-7.89\,\mathrm{kJ}$
= $T=330\,\mathrm K$: $W_{\rm by}=8.314\times330\times\ln5=4.42\times10^3\,\mathrm J$, and $\Delta Q=W_{\rm by}=4.42\,\mathrm{kJ}$. Compression at $288\,\mathrm K$: $W_{\rm on}=nRT\ln(V_1/V_2)=3.0\times8.314\times288\times\ln3=7.89\times10^3\,\mathrm J$.

P5
? d | The slope at $2.0\,\mathrm L$ is | $-50\,\mathrm{kPa\,L^{-1}}$ | $-200\,\mathrm{kPa\,L^{-1}}$ | $-400\,\mathrm{kPa\,L^{-1}}$ | $-100\,\mathrm{kPa\,L^{-1}}$
? a | The slope at $4.0\,\mathrm L$ is | $-25\,\mathrm{kPa\,L^{-1}}$ | $-50\,\mathrm{kPa\,L^{-1}}$ | $-100\,\mathrm{kPa\,L^{-1}}$ | $-12.5\,\mathrm{kPa\,L^{-1}}$
? c | Against which pair is the isotherm a straight line? | $p$ against $V$ | $V$ against $T$ | $p$ against $1/V$ | $p$ against $V^2$
= Slope $(\partial p/\partial V)_T=-p/V$. At $2.0\,\mathrm L$: $-200/2.0=-100\,\mathrm{kPa\,L^{-1}}$. At $4.0\,\mathrm L$, $p=400/4.0=100\,\mathrm{kPa}$ and the slope is $-25\,\mathrm{kPa\,L^{-1}}$. The slope changes, so the isotherm is not a straight line. It is straight when $p$ is plotted against $1/V$ (or $pV$ against $p$).

## 15

C1 a | adiathermal yes; reversible no | adiathermal no; reversible yes | both yes | both no
C2 c | $p\,dV$ | $C_V\,dT$ | zero | $-p\,dV$
C3 b | a hotter isotherm | a colder isotherm | the same isotherm
C4 c | $900\,\mathrm K$ | $1397\,\mathrm K$ | $466\,\mathrm K$ | $193\,\mathrm K$
C5 b | $3.0\,\mathrm{atm}$ | $4.66\,\mathrm{atm}$ | $1.55\,\mathrm{atm}$ | $0.21\,\mathrm{atm}$
C6 d | isothermal gives $4.66\,\mathrm{atm}$; the two are equal | isothermal gives $9.0\,\mathrm{atm}$; the adiabatic rise is less | isothermal gives $1.0\,\mathrm{atm}$; the adiabatic rise is less | isothermal gives $3.0\,\mathrm{atm}$; the adiabatic rise is more
C7 a | $219\,\mathrm K$ | $100\,\mathrm K$ | $411\,\mathrm K$ | $300\,\mathrm K$
C8 b | the gas is kept at constant temperature | the release is so quick that almost no heat flows | the cylinder sits in a reservoir | the gas does no work as it leaves
C9 a | $111\,\mathrm{kPa}$ | $160\,\mathrm{kPa}$ | $1444\,\mathrm{kPa}$ | $277\,\mathrm{kPa}$
C10 c | $147\,\mathrm J$ | $920\,\mathrm J$ | $368\,\mathrm J$ | $59\,\mathrm J$
C11 a | $88.5\,\mathrm K$ | $221\,\mathrm K$ | $35.4\,\mathrm K$ | $0.885\,\mathrm K$
C12 b | $600\,\mathrm K$ | $476\,\mathrm K$ | $397\,\mathrm K$ | $189\,\mathrm K$
C13 c | $1.46\times10^{3}\,\mathrm J$ | $3.66\times10^{3}\,\mathrm J$ | $2.20\times10^{3}\,\mathrm J$ | $5.94\times10^{3}\,\mathrm J$
C14 b | $2.20\,\mathrm{kJ}$; net $0$ | $2.74\,\mathrm{kJ}$; net $0.54\,\mathrm{kJ}$ | $1.73\,\mathrm{kJ}$; net $-0.47\,\mathrm{kJ}$ | $4.94\,\mathrm{kJ}$; net $4.94\,\mathrm{kJ}$

P1
? b | An adiabatic process differs from an adiathermal one in that it is also | quick | reversible (quasistatic, no dissipation) | at constant temperature | at constant volume
? a | The first step of the derivation is | $nC_V\,dT=-p\,dV$ | $nC_p\,dT=-p\,dV$ | $p\,dV+V\,dp=0$ | $nC_V\,dT=p\,dV$
? d | The three adiabatic equations are | $pV$, $TV$, $pT$ constant | $pV^\gamma$, $TV^\gamma$, $p^\gamma T$ constant | $pV^{\gamma-1}$, $TV^\gamma$, $pT^\gamma$ constant | $pV^\gamma$, $TV^{\gamma-1}$, $p^{1-\gamma}T^\gamma$ constant
= **Adiathermal**: no heat flows ($\text{đ}Q=0$), at any rate. **Adiabatic**: adiathermal and reversible. Derivation: $dU=-p\,dV$ and $dU=nC_V\,dT$ give $nC_V\,dT=-p\,dV$; with $p=nRT/V$, $dT/T=-(\gamma-1)\,dV/V$; integrating, $TV^{\gamma-1}=$ const. Put $T=pV/nR$: $pV^\gamma=$ const. Put $V=nRT/p$: $p^{1-\gamma}T^\gamma=$ const. Sketch: the adiabat is steeper than the isotherms and crosses from hotter to colder ones as it falls.

P2
? c | The isothermal and adiabatic equations are | $pV^\gamma$ and $pV$ constant | $p/T$ and $V/T$ constant | $pV$ and $pV^\gamma$ constant | $pV$ and $TV$ constant
? b | The final temperature of the monatomic gas is | $150\,\mathrm K$ | $227\,\mathrm K$ | $189\,\mathrm K$ | $246\,\mathrm K$
= Isothermal: $pV=$ constant. Adiabatic: $pV^\gamma=$ constant. $T_2=T_1(p_2/p_1)^{(\gamma-1)/\gamma}=300\times(0.5)^{0.4}=227\,\mathrm K$ ($\gamma=\tfrac53$, so $(\gamma-1)/\gamma=0.4$).

P3
? a | The two expressions are | $\dfrac{p_1V_1-p_2V_2}{\gamma-1}$ and $\dfrac{nR(T_1-T_2)}{\gamma-1}$ | $p(V_2-V_1)$ and $nR(T_2-T_1)$ | $nRT\ln\dfrac{V_2}{V_1}$ and $nRT\ln\dfrac{p_1}{p_2}$ | $\dfrac{p_1V_1-p_2V_2}{\gamma}$ and $\dfrac{nR(T_1-T_2)}{\gamma}$
? c | Work by $0.50\,\mathrm{mol}$ of diatomic gas, $400\to320\,\mathrm K$ | $333\,\mathrm J$ | $499\,\mathrm J$ | $831\,\mathrm J$ | $1164\,\mathrm J$
= With $p=KV^{-\gamma}$, $W_{\rm by}=\int KV^{-\gamma}dV=(p_1V_1-p_2V_2)/(\gamma-1)$; with $pV=nRT$, $W_{\rm by}=nR(T_1-T_2)/(\gamma-1)$. Check: $W_{\rm by}=-\Delta U=nC_V(T_1-T_2)$. Diatomic $C_V=\tfrac52R$: $W=0.50\times\tfrac52\times8.314\times80=831\,\mathrm J$.

P4
? c | The final temperature is | $51\,\mathrm K$ | $475\,\mathrm K$ | $571\,\mathrm K$ | $1500\,\mathrm K$
? a | The rise in temperature is | $271\,\mathrm K$ | $175\,\mathrm K$ | $544\,\mathrm K$ | $1200\,\mathrm K$
? b | The final pressure is | $5.0\,\mathrm{atm}$ | $9.52\,\mathrm{atm}$ | $1.90\,\mathrm{atm}$ | $7.0\,\mathrm{atm}$
= $T_2=T_1(V_1/V_2)^{\gamma-1}=300\times5^{0.4}=571\,\mathrm K$ (about $298\,^\circ\mathrm C$); rise $271\,\mathrm K$. $p_2=p_1(V_1/V_2)^\gamma=1.0\times5^{1.4}=9.52\,\mathrm{atm}$.

P5
? c | The temperature after the adiabatic step is | $300\,\mathrm K$ | $900\,\mathrm K$ | $466\,\mathrm K$ | $411\,\mathrm K$
? a | The work done on the gas in the adiabatic step is | $3.44\,\mathrm{kJ}$ | $4.25\,\mathrm{kJ}$ | $1.38\,\mathrm{kJ}$ | $4.82\,\mathrm{kJ}$
? d | The net work done by the gas is | $7.70\,\mathrm{kJ}$ | $-0.81\,\mathrm{kJ}$ | $4.25\,\mathrm{kJ}$ | $0.81\,\mathrm{kJ}$
= $T_2=300\times3^{0.4}=466\,\mathrm K$. Adiabatic work on the gas $=C_V(T_2-T_1)=20.8\times166=3.44\times10^3\,\mathrm J$. Isothermal work by the gas $=RT_2\ln3=8.314\times466\times1.099=4.25\times10^3\,\mathrm J$. Net work by the gas $=4.25-3.44=0.81\,\mathrm{kJ}$.

P6
? a | (a) Isothermal | $416\,\mathrm J$ | $600\,\mathrm J$ | $363\,\mathrm J$ | $1200\,\mathrm J$
? b | (b) Adiabatic | $416\,\mathrm J$ | $363\,\mathrm J$ | $600\,\mathrm J$ | $1500\,\mathrm J$
? c | (d) Isobaric | $416\,\mathrm J$ | $363\,\mathrm J$ | $600\,\mathrm J$ | $300\,\mathrm J$
? d | In order of size | adiabatic > isothermal > isobaric | isothermal > isobaric > adiabatic | all three are equal | isobaric > isothermal > adiabatic
= (a) $nRT\ln(V_2/V_1)=p_1V_1\ln2=600\times0.693=416\,\mathrm J$. (b) $(p_1V_1-p_2V_2)/(\gamma-1)$ with $p_2V_2=600\times2^{-0.4}=455\,\mathrm J$: $(600-455)/0.4=363\,\mathrm J$. (c) Isochoric: $0$. (d) $p_1(V_2-V_1)=p_1V_1=600\,\mathrm J$. Order: isobaric > isothermal > adiabatic.

## 16

C1 b | positive | negative | zero | infinite
C2 a | $-40\,\mathrm{kPa\,L^{-1}}$ | $-360\,\mathrm{kPa\,L^{-1}}$ | $-56\,\mathrm{kPa\,L^{-1}}$ | $40\,\mathrm{kPa\,L^{-1}}$
C3 b | $-40\,\mathrm{kPa\,L^{-1}}$ | $-56\,\mathrm{kPa\,L^{-1}}$ | $-28.6\,\mathrm{kPa\,L^{-1}}$ | $-360\,\mathrm{kPa\,L^{-1}}$
C4 c | the isotherm, by $1.4$ | the adiabat, by $0.4$ | the adiabat, by $1.4$ | both are equally steep
C5 d | because $E$ is a negative quantity | because $p$ is below $1\,\mathrm{atm}$ | because $V$ rises as $p$ rises | to make $E$ positive, since $V$ falls as $p$ rises
C6 b | with no heat flow | at constant temperature | at constant volume | at constant pressure
C7 a | with no heat flow | at constant temperature | at constant volume | at constant pressure
C8 c | $2.1\times10^{5}\,\mathrm{Pa}$ | $1.07\times10^{5}\,\mathrm{Pa}$ | $1.5\times10^{5}\,\mathrm{Pa}$ | $0.6\times10^{5}\,\mathrm{Pa}$
C9 b | $1.5\times10^{5}\,\mathrm{Pa}$ | $2.1\times10^{5}\,\mathrm{Pa}$ | $1.07\times10^{5}\,\mathrm{Pa}$ | $3.6\times10^{5}\,\mathrm{Pa}$

P1
? b | The slope of the adiabat is | $1/\gamma$ times the isotherm's | $\gamma$ times the isotherm's | equal to the isotherm's | $\gamma-1$ times the isotherm's
? a | The physical reason the adiabat is steeper: | in an adiabatic expansion $T$ also falls | in an adiabatic expansion heat enters | the isotherm does no work | $\gamma$ is less than 1
? c | The isotherm slope at $150\,\mathrm{kPa}$, $4.0\,\mathrm L$ is | $-600\,\mathrm{kPa\,L^{-1}}$ | $-62.5\,\mathrm{kPa\,L^{-1}}$ | $-37.5\,\mathrm{kPa\,L^{-1}}$ | $-26.7\,\mathrm{kPa\,L^{-1}}$
? d | The adiabat slope for a monatomic gas is | $-37.5\,\mathrm{kPa\,L^{-1}}$ | $-52.5\,\mathrm{kPa\,L^{-1}}$ | $-22.5\,\mathrm{kPa\,L^{-1}}$ | $-62.5\,\mathrm{kPa\,L^{-1}}$
= Isotherm $pV=$ const gives $(\partial p/\partial V)_T=-p/V$; adiabat $pV^\gamma=$ const gives $(\partial p/\partial V)_{\rm ad}=-\gamma p/V$; dividing, the adiabat slope is $\gamma$ times the isotherm slope, and $\gamma>1$. Reason: in an adiabatic expansion the gas does work from its internal energy, so $T$ falls as well as $V$ rising, and $p=nRT/V$ falls faster. Isotherm: $-150/4.0=-37.5\,\mathrm{kPa\,L^{-1}}$; adiabat ($\gamma=\tfrac53$): $-62.5\,\mathrm{kPa\,L^{-1}}$.

P2
? a | For a perfect gas, $E_T$ equals | $p$ | $\gamma p$ | $p/\gamma$ | $pV$
? c | $E_T$ of oxygen at $2.0\,\mathrm{atm}$ | $1.01\times10^{5}\,\mathrm{Pa}$ | $2.84\times10^{5}\,\mathrm{Pa}$ | $2.03\times10^{5}\,\mathrm{Pa}$ | $1.45\times10^{5}\,\mathrm{Pa}$
? b | $E_{\rm ad}$ of oxygen at $2.0\,\mathrm{atm}$ | $2.03\times10^{5}\,\mathrm{Pa}$ | $2.84\times10^{5}\,\mathrm{Pa}$ | $1.45\times10^{5}\,\mathrm{Pa}$ | $4.05\times10^{5}\,\mathrm{Pa}$
= $E_T=-V(\partial p/\partial V)_T$ (at constant temperature) and $E_{\rm ad}=-V(\partial p/\partial V)_{\rm ad}$ (no heat flow). With the slopes $-p/V$ and $-\gamma p/V$: $E_T=p$ and $E_{\rm ad}=\gamma p=\gamma E_T$. Oxygen at $2.0\,\mathrm{atm}$: $E_T=2.03\times10^5\,\mathrm{Pa}$, $E_{\rm ad}=1.40\times2.03\times10^5=2.84\times10^5\,\mathrm{Pa}$.
