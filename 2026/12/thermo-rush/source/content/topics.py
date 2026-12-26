r"""Topics (units), theory cards and one-answer recall concepts.

card(unit, title, figure, body, key line, [concept ids it teaches])
q(id, symbol, question, [accepted answers], [wrong options], clue, definition, bank links,
  d=shown answer, k=concept name, n=[min,max] numeric range, f=figure beside the question)
Lessons take concepts in order (about 6 per lesson), so cards and concepts are grouped to match.
"""
UNITS = [
    {'k': 'a', 'n': 'Ideal gas and big numbers', 'g': 'Explain why huge numbers give steady averages, and state, build and criticise pV = NkT.', 'nuc': ['½V', 'pV', '10²³', 'Σ'],
     'fact': 'About 10²³ random impacts add up to one steady pressure.',
     'glyph': '<rect x="8" y="10" width="44" height="40" rx="4"/><circle class="f" cx="19" cy="22" r="3.4"/><circle class="f" cx="38" cy="19" r="3.4"/><circle class="f" cx="28" cy="33" r="3.4"/><circle class="f" cx="43" cy="38" r="3.4"/><circle class="f" cx="17" cy="42" r="3.4"/>'},
    {'k': 'b', 'n': 'Heat and heat capacity', 'g': 'Define heat as energy in transit and work with C, c, molar C, Cᵥ and Cₚ.', 'nuc': ['Q', 'mcΔT', 'Cₚ', 'Σ'],
     'fact': 'A body never contains heat. It contains internal energy.',
     'glyph': '<path d="M30 8c4 10 15 14 15 27a15 14 0 01-30 0c0-8 5-11 8-17 1 5 4 6 6 7 0-6-2-11 1-17z"/><path d="M30 34c3 4 6 5 6 9a6 6 0 01-12 0c0-4 4-5 6-9z"/>'},
    {'k': 'c', 'n': 'Equilibrium and the zeroth law', 'g': 'Explain thermalization, find final temperatures and say why thermometers work.', 'nuc': ['0ᵗʰ', 'CΔT', 'Σ'],
     'fact': 'The zeroth law in two words: thermometers work.',
     'glyph': '<path d="M25 34V13a5 5 0 0110 0v21a10 10 0 11-10 0z"/><path d="M30 20v18"/><circle class="f" cx="30" cy="43" r="5"/><path d="M41 15h6M41 23h6M41 31h6"/>'},
    {'k': 'd', 'n': 'States and differentials', 'g': 'Tell functions of state from path quantities, and exact from inexact differentials.', 'nuc': ['ΔU', '∮', 'Σ'],
     'fact': 'Height gained is a function of state. Distance walked is not.',
     'glyph': '<path d="M12 48V12M12 48h38"/><path d="M12 48L42 18"/><path d="M12 48h30V18" stroke-dasharray="4 5"/><circle class="f" cx="12" cy="48" r="3.5"/><circle class="f" cx="42" cy="18" r="3.5"/>'},
    {'k': 'e', 'n': 'First law and work', 'g': 'State the first law with its signs, derive −p dV and tell the story from caloric to Joule.', 'nuc': ['ΔU', '−pdV', '4.2', 'Σ'],
     'fact': 'About 4.2 J of work warms 1 g of water by 1 °C, however the work is done.',
     'glyph': '<path d="M48 16H12v28h36"/><path d="M32 18v24"/><path d="M32 30h20M46 24l-7 6 7 6"/><circle class="f" cx="20" cy="25" r="2.6"/><circle class="f" cx="25" cy="35" r="2.6"/>'},
    {'k': 'f', 'n': 'Heat capacities and γ', 'g': 'Derive the heat capacities from the first law and get 3R/2, 5R/2 and 5/3.', 'nuc': ['U(T)', 'γ', 'Σ'],
     'fact': 'Holding the pressure costs one extra R per mole.',
     'glyph': '<rect x="8" y="32" width="12" height="16" rx="2"/><rect x="24" y="32" width="12" height="16" rx="2"/><rect x="40" y="32" width="12" height="16" rx="2"/><rect class="f" x="16" y="12" width="12" height="16" rx="2"/><rect class="f" x="32" y="12" width="12" height="16" rx="2"/>'},
    {'k': 'g', 'n': 'Isothermal and adiabatic', 'g': 'Say what makes a process reversible, and derive RT ln(V₂/V₁) and pVᵞ = constant.', 'nuc': ['slow', 'ln', 'pVᵞ', 'Σ'],
     'fact': 'At any point the adiabat is γ times steeper than the isotherm.',
     'glyph': '<path d="M12 10v40h40"/><path d="M17 14c4 18 14 24 32 26"/><path d="M22 12c3 22 9 32 25 35"/>'},
]

CARDS = []


def card(u, t, f, b, k, q):
    CARDS.append({'id': f'{u}{sum(c["u"] == u for c in CARDS) + 1}', 'u': u, 't': t, 'f': f, 'b': b, 'k': k, 'q': q})


CONCEPTS = []


def q(i, s, text, a, o, h, x, e, **kw):
    d = {'id': i, 't': i[0], 's': s, 'q': text, 'a': a, 'o': o, 'h': h, 'x': x, 'e': e}
    d.update(kw)
    CONCEPTS.append(d)


# ───────────────────────── a ─────────────────────────
card('a', 'Rain on a roof', 'rain',
     r"One raindrop on a tiny roof is a random blip. On a huge roof the drops blur into a steady push: the average force grows with the area, but the fluctuations grow more slowly. A gas does the same with about $10^{23}$ molecules, so its pressure looks perfectly steady.",
     r"**Thermodynamic limit:** as $N\to\infty$, fluctuations ÷ average $\approx1/\sqrt N\to0$", ['a1', 'a2', 'a3'])
q('a1', 'N→∞', r"The limit of a very large system, where fluctuations become negligible, is called the ___ limit.", ['thermodynamic', 'thermodynamical'], ['classical', 'quantum', 'elastic'],
  'It is what lets us treat pressure and temperature as steady numbers.',
  r"In the thermodynamic limit ($N\to\infty$) the fluctuations of quantities such as pressure are negligible compared with their averages, so bulk variables are steady and well defined.", 'S1, P1, E1', k='Limit of large N')
q('a2', 'F/A', r"As the roof gets bigger, the average force of the rain grows. Which quantity keeps the same average?", ['pressure', 'p', 'force per area', 'force/area'], ['impulse', 'momentum', 'energy'],
  'Divide the force by the area.',
  r"Average force grows in proportion to the area, so force ÷ area, the pressure, keeps the same average. Only its fluctuations die away as the roof grows.", 'S1', f='rainq', k='Same average')
q('a3', '10⁸', r"A 3 GHz computer counting $2\times10^{25}$ molecules needs about $2\times10^{n}$ years. What is $n$?", ['8'], ['5', '11', '15'],
  'It takes 6.7 × 10¹⁵ s, and a year is about 3 × 10⁷ s.',
  r"$2\times10^{25}\div(3\times10^{9})=6.7\times10^{15}$ s $\approx2\times10^{8}$ years, only to count the molecules in 1 kg of nitrogen. That is why we use averages.", 'P1', n=[8, 8], k='Power of ten for counting')
card('a', 'What halves and what does not', 'halves',
     r"Cut a box of gas in two with an imaginary plane. Each half has half the volume and half the energy, but the pressure and temperature are unchanged. Nothing real happened at the plane.",
     r"**Extensive** (scale with size): $V,\ U$. **Intensive** (do not): $p,\ T$", ['a4', 'a5', 'a6'])
q('a4', 'V,U', r"Variables that are proportional to the size of the system, such as $V$ and $U$, are called ___.", ['extensive'], ['intensive', 'exact', 'conjugate'],
  'They extend with the system.',
  r"Extensive variables scale with the size of the system: volume $V$, internal energy $U$, number of molecules $N$. Halve the system and they halve.", 'S2, S3')
q('a5', 'p,T', r"Variables that do not depend on the size of the system, such as $p$ and $T$, are called ___.", ['intensive'], ['extensive', 'inexact', 'isothermal'],
  'The opposite of the ones that halve.',
  r"Intensive variables are independent of the size of the system: pressure $p$, temperature $T$, density. Half of the gas has the same $p$ and $T$ as the whole.", 'S2, S3')
q('a6', '½', r"The gas is cut in two by an imaginary plane. For one half, how many of $V$, $U$, $p$, $T$ change?", ['2', 'two'], ['1', '3', '4'],
  'Sort the four into the ones that scale with size and the ones that do not.',
  r"Two change: $V\to V/2$ and $U\to U/2$ (extensive). $p$ and $T$ stay the same (intensive). Check: $\frac{(N/2)k_BT}{V/2}=p$.", 'S2, S3', n=[2, 2], f='halvesq', k='How many change')
card('a', 'Three laws, one equation', 'gaslaws',
     r"Each law keeps one thing fixed. Boyle fixes $T$, Charles fixes $p$, Gay-Lussac fixes $V$. Change $T$ at constant $p$, then $V$ at constant $T$, and the three laws join into one: $pV/T$ is constant.",
     r"$pV\propto T\ \Rightarrow\ pV=Nk_BT=nRT$", ['a7', 'a8', 'a9', 'a10'])
q('a7', 'pV', r"$p\propto1/V$ at constant temperature. Whose law is it?", ['Boyle', 'Robert Boyle', "Boyle's law"], ['Charles', 'Gay-Lussac', 'Avogadro'],
  'Squeeze a syringe slowly. He published it in 1662.',
  r"Boyle’s law: for a fixed amount of gas at constant temperature, $p\propto1/V$, so $pV$ is constant.", 'S5, E1')
q('a8', 'V/T', r"$V\propto T$ at constant pressure. Whose law is it?", ['Charles', 'Jacques Charles', "Charles' law"], ['Boyle', 'Gay-Lussac', 'Dalton'],
  'He flew hydrogen balloons in the 1780s.',
  r"Charles’ law: at constant pressure the volume of a gas is proportional to its absolute temperature, $V\propto T$ (in kelvin).", 'S5, E1')
q('a9', 'p/T', r"$p\propto T$ at constant volume. Whose law is it?", ['Gay-Lussac', 'Lussac', 'Amontons', "Gay-Lussac's law"], ['Boyle', 'Charles', 'Hooke'],
  'A double-barrelled French name.',
  r"Gay-Lussac’s law: at constant volume the pressure of a gas is proportional to its absolute temperature, $p\propto T$. A sealed can in a fire bursts for this reason.", 'S5, E1')
q('a10', 'k', r"In $pV=N\,\_\_\,T$, whose constant fills the gap?", ['Boltzmann', 'Boltzmann constant', 'kB', 'k', "Boltzmann's constant"], ['Avogadro', 'Planck', 'Faraday'],
  'With moles you would use R. With molecules you use his constant.',
  r"$pV=Nk_BT$ for $N$ molecules, with the Boltzmann constant $k_B=1.38\times10^{-23}\ \mathrm{J\,K^{-1}}$. For $n$ moles $pV=nRT$, where $R=N_Ak_B$.", 'S4, E1', k='Constant in pV = NkT')
card('a', 'What “ideal” assumes', None,
     r"The ideal gas is a model. It makes two assumptions that no real gas obeys exactly: the molecules do not act on each other, and they take up no room. Both are nearly true when molecules are far apart.",
     r"(i) no intermolecular **forces**  (ii) **point-like** molecules, zero size", ['a11', 'a12'])
q('a11', 'F=0', r"An ideal gas has no intermolecular ___.", ['forces', 'force', 'interactions', 'attraction', 'attractions'], ['collisions', 'motion', 'distances'],
  'No pushing or pulling between molecules.',
  r"First assumption of the ideal gas: molecules exert no forces on one another, so all the energy is kinetic. Attraction is what makes a real gas liquefy.", 'S4, S6, P3, E1')
q('a12', '•', r"In the ideal gas model each molecule is treated as a ___ with zero size.", ['point', 'point particle', 'point mass', 'dot'], ['sphere', 'wave', 'cube'],
  'In geometry it has position but no size.',
  r"Second assumption: the molecules are point-like, so their own volume is negligible. It fails in a dense gas, where molecules fill a noticeable part of the container.", 'S4, S6, P3, E1')
card('a', 'Where the model breaks', 'idealfail',
     r"Go far enough in any direction and an assumption fails. Squeeze: size and forces matter. Cool: attraction liquefies the gas. Heat enormously: speeds approach $c$. Very cold and dense: the matter waves overlap.",
     r"Fails for **relativistic, dense, cold** and **quantum** gases", ['a13'])
q('a13', 'ρ', r"The ideal gas model fails for relativistic, cold, quantum and ___ gases.", ['dense', 'high density', 'high pressure', 'compressed'], ['dilute', 'light', 'monatomic'],
  'Molecular size matters when they are packed together.',
  r"In a dense (high-pressure) gas the size of the molecules and the forces between them matter. Van der Waals’ equation corrects for both: $(p+a/V_m^2)(V_m-b)=RT$.", 'S4, P3, E1')
card('a', 'Three ways to study heat', 'approaches',
     r"Thermodynamics uses only bulk quantities and never asks what matter is made of. Kinetic theory follows moving molecules in a gas. Statistical mechanics counts the microscopic states of any system.",
     r"Thermodynamics takes $pV=Nk_BT$ from experiment. The other two derive it.", ['a14', 'a15', 'a16'])
q('a14', 'pVT', r"Which approach uses only bulk quantities and never asks what matter is made of?", ['thermodynamics', 'classical thermodynamics'], ['kinetic theory', 'statistical mechanics', 'quantum theory'],
  'It was built before atoms were accepted.',
  r"Classical thermodynamics links macroscopic quantities ($p$, $V$, $T$, $U$) through general laws. It is very general but cannot calculate, say, a heat capacity from first principles.", 'P2', k='Bulk quantities only')
q('a15', '½mv²', r"The approach that explains a gas by the motion of its molecules is called ___ theory.", ['kinetic'], ['caloric', 'quantum', 'field'],
  'The same word describes energy of motion.',
  r"Kinetic theory uses the probability distribution of molecular speeds to derive the pressure, diffusion, viscosity and thermal conductivity of a gas.", 'P2')
q('a16', 'Ω', r"The approach that starts from microscopic states is called ___ mechanics.", ['statistical'], ['classical', 'fluid', 'celestial'],
  'It works with averages and probabilities.',
  r"Statistical mechanics starts from the microstates of a system and uses statistics to derive its bulk properties. It works for gases, solids, magnets and radiation.", 'P1, P2')

# ───────────────────────── b ─────────────────────────
card('b', 'Heat is energy on the move', 'hands',
     r"Heat flows from hot to cold because of a temperature difference. Once it has arrived it is just part of the internal energy. Proof: warm your hands by a fire or by rubbing them, and the warm hands are the same. A heater of power $P$ supplies $Q=Pt$.",
     r"**Heat = thermal energy in transit.** A body contains internal energy, not heat.", ['b1', 'b2', 'b3', 'b4', 'b5'])
q('b1', 'Q', r"Heat is thermal energy in ___.", ['transit', 'transfer', 'transition', 'motion'], ['storage', 'equilibrium', 'vacuum'],
  'A passenger between two airports is in the same condition.',
  r"Heat is thermal energy in transit: energy transferred from a hotter body to a colder one because of the temperature difference. Unit: joule.", 'S7, E2')
q('b2', '→', r"By itself, heat flows from the hotter body to the ___ one.", ['colder', 'cooler', 'cold', 'cool'], ['larger', 'denser', 'heavier'],
  'Think of tea left on a table.',
  r"Heat flows spontaneously from hot to cold and never the other way by itself. This gives thermal processes a direction.", 'S7, E2, E3')
q('b3', 'U', r"A hot body does not contain heat. It contains ___ energy.", ['internal'], ['latent', 'elastic', 'nuclear'],
  'Its symbol is U.',
  r"Energy that has entered a body is part of its internal energy $U$. Nothing marks it as having arrived as heat or as work, so we cannot say that a body contains heat.", 'S7, E2, P9')
q('b4', 'W', r"Rubbing cold hands warms them without any heat being supplied. What is done on them instead?", ['work'], ['radiation', 'conduction', 'convection'],
  'Force times distance.',
  r"Rubbing does work against friction and warms the hands with $Q=0$. A fire warms them with $W=0$. The final state is the same.", 'S7, P9, E2, E4', k='Rubbing hands')
q('b5', 'Pt', r"A 1 kW heater runs for 10 minutes. How much heat does it produce, in kJ?", ['600'], ['10', '60', '6000'],
  'Watts are joules per second. Change minutes to seconds first.',
  r"$Q=Pt=10^{3}\ \mathrm{J\,s^{-1}}\times600\ \mathrm{s}=6\times10^{5}\ \mathrm J=600$ kJ. Always convert minutes to seconds.", 'S8', n=[595, 605], k='1 kW for 10 min, in kJ')
card('b', 'C, c and molar C', 'capladder',
     r"Heat capacity $C$ belongs to a whole body. Divide by its mass for the specific heat capacity $c$ of the material. Multiply $c$ by the molar mass for the molar heat capacity.",
     r"$C=\dfrac{\dbar Q}{\dd T},\qquad c=\dfrac Cm,\qquad C_m=cM$", ['b6', 'b7', 'b8', 'b9', 'b10'])
q('b6', 'J/K', r"What is the SI unit of heat capacity $C$?", ['J/K', 'JK-1', 'J K^-1', 'joule per kelvin', 'joules per kelvin', 'J K⁻¹'], ['J/kg', 'W/K', 'J/(kg K)'],
  'Heat divided by temperature rise.',
  r"$C=\dbar Q/\dd T$ is the heat needed per unit rise in temperature, so its unit is $\mathrm{J\,K^{-1}}$. Per kilogram it becomes $\mathrm{J\,K^{-1}\,kg^{-1}}$.", 'S9, E2', k='Unit of heat capacity')
q('b7', 'c', r"Heat capacity per unit mass is called ___ heat capacity.", ['specific'], ['molar', 'latent', 'total'],
  'The same word is used for any quantity taken per kilogram.',
  r"Specific heat capacity $c=C/m$, in $\mathrm{J\,K^{-1}\,kg^{-1}}$. It is a property of the material: a cup and a bucket of water have the same $c$ but different $C$.", 'S9, S10, E2')
q('b8', 'Cₘ', r"Heat capacity per mole is called ___ heat capacity.", ['molar'], ['specific', 'atomic', 'latent'],
  'Two moles need twice as much heat.',
  r"Molar heat capacity $C_m=cM$, in $\mathrm{J\,K^{-1}\,mol^{-1}}$, where $M$ is the molar mass in kg. For helium $3120\times0.004=12.48$ and $5190\times0.004=20.76$.", 'S11, E2, P4, P5')
q('b9', '4184', r"0.125 kg of water has a heat capacity of 523 $\mathrm{J\,K^{-1}}$. What is its specific heat capacity, in $\mathrm{J\,K^{-1}\,kg^{-1}}$?", ['4184', '4180', '4200'], ['65', '523', '2092'],
  'Per kilogram: divide by the mass.',
  r"$c=C/m=523/0.125=4184\ \mathrm{J\,K^{-1}\,kg^{-1}}$. Multiplying by the mass instead gives the classic wrong answer, 65.", 'S10, E2, P7', n=[4150, 4200], k='c of water')
q('b10', '75.3', r"Water: $c=4184\ \mathrm{J\,K^{-1}\,kg^{-1}}$ and $M=18$ g. What is its molar heat capacity, in $\mathrm{J\,K^{-1}\,mol^{-1}}$?", ['75.3', '75'], ['232', '4184', '753'],
  'Multiply by the molar mass in kilograms.',
  r"$C_m=cM=4184\times0.018=75.3\ \mathrm{J\,K^{-1}\,mol^{-1}}$. Use $M=0.018$ kg, not 18.", 'S11, E2', n=[75, 75.6], k='Molar C of water')
card('b', 'Why a gas has two heat capacities', 'cvcp',
     r"Fix the volume and no work is done, so all the heat raises $U$. Fix the pressure and the gas also pushes the piston out, so the heat must pay for $U$ and for work. More heat for the same rise in temperature.",
     r"$C_V=\left(\dfrac{\partial Q}{\partial T}\right)_V,\quad C_p=\left(\dfrac{\partial Q}{\partial T}\right)_p,\quad C_p>C_V$", ['b11', 'b12'])
q('b11', 'Cₚ', r"Which is larger for a gas, $C_V$ or $C_p$?", ['Cp', 'C_p', 'C at constant pressure', 'Cₚ'], ['Cᵥ', 'neither', 'both equal'],
  'In which case does the gas have to push something?',
  r"$C_p>C_V$. At constant pressure the gas expands and does work, so more heat is needed for the same rise in temperature.", 'S12, E2, E6', d='Cₚ', k='Larger heat capacity')
q('b12', 'pΔV', r"At constant pressure extra heat is needed because the expanding gas also does ___.", ['work'], ['friction', 'nothing', 'rotation'],
  'It lifts the piston.',
  r"At constant $V$ no work is done and all the heat raises $U$. At constant $p$ the gas also does work $p\,\dd V$ on its surroundings, and heat must supply that too.", 'S12, E2', k='Where the extra heat goes')
card('b', 'Three formulas for every number problem', None,
     r"Gold: divide the molar value by $M$ to get $c$, then multiply by $\rho$ or by $m$. Bath: $mc\,\Delta T$. Oil: power needed ÷ energy per ton. Convert first: minutes to seconds, grams to kilograms, TW and GJ to powers of ten.",
     r"$Q=mc\,\Delta T,\qquad C=mc,\qquad \text{rate}=\dfrac{\text{power}}{\text{energy per ton}}$", ['b13', 'b14', 'b15'])
q('b13', 'mcΔT', r"How much energy warms 150 kg of bath water by 30 K, in MJ? ($c=4184\ \mathrm{J\,K^{-1}\,kg^{-1}}$)", ['18.8', '19', '18.83'], ['0.63', '188', '4.5'],
  'Q = mcΔT. The first product, mc, is about 0.63 MJ per kelvin.',
  r"$Q=mc\,\Delta T=150\times4184\times30=1.88\times10^{7}$ J, about 19 MJ or 5.2 kWh.", 'P7', n=[18.5, 19.2], k='Energy for a bath, MJ')
q('b14', '310', r"The world uses 13 TW. One ton of oil gives 42 GJ. How many tons would be burned each second?", ['310'], ['3.2', '31', '546'],
  '13 × 10¹² divided by 42 × 10⁹.',
  r"$\dfrac{1.3\times10^{13}\ \mathrm{J\,s^{-1}}}{4.2\times10^{10}\ \mathrm{J\ per\ ton}}\approx310$ tons per second.", 'P8', n=[300, 320], k='Tons of oil per second')
q('b15', 'Au', r"Gold: molar heat capacity 25.4 $\mathrm{J\,K^{-1}\,mol^{-1}}$, molar mass 197 g. What is its specific heat capacity, in $\mathrm{J\,K^{-1}\,kg^{-1}}$?", ['129'], ['5', '25.4', '4184'],
  'Divide by the molar mass in kilograms.',
  r"$c=C_m/M=25.4/0.197\approx129\ \mathrm{J\,K^{-1}\,kg^{-1}}$, about 32 times smaller than for water. Then $C/V=\rho c$ and $C=mc$.", 'P5', n=[128, 130], k='c of gold')

# ───────────────────────── c ─────────────────────────
card('c', 'Equilibrium has a direction', 'thermalize',
     r"Put a hot and a cold body in contact. Heat flows until the temperatures are equal: that is thermalization, and the end point is thermal equilibrium. It never runs backwards. Lukewarm water does not separate into hot and cold.",
     r"No net heat flow = **thermal equilibrium**. One-way process = **arrow of time**.", ['c1', 'c2', 'c3', 'c4'])
q('c1', 'T₁=T₂', r"Two bodies in contact with no net heat flow between them are in thermal ___.", ['equilibrium'], ['isolation', 'transit', 'resistance'],
  'Nothing changes any more: a balance.',
  r"In thermal equilibrium there is no net heat flow between bodies in contact: their temperatures are equal and their energies stop changing. Equal temperature does not mean equal energy.", 'S13, E3')
q('c2', '→T', r"The process by which bodies reach thermal equilibrium is called ___.", ['thermalization', 'thermalisation'], ['thermometry', 'sublimation', 'calibration'],
  'Take the adjective for heat and turn it into a process.',
  r"Thermalization: bodies at different temperatures exchange heat until they reach a common temperature.", 'S13, E3')
q('c3', '⇏', r"Lukewarm water never separates by itself into hot and cold, so thermalization is ___.", ['irreversible'], ['reversible', 'adiabatic', 'quasistatic'],
  'You cannot run it backwards.',
  r"Thermalization is irreversible: hot and cold always even out, and the reverse is never seen, even though energy would still be conserved.", 'S13, E3, P19')
q('c4', 't→', r"Because they run one way only, thermal processes define an arrow of ___.", ['time'], ['heat', 'energy', 'space'],
  'A film run backwards looks wrong.',
  r"If you see a film of lukewarm water separating into hot and cold, you know it is running backwards. Irreversible thermal processes single out a direction of time.", 'S13, E3')
card('c', 'The zeroth law: thermometers work', 'zeroth',
     r"If A and B are each in thermal equilibrium with C, they are in equilibrium with each other. Let C be a thermometer. The same reading for A and B means the same temperature, even if A and B never touch.",
     r"Two systems in equilibrium with a **third** are in equilibrium with each other.", ['c5', 'c6'])
q('c5', '0', r"“Two systems, each in equilibrium with a third, are in equilibrium with each other.” Which law is this?", ['zeroth', 'zeroth law', '0th', '0', 'zero'], ['first', 'second', 'third'],
  'It was named after the first law already existed, but comes before it.',
  r"The zeroth law of thermodynamics. It makes temperature a meaningful property that different bodies can share.", 'S14, E3', k='Law of the third system')
q('c6', 'A~B', r"The zeroth law in two words: “___ work!”", ['thermometers', 'thermometer'], ['engines', 'calorimeters', 'clocks'],
  'You use one when you have a fever.',
  r"Let the third system be a thermometer. If it reads the same with A and with B, then A and B have the same temperature. That is why thermometers work.", 'S14, E3')
card('c', 'Where does the final temperature land?', 'lever',
     r"Heat lost by one body is gained by the other. The final temperature is a weighted average, like the balance point of a seesaw, so it lies nearer the body with the bigger heat capacity. A thermometer must be the small one.",
     r"$T_f=\dfrac{C_1T_1+C_2T_2}{C_1+C_2}\ \xrightarrow{\ C_1\gg C_2\ }\ T_1+\dfrac{C_2(T_2-T_1)}{C_1}$", ['c7', 'c8', 'c9', 'c10', 'c11'])
q('c7', 'ΣQ=0', r"Two bodies in contact, isolated from the rest: the heat lost by the hot body is ___ by the cold one.", ['gained', 'absorbed', 'received'], ['lost', 'destroyed', 'reflected'],
  'Energy is conserved.',
  r"With no loss to the surroundings, $Q_1+Q_2=0$: $C_1(T_f-T_1)+C_2(T_f-T_2)=0$. This one line gives $T_f$.", 'P6')
q('c8', 'T_f', r"Equal heat capacities, 20 °C and 60 °C. What is the final temperature, in °C?", ['40'], ['30', '50', '80'],
  'Equal weights: the balance point is in the middle.',
  r"With $C_1=C_2$ the final temperature is the plain average: $(20+60)/2=40$ °C.", 'P6', n=[40, 40], k='Equal heat capacities')
q('c9', 'ΣCT', r"$C_1=300\ \mathrm{J\,K^{-1}}$ at 20 °C meets $C_2=100\ \mathrm{J\,K^{-1}}$ at 60 °C. What is $T_f$, in °C?", ['30'], ['40', '50', '25'],
  'Weighted average. It lies nearer the bigger heat capacity.',
  r"$T_f=\dfrac{300\times20+100\times60}{400}=30$ °C. The plain average, 40 °C, would be wrong because the heat capacities differ.", 'P6', n=[30, 30], f='lever', k='Weighted average')
q('c10', '≈T₁', r"When $C_1\gg C_2$, the final temperature is close to which starting temperature?", ['T1', 'T₁', 'T_1'], ['T₂', '0', 'T₁ + T₂'],
  'A cup of hot water poured into a swimming pool.',
  r"$T_f\approx T_1+C_2(T_2-T_1)/C_1$. The correction is tiny when $C_1\gg C_2$, so the large body hardly changes temperature.", 'P6, S15', d='T₁', k='When C₁ is much larger')
q('c11', 'C≪', r"Compared with the object, the heat capacity of a good thermometer must be much ___.", ['smaller', 'less', 'lower', 'small'], ['larger', 'hotter', 'heavier'],
  'The thermometer must not change what it measures.',
  r"The thermometer exchanges heat with the object. If its heat capacity is much smaller, $T_f\approx T_{\rm object}$ and the measurement does not disturb the temperature being measured.", 'S15, P6, E3', k='Thermometer’s heat capacity')

# ───────────────────────── d ─────────────────────────
card('d', 'System, surroundings, state', 'system',
     r"Pick the part of the universe you want to study: that is the system. Everything around it is the surroundings. When $p$, $V$ and $T$ have stopped changing, the system is in an equilibrium state.",
     r"**Equilibrium state:** macroscopic observables no longer change with time", ['d1', 'd2', 'd3'])
q('d1', '▢', r"The part of the universe chosen for study is called the ___.", ['system'], ['surroundings', 'reservoir', 'boundary'],
  'The gas in a cylinder, for example.',
  r"The system is whatever part of the universe we select for investigation, such as the gas in a cylinder.", 'S16')
q('d2', '▣', r"Everything around the system that can exchange energy with it is called its ___.", ['surroundings', 'surrounding', 'environment'], ['boundary', 'state', 'equilibrium'],
  'What surrounds it.',
  r"The surroundings are the neighbourhood of the system, outside it. Heat and work cross the boundary between the two.", 'S16')
q('d3', '∂ₜ=0', r"In an equilibrium state the macroscopic observables have stopped changing with ___.", ['time'], ['pressure', 'position', 'volume'],
  'Wait as long as you like: p, V and T stay the same.',
  r"An equilibrium state is one in which macroscopic observables such as $p$, $V$ and $T$ have ceased to change with time. Functions of state are defined for these states.", 'S16, E4')
card('d', 'State functions forget the journey', 'hill',
     r"Climb a hill by a short path or a winding one: the height gained is the same, the distance walked is not. Internal energy is like height. Heat and work are like distance: they depend on the route.",
     r"**Functions of state:** $p,V,T,U$. **Path quantities:** $Q$ and $W$.", ['d4', 'd5', 'd6'])
q('d4', 'f', r"A quantity with a definite value in each equilibrium state, however it was reached, is a function of ___.", ['state'], ['path', 'process', 'time'],
  'The word appears in the question.',
  r"A function of state has a well-defined value for each equilibrium state, whatever the history. Examples: $p$, $V$, $T$, $U$. Not: heat $Q$, work $W$.", 'S17, E4, P9')
q('d5', 'ΔU', r"Which one of $Q$, $W$ and $U$ is a function of state?", ['U', 'internal energy'], ['Q', 'W', 'none'],
  'Like height on the hill.',
  r"$U$ is a function of state: $\Delta U=Q+W$ is the same for every route between two states, although $Q$ and $W$ separately are not.", 'S17, P9, E4', k='State function among Q, W, U')
q('d6', 'Q,W', r"$Q$ and $W$ are not functions of state, because they depend on the ___ taken.", ['path', 'route', 'process', 'way'], ['time', 'mass', 'temperature'],
  'Short trail or winding trail?',
  r"Heat and work depend on the path between two states. Hands warmed by a fire have $Q>0$, $W=0$; rubbed hands have $Q=0$, $W>0$. Same end state.", 'S17, S18, P9, E4')
card('d', 'Exact or inexact?', 'paths',
     r"Go from (0,0) to (1,1) by two paths. The change in $xy$ is 1 on both: exact. But $\int y\,\dd x$ is $\tfrac12$ along $y=x$ and 0 along the corner path: inexact. A bar, as in $\dbar Q$, marks an inexact differential.",
     r"$P\,\dd x+Q\,\dd y$ is exact if $\dfrac{\partial P}{\partial y}=\dfrac{\partial Q}{\partial x}$; then $\oint=0$", ['d7', 'd8', 'd9', 'd10', 'd11', 'd12'])
q('d7', 'd', r"The differential of a function of state is called an ___ differential.", ['exact'], ['inexact', 'infinite', 'odd'],
  'No bar on the d.',
  r"An exact differential is the differential of a function of state. Its integral depends only on the end points: $\int\dd f=f_2-f_1$.", 'S18, P10, P11, E4')
q('d8', 'đ', r"The bar in $\dbar Q$ warns that it is an ___ differential.", ['inexact'], ['exact', 'imaginary', 'infinite'],
  'Its integral depends on the path.',
  r"$\dbar Q$ and $\dbar W$ are inexact: they are not the differentials of any function, and their integrals depend on the path. Only the sum $\dbar Q+\dbar W=\dd U$ is exact.", 'S18, P10, E4, E5')
q('d9', '∮', r"What is the integral of an exact differential round a closed loop?", ['0', 'zero', 'nothing'], ['1', 'infinity', '2π'],
  'You end where you started.',
  r"$\oint\dd f=0$ for an exact differential, because the start and the end are the same state. For an inexact one, such as $\dbar W$, it need not be zero.", 'S18, E4', n=[0, 0], k='Loop integral, exact')
q('d10', '½', r"What is $\int y\,\dd x$ from (0,0) to (1,1) along the line $y=x$?", ['1/2', '0.5', 'half', 'one half', '½'], ['0', '1', '2'],
  'The area under the line y = x between 0 and 1.',
  r"On $y=x$: $\int_0^1x\,\dd x=\tfrac12$. Along the corner path the same integral is 0, so $y\,\dd x$ is inexact.", 'P10, E4', d='1/2', n=[.5, .5], f='paths', k='∫y dx on the diagonal')
q('d11', '0', r"What is $\int y\,\dd x$ along the corner path (0,0) → (1,0) → (1,1)?", ['0', 'zero'], ['1/2', '1', '2'],
  'On the first leg y = 0. On the second leg x does not change.',
  r"First leg: $y=0$. Second leg: $\dd x=0$. The total is 0, not the $\tfrac12$ found along $y=x$, so $y\,\dd x$ is inexact.", 'P10, E4', n=[0, 0], f='paths', k='∫y dx round the corner')
q('d12', '∂ₓQ', r"$P\,\dd x+Q\,\dd y$ is exact if $\partial P/\partial y$ equals what?", ['dQ/dx', '∂Q/∂x', 'partial Q/partial x', 'delQ/delx'], ['∂Q/∂y', '∂P/∂x', '0'],
  'Cross them over: the other function, the other variable.',
  r"Test: $\partial P/\partial y=\partial Q/\partial x$. For $2xy\,\dd x+(x^2+2y)\,\dd y$ both are $2x$, so it is exact, with $z=x^2y+y^2$. For $y\,\dd x$ it fails: $1\neq0$.", 'S18, P10, P11', d='∂Q/∂x', k='Exactness test')

# ───────────────────────── e ─────────────────────────
card('e', 'The first law is energy accounting', 'firstlaw',
     r"The internal energy of a system rises if you supply heat to it or do work on it. Heat leaving, or work done by the system, counts as negative. Energy is conserved, and heat and work are both forms of energy.",
     r"$\Delta U=\Delta Q+\Delta W\qquad \dd U=\dbar Q+\dbar W$", ['e1', 'e2', 'e3'])
q('e1', 'dU', r"$\dd U=\dbar Q+\dbar W$ is which law of thermodynamics?", ['first', '1st', 'first law', '1'], ['zeroth', 'second', 'third'],
  'Conservation of energy.',
  r"First law: energy is conserved, and heat and work are both forms of energy. $\Delta U=\Delta Q+\Delta W$, with $\Delta Q$ the heat supplied to the system and $\Delta W$ the work done on it.", 'S19, E4, E5', k='Law of energy accounting')
q('e2', 'W>0', r"In $\Delta U=\Delta Q+\Delta W$, $\Delta W$ is the work done ___ the system.", ['on', 'upon'], ['by', 'inside', 'around'],
  'Compressing a gas should raise its energy.',
  r"$\Delta W$ is positive when work is done on the system. If the gas expands and does work on its surroundings, $\Delta W$ is negative.", 'S19, S21, E4', k='Sign of W: work done …')
q('e3', 'Q>0', r"Heat is supplied to the system. What is the sign of $\Delta Q$?", ['positive', '+', 'plus'], ['negative', 'zero', 'undefined'],
  'It adds to the internal energy.',
  r"$\Delta Q$ is positive for heat supplied to the system and negative for heat that leaves it.", 'S19, E4', k='Sign of heat supplied')
card('e', 'Wrap it in insulation', None,
     r"A thermally isolated system cannot exchange heat, so the first law keeps only one term. All the work done on the system becomes internal energy. Compress a gas in an insulated cylinder and it gets hotter.",
     r"Thermally isolated: $\Delta Q=0\ \Rightarrow\ \Delta U=\Delta W$", ['e4', 'e5'])
q('e4', 'Q=0', r"For a thermally isolated system, which quantity in $\Delta U=\Delta Q+\Delta W$ is zero?", ['ΔQ', 'Q', 'heat', 'dQ', 'delta Q', 'the heat'], ['ΔW', 'ΔU', 'ΔT'],
  'The insulation stops one thing.',
  r"Thermal isolation means no heat can flow: $\Delta Q=0$. Work can still be done on the system, so its energy can still change.", 'S19, S20, E4', d='ΔQ', k='Zero for an isolated system')
q('e5', '=ΔW', r"For a thermally isolated system the first law becomes $\Delta U$ = ?", ['ΔW', 'W', 'work', 'dW', 'delta W', 'the work done on it'], ['ΔQ', '0', '−ΔQ'],
  'Cross out the heat.',
  r"$\Delta U=\Delta W$: work done on a thermally isolated system goes entirely into internal energy. If it does work, its internal energy falls. (With no work either, $\Delta U=0$.)", 'S19, S20, E4', d='ΔW', k='ΔU when isolated')
card('e', 'Work on a gas: −p dV', 'piston',
     r"A slow, frictionless piston needs a force $F=pA$. Push it in by $\dd x$: the work is $pA\,\dd x$, and the volume changes by $\dd V=-A\,\dd x$. The minus sign makes the work done on the gas positive when it is squeezed.",
     r"$\dbar W=F\,\dd x=-p\,\dd V$ (reversible changes only)", ['e6', 'e7', 'e8', 'e9', 'e10'])
q('e6', 'pA', r"What force holds a slow, frictionless piston of area $A$ against gas at pressure $p$?", ['pA', 'p×A', 'Ap', 'p*A', 'pressure times area', 'pressure x area'], ['p/A', 'A/p', 'p + A'],
  'Pressure is force per unit area.',
  r"$F=pA$. This is exact only when the piston moves slowly and without friction, so that the applied force just balances the gas.", 'P20, E5', d='pA', f='piston', k='Force on the piston')
q('e7', 'dV↓', r"A gas is compressed. What is the sign of $\dd V$?", ['negative', '-', '−', 'minus'], ['positive', 'zero', 'undefined'],
  'Is the volume going up or down?',
  r"In a compression $\dd V$ is negative, so $\dbar W=-p\,\dd V$ is positive: work is done on the gas. That is the reason for the minus sign.", 'S21, P20, E5', k='Sign of dV in a compression')
q('e8', '⇄', r"$\dbar W=-p\,\dd V$ holds only if the change is ___.", ['reversible', 'quasistatic'], ['isothermal', 'rapid', 'irreversible'],
  'Slow, with no friction.',
  r"With friction or rapid motion the applied force exceeds $pA$ and $\dbar W>-p\,\dd V$. The first law itself always holds; this expression for the work does not.", 'P20, E5, S21', k='When −p dV holds')
q('e9', 'F dx', r"A force $F$ stretches a wire by $\dd x$. How much work is done on the wire?", ['F dx', 'Fdx', 'F×dx', 'F*dx', 'force times distance'], ['F/dx', 'x dF', 'p dV'],
  'The simplest formula for work.',
  r"$\dbar W=F\,\dd x$: force times the distance moved along it. For a gas, $F=pA$ turns this into $-p\,\dd V$.", 'E5', d='F dx', k='Work on a wire')
q('e10', '∫pdV', r"On a $p$–$V$ diagram, the size of the work is the ___ under the curve.", ['area'], ['slope', 'height', 'length'],
  'What does an integral measure?',
  r"$|W|=\int p\,\dd V$ is the area under the curve between $V_1$ and $V_2$.", 'P20, P16', f='areaq', k='Work on a p–V diagram')
card('e', 'How caloric died', 'timeline',
     r"Caloric was a fluid that could not be created. Rumford’s cannon boring gave heat without end. Mayer said heat and work are equivalent. Joule’s falling weights stirred water and always gave the same rate of exchange, with no hot body anywhere near.",
     r"About **4.2 J** of work warms 1 g of water by 1 °C", ['e11', 'e12', 'e13', 'e14', 'e15'])
q('e11', '~', r"The old theory treated heat as an indestructible fluid. What was the fluid called?", ['caloric'], ['phlogiston', 'ether', 'mercury'],
  'The calorie is named from the same root.',
  r"Caloric was supposed to be a weightless fluid that is conserved and flows from hot to cold. Friction and Joule’s paddle wheel showed that heat can be produced without limit.", 'P12, E5')
q('e12', '1798', r"Who saw endless frictional heat while boring cannon in Munich?", ['Rumford', 'Count Rumford', 'Thompson', 'Benjamin Thompson'], ['Joule', 'Mayer', 'Lavoisier'],
  'An American-born count, in 1798.',
  r"Count Rumford (1798) found that boring cannon produced heat for as long as the work went on. A stored fluid would run out, so heat is linked to motion.", 'E5')
q('e13', '1842', r"Who proposed in 1842 that heat and work are equivalent, using $C_p-C_V$ of air?", ['Mayer', 'Robert Mayer', 'Julius Robert Mayer', 'von Mayer'], ['Joule', 'Rumford', 'Carnot'],
  'A German doctor. The relation Cₚ − Cᵥ = R often carries his name.',
  r"Mayer (1842) proposed that heat and work are equivalent forms of energy and estimated the exchange rate from $C_p-C_V$ for air.", 'E5')
q('e14', 'mgh', r"Who warmed insulated water with a paddle wheel driven by falling weights?", ['Joule', 'James Joule', 'James Prescott Joule'], ['Rumford', 'Mayer', 'Kelvin'],
  'The unit of energy carries his name.',
  r"Joule (1840s): weights $m$ falling a height $h$ do work $n\,mgh$ on the water. It warms with $Q=0$, and the rise is always proportional to the work done.", 'P12, E5', f='paddle')
q('e15', '4.2', r"About how many joules of work warm 1 g of water by 1 °C?", ['4.2', '4.18', '4.184', '4.19'], ['1', '8.3', '42'],
  'Water: 4184 J per kilogram per kelvin.',
  r"The mechanical equivalent of heat: about 4.2 J per calorie, where 1 calorie warms 1 g of water by 1 °C. Joule always found the same value.", 'P12, E5', n=[4.1, 4.25], k='Mechanical equivalent, J per cal')

# ───────────────────────── f ─────────────────────────
card('f', 'Heating at constant volume', None,
     r"For a gas, $\dbar Q=\dd U+p\,\dd V$. Keep the volume fixed and the second term vanishes: no work, so every joule of heat becomes internal energy. Divide by $\dd T$ and you have $C_V$.",
     r"$C_V=\left(\dfrac{\partial Q}{\partial T}\right)_V=\left(\dfrac{\partial U}{\partial T}\right)_V$", ['f1', 'f2'])
q('f1', 'W=0', r"A gas is heated at constant volume. How much work is done on it?", ['0', 'zero', 'none', 'no work'], ['p dV', 'RT', 'R'],
  'W = −∫p dV, and dV = …',
  r"At constant volume $\dd V=0$, so no work is done and $\dbar Q=\dd U$: all the heat raises the internal energy.", 'S22, S12, E6', n=[0, 0], k='Work at constant volume')
q('f2', 'Cᵥ', r"$(\partial U/\partial T)$ gives $C_V$ when which quantity is held constant?", ['volume', 'V', 'the volume'], ['pressure', 'temperature', 'entropy'],
  'Read the small letter on C.',
  r"$C_V=\left(\frac{\partial U}{\partial T}\right)_V$. From $\dbar Q=\dd U+p\,\dd V$ with $\dd V=0$.", 'S22, E6, P13', k='Held constant for C_V')
card('f', 'Does U care about V?', 'realgas',
     r"In general $\dd U=C_V\,\dd T+(\partial U/\partial V)_T\,\dd V$. An ideal gas has no forces, so moving molecules apart costs nothing and the last term is zero. In a real gas they attract, so $U$ also depends on $V$.",
     r"Ideal gas only: $\left(\dfrac{\partial U}{\partial V}\right)_T=0\ \Rightarrow\ \dd U=C_V\,\dd T$", ['f3', 'f4', 'f5', 'f6'])
q('f3', 'U(T)', r"The internal energy of an ideal gas depends only on ___.", ['temperature', 'T'], ['volume', 'pressure', 'density'],
  'With no forces, only the speed of the molecules counts.',
  r"With no intermolecular forces, $U$ is purely kinetic and depends only on $T$. So in any isothermal change of an ideal gas $\Delta U=0$.", 'S24, S23, S25, P16, E7')
q('f4', '∂ᵥU', r"What is $(\partial U/\partial V)_T$ for an ideal gas?", ['0', 'zero', 'nothing'], ['p', 'R', 'Cᵥ'],
  'At fixed temperature, does spreading the molecules cost any energy?',
  r"$\left(\frac{\partial U}{\partial V}\right)_T=0$ for an ideal gas, because $U=U(T)$ only. In a real gas attraction makes it non-zero.", 'S24, P13, E6', n=[0, 0], k='(∂U/∂V) at constant T')
q('f5', 'CᵥdT', r"$\dd U=C_V\,\dd T$ holds for every process only if the gas is ___.", ['ideal', 'perfect', 'an ideal gas'], ['real', 'dense', 'cold'],
  'Then the (∂U/∂V) term vanishes.',
  r"In general $\dd U=C_V\,\dd T+\left(\frac{\partial U}{\partial V}\right)_T\dd V$. The last term is zero for an ideal gas. For a real gas $\dd U=C_V\,\dd T$ only at constant volume.", 'S23, S24, S25')
q('f6', 'a/V²', r"In a real gas $U$ depends on $V$ because of the ___ between molecules.", ['forces', 'force', 'attraction', 'attractions', 'interactions', 'interaction', 'intermolecular forces'], ['collisions', 'friction', 'gravity'],
  'The ideal gas has none of them.',
  r"Molecules in a real gas attract one another, so pulling them apart costs energy even at constant $T$. Then $\left(\frac{\partial U}{\partial V}\right)_T\neq0$ and $\dd U\neq C_V\,\dd T$.", 'S23, S25', k='Why real gases differ')
card('f', 'The famous difference', 'cvcp',
     r"Divide $\dbar Q=\dd U+p\,\dd V$ by $\dd T$ at constant $p$ and subtract $C_V$. For one mole of ideal gas the bracket is just $p$, and $(\partial V/\partial T)_p=R/p$. The $p$’s cancel and only $R$ is left.",
     r"$C_p-C_V=\left[\left(\dfrac{\partial U}{\partial V}\right)_T+p\right]\left(\dfrac{\partial V}{\partial T}\right)_p=R$", ['f7', 'f8'])
q('f7', 'R', r"For one mole of ideal gas, $C_p-C_V$ = ?", ['R', 'gas constant', 'the gas constant', '8.31', '8.314'], ['γ', '3R/2', 'pV'],
  'p × (R/p).',
  r"$C_p-C_V=p\left(\frac{\partial V}{\partial T}\right)_p=p\cdot\frac Rp=R=8.31\ \mathrm{J\,K^{-1}\,mol^{-1}}$: the extra heat pays for the work of expansion.", 'P13, E6, S26, P4', k='Cₚ − Cᵥ')
q('f8', 'γ', r"The adiabatic index $\gamma$ is $C_p$ divided by ___.", ['Cv', 'C_v', 'Cᵥ', 'C at constant volume'], ['R', 'Cₚ', 'T'],
  'It is the ratio of the two heat capacities.',
  r"$\gamma=C_p/C_V$. Since $C_p>C_V$, $\gamma$ is always greater than 1.", 'S26, P14, P15, E6', d='Cᵥ', k='γ = Cₚ ÷')
card('f', 'Monatomic gas: 3, 5 and 5/3', 'ladder',
     r"An atom moves in three directions, with $\tfrac12k_BT$ each, so one mole has $U=\tfrac32RT$. Differentiate for $C_V$, add $R$ for $C_p$, divide for $\gamma$. Helium gives 12.48, 20.76 and 1.66.",
     r"$C_V=\tfrac32R,\qquad C_p=\tfrac52R,\qquad \gamma=\tfrac53$", ['f9', 'f10', 'f11'])
q('f9', '3/2', r"The internal energy of one mole of a monatomic ideal gas is how many times $RT$?", ['3/2', '1.5', '1 1/2', 'three halves'], ['5/2', '1', '3'],
  'Three directions, half a unit each.',
  r"Each of three directions carries $\tfrac12k_BT$ per molecule, so $U=\tfrac32k_BT\times N_A=\tfrac32RT$ and $C_V=\tfrac32R=12.5\ \mathrm{J\,K^{-1}\,mol^{-1}}$.", 'P14, S26, E6, P4', d='3/2', n=[1.5, 1.5], k='U of a monatomic gas ÷ RT')
q('f10', '5/2', r"$C_p$ of a monatomic ideal gas is how many times $R$?", ['5/2', '2.5', '2 1/2', 'five halves'], ['3/2', '7/2', '5/3'],
  'Cᵥ plus one more R.',
  r"$C_p=C_V+R=\tfrac32R+R=\tfrac52R=20.8\ \mathrm{J\,K^{-1}\,mol^{-1}}$. Measured for helium: 20.76.", 'P14, S26, E6, P4', d='5/2', n=[2.5, 2.5], k='Cₚ of a monatomic gas ÷ R')
q('f11', '5/3', r"What is $\gamma$ for a monatomic ideal gas?", ['5/3', '1.67', '1.66', '1.667', 'five thirds'], ['3/5', '7/5', '3/2'],
  '5/2 divided by 3/2.',
  r"$\gamma=\frac{5R/2}{3R/2}=\frac53\approx1.67$. So $\gamma-1=\tfrac23$, the power you need in $TV^{\gamma-1}$.", 'S26, P14, E6, P18', d='5/3', n=[1.66, 1.67], k='γ, monatomic')
card('f', 'Everything in terms of γ', None,
     r"Put $C_p=\gamma C_V$ into $C_p-C_V=R$ and solve. Then $U=C_VT$ for one mole, replace $RT$ by $pV$, and divide by $V$ to get the energy per unit volume.",
     r"$C_V=\dfrac{R}{\gamma-1},\quad C_p=\dfrac{\gamma R}{\gamma-1},\quad u=\dfrac{p}{\gamma-1}$", ['f12'])
q('f12', 'γ−1', r"$C_V=R\,/\,(\,\_\_\,)$. Fill the bracket.", ['γ−1', 'γ-1', 'gamma-1', 'gamma−1', 'gamma minus 1', 'y-1', 'g-1'], ['γ+1', '1−γ', 'γ'],
  'Put Cₚ = γCᵥ into Cₚ − Cᵥ = R.',
  r"$(\gamma-1)C_V=R$, so $C_V=\frac{R}{\gamma-1}$ and $C_p=\frac{\gamma R}{\gamma-1}$. Then $U=\frac{RT}{\gamma-1}$ per mole and $u=\frac{p}{\gamma-1}$ per unit volume.", 'P15, E6, P17', d='γ−1', k='Cᵥ = R ÷')

# ───────────────────────── g ─────────────────────────
card('g', 'Slow and frictionless', 'quasi',
     r"A quasistatic process is slow enough to stay in equilibrium all the way. Add “no friction” and it is reversible: a tiny change turns it round. Heat may flow if the temperature difference is tiny. Fast changes and friction leave damage you cannot undo.",
     r"**Reversible = quasistatic + no friction** (heat flow is allowed)", ['g1', 'g2', 'g3', 'g4', 'g5', 'g6'])
q('g1', 'slow', r"A process so slow that the system stays in equilibrium throughout is called ___.", ['quasistatic', 'quasi-static', 'quasi static'], ['adiabatic', 'isothermal', 'spontaneous'],
  'The Latin prefix means “as if”: as if at rest.',
  r"In a quasistatic process the system passes through a series of equilibrium states, so $p$, $V$ and $T$ are defined at every stage and it can be drawn as a line on a $p$–$V$ diagram.", 'S27, S28, E7')
q('g2', 'μ=0', r"A reversible process must be quasistatic and have no ___.", ['friction', 'dissipation', 'hysteresis'], ['heat', 'work', 'pressure'],
  'It turns work into heat whichever way you move.',
  r"Friction turns work into heat in both directions of motion, so reversing the motion never recovers the work. Heat exchange, on the other hand, is allowed.", 'S27, P19, E7')
q('g3', 'dT', r"Heat can flow reversibly only across an ___ small temperature difference.", ['infinitesimally', 'infinitely', 'infinitesimal', 'infinite'], ['extremely', 'exactly', 'absolutely'],
  'So small that a tiny change reverses the flow.',
  r"If the temperatures differ only infinitesimally, a tiny change reverses the heat flow. So a slow isothermal expansion can absorb $RT\ln(V_2/V_1)$ and still be reversible.", 'P19, E7', d='infinitesimally', k='Reversible heat flow')
q('g4', 'fast', r"A sudden compression is irreversible because the gas is no longer in ___.", ['equilibrium', 'thermal equilibrium'], ['motion', 'contact', 'isolation'],
  'Pressure differs from place to place.',
  r"In a rapid change the gas near the piston is squeezed first. Pressure and temperature are not uniform, and sound waves and turbulence die away as heat. Reversing the piston does not undo this.", 'S28, E7, P20', f='quasi', k='Lost in a fast process')
q('g5', 'vac', r"A gas rushes into a vacuum with no piston to push. This irreversible process is called ___ expansion.", ['free', 'joule'], ['slow', 'quasistatic', 'reversible'],
  'Nothing holds it back.',
  r"In a free expansion the gas does no work ($W=0$) although $V$ increases, so $\dbar W=-p\,\dd V$ fails. It never reverses by itself: a standard example of an irreversible process.", 'P19, P20', k='Expansion into vacuum')
q('g6', 'Q≠rev', r"Joule’s paddle wheel has $Q=0$. Is the process reversible? (yes or no)", ['no', 'not reversible', 'irreversible'], ['yes', 'only if slow', 'only if hot'],
  'Would the water cool down and lift the weights?',
  r"No. The vessel is thermally isolated, but stirring is friction. The water never cools down and lifts the weights back. No heat flow is not enough for reversibility.", 'P19, P12', k='Paddle wheel reversible?')
card('g', 'Three words that sound alike', 'three',
     r"Isothermal: the temperature stays constant, and heat usually flows. Adiathermal: no heat flows, fast or slow. Adiabatic: no heat flows and the process is reversible. Only the last one obeys $pV^\gamma=$ constant.",
     r"**Adiabatic = adiathermal + reversible**", ['g7', 'g8', 'g9'])
q('g7', 'ΔT=0', r"A change at constant temperature is called ___.", ['isothermal'], ['adiabatic', 'isobaric', 'isochoric'],
  'Iso = same.',
  r"Isothermal: $\Delta T=0$. For an ideal gas $\Delta U=0$ too, so any heat absorbed is given out again as work.", 'S29, P16, E7, E8')
q('g8', 'ΔQ=0', r"A change with no flow of heat, reversible or not, is called ___.", ['adiathermal'], ['isothermal', 'diathermal', 'isobaric'],
  'A diathermal wall lets heat through. Put an “a” in front.',
  r"Adiathermal: $\Delta Q=0$, the system is thermally isolated. It need not be reversible: Joule’s stirred water is adiathermal.", 'S29')
q('g9', 'ad', r"Adiabatic = adiathermal and ___.", ['reversible'], ['isothermal', 'rapid', 'irreversible'],
  'So the relation pVᵞ = constant applies.',
  r"An adiabatic change is both adiathermal ($\Delta Q=0$) and reversible. For an ideal gas it obeys $pV^\gamma=$ constant.", 'S29, P17, E8', k='Adiabatic = adiathermal +')
card('g', 'Isothermal expansion', 'isotherm',
     r"Keep the gas at $T$ with a reservoir and let it expand slowly. $U$ cannot change, so every joule of heat that comes in goes out as work. Put $p=RT/V$ and integrate: the area under the curve is a logarithm.",
     r"$\Delta U=0,\qquad \Delta Q=W_{\text{by gas}}=RT\ln\dfrac{V_2}{V_1}$", ['g10', 'g11', 'g12'])
q('g10', 'ΔU=0', r"An ideal gas expands isothermally. What is $\Delta U$?", ['0', 'zero', 'nothing'], ['ΔQ', 'RT', '−pΔV'],
  'U depends only on T.',
  r"$\Delta U=0$, because the $U$ of an ideal gas depends only on $T$. So the heat absorbed equals the work done by the gas.", 'P16, E7, E8, S29', n=[0, 0], k='ΔU, isothermal')
q('g11', 'ln', r"Isothermal expansion of one mole: $\Delta Q=RT\times$ ___ $(V_2/V_1)$. Which function?", ['ln', 'log', 'natural log', 'natural logarithm', 'loge', 'logarithm'], ['exp', 'sin', 'square root'],
  'Integrate 1/V.',
  r"$\Delta Q=\int_{V_1}^{V_2}\frac{RT}{V}\,\dd V=RT\ln\frac{V_2}{V_1}$, positive for an expansion.", 'P16, E7, E8', d='ln', k='Function in ΔQ = RT …')
q('g12', 'heat', r"In an isothermal expansion of an ideal gas, what pays for the work: heat or internal energy?", ['heat', 'Q', 'heat absorbed'], ['internal energy', 'friction', 'pressure'],
  'Internal energy does not change here.',
  r"Heat from the reservoir pays for all of it: $\Delta U=0$, so $\Delta Q=W_{\text{by gas}}$. In an adiabatic expansion the internal energy pays instead, and the gas cools.", 'P16, E8, E7', k='Pays for isothermal work')
card('g', 'Adiabatic expansion', 'compare',
     r"No heat comes in, so the gas pays for the work out of its own internal energy and cools. From $C_V\,\dd T=-p\,\dd V$ you get three equivalent laws. Double the volume of a monatomic gas at 300 K and it drops to 189 K.",
     r"$TV^{\gamma-1},\quad pV^{\gamma},\quad p^{1-\gamma}T^{\gamma}$ are all constant", ['g13', 'g14', 'g15', 'g16'])
q('g13', 'TVⁿ', r"Reversible adiabatic change: $TV^{n}$ = constant. What is $n$?", ['γ−1', 'γ-1', 'gamma-1', 'gamma−1', 'gamma minus 1', 'y-1', 'g-1'], ['γ', '1−γ', '1/γ'],
  'R/Cᵥ.',
  r"$\frac{\dd T}{T}=-\frac{R}{C_V}\frac{\dd V}{V}$ and $\frac{R}{C_V}=\gamma-1$, so $TV^{\gamma-1}=$ constant. In terms of pressure, $T\propto p^{1-1/\gamma}$.", 'P17, E8, P18', d='γ−1', k='Power of V in TVⁿ')
q('g14', 'pVⁿ', r"Reversible adiabatic change: $pV^{n}$ = constant. What is $n$?", ['γ', 'gamma', 'the adiabatic index', 'adiabatic index', 'y'], ['γ−1', '1', '1/γ'],
  'For an isotherm this power would be 1.',
  r"$pV^\gamma=$ constant. For an isotherm $pV=$ constant. Since $\gamma>1$, pressure falls faster along the adiabat.", 'E8, S30, S29, P17', d='γ', k='Power of V in pVⁿ')
q('g15', 'T↓', r"A gas expands adiabatically. Does it heat up, cool down or stay the same?", ['cools', 'cools down', 'cool', 'cool down', 'cooler', 'it cools', 'cooling'], ['heats up', 'stays the same', 'condenses'],
  'No heat comes in, but work goes out.',
  r"It cools: with $\Delta Q=0$ the work comes out of the internal energy, $W_{\text{by gas}}=C_V(T_1-T_2)$.", 'S30, P18, E8', d='cools', k='Adiabatic expansion: the gas')
q('g16', '189', r"One mole of monatomic gas at 300 K doubles its volume reversibly and adiabatically. What is the final temperature, in K?", ['189'], ['150', '300', '476'],
  '300 × (1/2) to the power 2/3.',
  r"$T_2=300\times(1/2)^{2/3}=300\times0.630=189$ K. The work done is $C_V(T_1-T_2)=12.47\times111\approx1.38$ kJ. (476 K comes from using the ratio upside down.)", 'P18', n=[187, 191], k='T after doubling V, in K')
card('g', 'Why adiabats are steeper', 'slopes',
     r"Along an isotherm the pressure falls only because $V$ grows. Along an adiabat the gas also cools, so the pressure falls faster. Through any point the adiabat is steeper by the factor $\gamma$.",
     r"$\left(\dfrac{\dd p}{\dd V}\right)_{\rm iso}=-\dfrac pV,\qquad\left(\dfrac{\dd p}{\dd V}\right)_{\rm ad}=-\gamma\dfrac pV$", ['g17', 'g18'])
q('g17', 'A|B', r"Curves A and B pass through the same point. Which one is the adiabat?", ['B', 'curve B'], ['A', 'both', 'neither'],
  'Look for the steeper one.',
  r"B, the steeper curve. On an adiabat the gas cools as it expands, so the pressure falls faster than on the isotherm A.", 'S30, E8', f='whichad', k='Which curve is the adiabat')
q('g18', '×γ', r"At the same point, the slope of the adiabat is how many times the slope of the isotherm?", ['γ', 'gamma', 'the adiabatic index', 'adiabatic index', 'y'], ['γ−1', '2', 'R'],
  'Compare −p/V with −γp/V.',
  r"Isotherm: $\dd p/\dd V=-p/V$. Adiabat: $\dd p/\dd V=-\gamma p/V$. Ratio: $\gamma=C_p/C_V>1$.", 'S30, E8', d='γ', k='Ratio of the slopes')

MATCH = [
    {'id': 'ma1', 'u': 'a', 't': 'Match each gas law to its statement', 'p': [['Boyle', r'$pV$ constant, $T$ fixed'], ['Charles', r'$V\propto T$, $p$ fixed'], ['Gay-Lussac', r'$p\propto T$, $V$ fixed'], ['Ideal gas law', r'$pV=Nk_BT$']]},
    {'id': 'ma2', 'u': 'a', 't': 'Why does the ideal gas model fail?', 'p': [['Dense gas', 'size and forces matter'], ['Cold gas', 'it liquefies'], ['Relativistic gas', r'speeds near $c$'], ['Quantum gas', 'matter waves overlap']]},
    {'id': 'mb1', 'u': 'b', 't': 'Match each quantity to its SI unit', 'p': [['Heat', r'$\mathrm{J}$'], ['Heat capacity', r'$\mathrm{J\,K^{-1}}$'], ['Specific heat capacity', r'$\mathrm{J\,K^{-1}\,kg^{-1}}$'], ['Molar heat capacity', r'$\mathrm{J\,K^{-1}\,mol^{-1}}$'], ['Heating power', r'$\mathrm{J\,s^{-1}}$']]},
    {'id': 'me1', 'u': 'e', 't': 'Who did what?', 'p': [['Lavoisier', 'heat is a fluid, caloric'], ['Rumford', 'boring cannon'], ['Mayer', r'$C_p-C_V$ of air'], ['Joule', 'paddle wheel']]},
    {'id': 'mf1', 'u': 'f', 't': 'One mole of monatomic ideal gas', 'p': [[r'$C_V$', r'$\tfrac32R$'], [r'$C_p$', r'$\tfrac52R$'], [r'$C_p-C_V$', r'$R$'], [r'$\gamma$', r'$\tfrac53$'], [r'$U$', r'$\tfrac32RT$']]},
    {'id': 'mg1', 'u': 'g', 't': 'Match each process to its signature', 'p': [['Isothermal', r'$\Delta T=0$'], ['Adiathermal', r'$\Delta Q=0$'], ['Adiabatic', r'$\Delta Q=0$ and reversible'], ['Quasistatic', 'always near equilibrium'], ['Constant volume', r'$W=0$']]},
    {'id': 'mg2', 'u': 'g', 't': 'Adiabatic laws: which pair of variables?', 'p': [[r'$T$ and $V$', r'$TV^{\gamma-1}$'], [r'$p$ and $V$', r'$pV^{\gamma}$'], [r'$p$ and $T$', r'$p^{1-\gamma}T^{\gamma}$']]},
]
