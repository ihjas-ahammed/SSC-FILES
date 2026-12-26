r"""Question bank, topics d-g. Same format as bank_1.py."""
from .dsl import S, L, st, same

# ───────────────────────── Topic d: functions of state and differentials ─────────────────────────
S(16, 'd', r"Define a system, its surroundings, and an equilibrium state.", [
  r"**System:** the part of the universe chosen for [[study]], for example the gas in a cylinder.",
  r"**Surroundings:** everything in the neighbourhood of the system, [[outside]] it, with which it can exchange energy.",
  r"**Equilibrium state:** a state in which the macroscopic observables of the system ($p$, $V$, $T$, …) have stopped changing with [[time]].",
], fig='system')

S(17, 'd', r"What is a function of state? Give two examples of quantities that are functions of state and two that are not.", [
  r"A function of state is a physical quantity that has a [[well-defined value]] for each equilibrium state of the system, no matter how that state was reached.",
  r"**Functions of state:** internal energy $U$, temperature $T$ (also $p$ and $V$).",
  r"**Not functions of state:** the [[heat]] $Q$ supplied to a system and the [[work]] $W$ done on it. They depend on the path taken between two states.",
], fig='hill')

S(18, 'd', r"Distinguish between exact and inexact differentials, with one example of each.", [
  r"An **exact differential** is the differential of a function of state. Its integral depends only on the [[end points]], and it is zero round any closed loop.",
  r"An **inexact differential** (written $\dbar$) is not the differential of any function. Its integral depends on the [[path]].",
  r"**Examples.** Exact: $\dd(xy)=y\,\dd x+x\,\dd y$, or $\dd U$. Inexact: $y\,\dd x$, or $\dbar Q$ and $\dbar W$. (Test: $P\,\dd x+Q\,\dd y$ is exact if $\partial P/\partial y=\partial Q/\partial x$.)",
], fig='paths')

L('P9', 'd', r'Explain with the "rubbing hands" example why heat and work are not functions of state, while temperature is.', [
  st(1, r"**Two states, two routes.** The hands start cold at $T_i$ and end warm at $T_f$. Two different methods connect the [[same]] two states.",
     r"What do the two ways of warming hands have in common?", r"The same initial and final states", [r"The same heat supplied", r"The same work done"], r"Cold hands before, warm hands after."),
  st(1, r"**Route 1: the fire.** Hold the hands near a fire. Heat flows in and no work is done: [[$Q>0,\ W=0$]].",
     r"Hands held near a fire. Which is right?", r"$Q>0,\ W=0$", [r"$Q=0,\ W>0$", r"$Q=0,\ W=0$"], r"Nothing is being pushed or rubbed."),
  st(1, r"**Route 2: rubbing.** Rub the hands together. Work is done against friction and no heat is supplied from outside: [[$Q=0,\ W>0$]].",
     r"Hands rubbed together. Which is right?", r"$Q=0,\ W>0$", [r"$Q>0,\ W=0$", r"$Q<0,\ W=0$"], r"No hotter body is present."),
  st(1, r"**Temperature.** Both routes end at the same temperature, and each state has one definite value of $T$. So $T$ is a [[function of state]].",
     r"$T$ has one definite value in each state. So $T$ is …", r"a function of state", [r"a function of the path", r"an inexact differential"], r"It does not remember the route."),
  st(1, r"**Heat and work.** $Q$ and $W$ are different on the two routes, so neither can be assigned to the final state: warm hands do not “contain” heat or work. They depend on the [[path]], so they are not functions of state.",
     r"Why are $Q$ and $W$ not functions of state?", r"Their values depend on the route taken", [r"They are always equal to zero", r"They cannot be measured"], r"Compare $Q$ on the two routes."),
  st(1, r"**What is fixed** is the sum: $\Delta U=$ [[$Q+W$]] is the same on both routes, so the internal energy $U$ is a function of state.",
     r"Which combination is the same on both routes?", r"$Q+W$", [r"$Q-W$", r"$Q\times W$"], r"The first law."),
], fig='hands')

L('P10', 'd', r"Let $f = xy$ and $\dd g = y\,\dd x$. Evaluate the change from (0,0) to (1,1) along the straight line $y = x$ and along the path (0,0) → (1,0) → (1,1). Which one is exact, and why?", [
  st(1, r"**For $f=xy$:** $\dd f=$ [[$y\,\dd x+x\,\dd y$]].",
     r"What is $\dd f$ when $f=xy$?", r"$y\,\dd x+x\,\dd y$", [r"$x\,\dd x+y\,\dd y$", r"$y\,\dd x$"], r"Use the product rule."),
  st(1, r"*Along $y=x$:* here $\dd y=\dd x$, so $\int\dd f=\int_0^1 2x\,\dd x=1$.",
     r"On the line $y=x$, what does $\int\dd f$ become?", r"$\int_0^1 2x\,\dd x=1$", [r"$\int_0^1 x\,\dd x=\tfrac12$", r"$\int_0^1 x^2\,\dd x=\tfrac13$"], r"Replace $y$ by $x$ and $\dd y$ by $\dd x$ in both terms."),
  st(1, r"*Along the corner path:* on (0,0) → (1,0), $y=0$ and $\dd y=0$ give 0. On (1,0) → (1,1), $x=1$ gives $\int_0^1\dd y=1$. The total is [[1]] again.",
     r"On the corner path, what is the total change in $f$?", r"$0+1=1$", [r"$0+0=0$", r"$1+1=2$"], r"The first leg has $y=0$; the second has $x=1$."),
  st(1, r"**For $\dd g=y\,\dd x$,** along $y=x$: $\int\dd g=\int_0^1x\,\dd x=$ [[$\tfrac12$]].",
     r"What is $\int y\,\dd x$ along $y=x$?", r"$\tfrac12$", [r"$0$", r"$1$"], r"The area under the line $y=x$ from 0 to 1."),
  st(1, r"*Along the corner path:* on the first leg $y=0$, and on the second leg $\dd x=0$. The total is [[0]].",
     r"What is $\int y\,\dd x$ along the corner path?", r"$0$", [r"$\tfrac12$", r"$1$"], r"Look at $y$ on the first leg and $\dd x$ on the second."),
  st(1, r"**Conclusion.** $\dd f$ is [[exact]]: its integral is 1 on both paths, because it is the differential of the function $f=xy$ and depends only on the end points. $\dd g$ is [[inexact]]: its integral depends on the path ($\tfrac12$ or 0), so no function $g(x,y)$ exists. The test $\partial P/\partial y=\partial Q/\partial x$ gives $1=1$ for $\dd f$, but $1\neq0$ for $\dd g$.",
     r"Which one is exact, and why?", r"$\dd f$: same change on every path", [r"$\dd g$: its integral can be zero", r"Both: the end points are the same"], r"Compare the answers on the two paths."),
], fig='paths', first=True)

L('P11', 'd', r"Consider $\dd z = 2xy\,\dd x + (x^2 + 2y)\,\dd y$. Evaluate $\int \dd z$ along the two straight-line paths between $(x_1,y_1)$ and $(x_2,y_2)$. Is $\dd z$ exact?", [
  st(1, r"**Path I:** $(x_1,y_1)\to(x_2,y_1)\to(x_2,y_2)$. On the first leg $y=y_1$ and $\dd y=0$: $\int_{x_1}^{x_2}2xy_1\,\dd x=$ [[$y_1(x_2^2-x_1^2)$]].",
     r"Path I first moves along $x$ at $y=y_1$. What does this leg give?", r"$y_1(x_2^2-x_1^2)$", [r"$y_2(x_2^2-x_1^2)$", r"$2y_1(x_2-x_1)$"], r"$y_1$ is a constant here. Integrate $2x$."),
  st(1, r"On the second leg $x=x_2$ and $\dd x=0$: $\int_{y_1}^{y_2}(x_2^2+2y)\,\dd y=$ [[$x_2^2(y_2-y_1)+y_2^2-y_1^2$]].",
     r"Then it moves along $y$ at $x=x_2$. What does this leg give?", r"$x_2^2(y_2-y_1)+y_2^2-y_1^2$", [r"$x_1^2(y_2-y_1)+y_2^2-y_1^2$", r"$x_2^2(y_2-y_1)+2(y_2-y_1)$"], r"Which $x$ are you at now? Then integrate $2y$."),
  st(1, r"Adding, the terms in [[$x_2^2y_1$]] cancel: $$\int_{\rm I}\dd z=x_2^2y_2-x_1^2y_1+y_2^2-y_1^2$$",
     r"Add the two legs. Which term cancels?", r"$x_2^2y_1$", [r"$x_1^2y_1$", r"$y_1^2$"], r"Find the same term with opposite signs."),
  st(1, r"**Path II:** $(x_1,y_1)\to(x_1,y_2)\to(x_2,y_2)$ gives $x_1^2(y_2-y_1)+y_2^2-y_1^2+y_2(x_2^2-x_1^2)$. The $x_1^2y_2$ terms cancel, leaving the [[same]] result as Path I.",
     r"Path II goes up first, at $x=x_1$, then across. Its total is …", r"the same as Path I", [r"zero", r"twice Path I"], r"Expand it and cancel $x_1^2y_2$."),
  st(1, r"**Exactness test.** With $P=2xy$ and $Q=x^2+2y$: $\dfrac{\partial P}{\partial y}=2x=\dfrac{\partial Q}{\partial x}$, so $\dd z$ is [[exact]].",
     r"$P=2xy$ and $Q=x^2+2y$. What are $\partial P/\partial y$ and $\partial Q/\partial x$?", r"Both are $2x$", [r"$2y$ and $2x$", r"$2x$ and $2$"], r"Hold the other variable constant."),
  st(1, r"It is the differential of $z=$ [[$x^2y+y^2$]] + constant, so on any path $\int\dd z=z(x_2,y_2)-z(x_1,y_1)$.",
     r"Which function has this differential?", r"$x^2y+y^2$", [r"$x^2y^2$", r"$x^2y+2y$"], r"Differentiate each one with respect to $y$."),
], fig='paths2', first=True)

L('E4', 'd', r"What is a function of state? Explain the difference between exact and inexact differentials, with the $xy$ and $y\,\dd x$ example worked out over different paths. Show that $U$ is a function of state but $Q$ and $W$ are not. State the first law, and give its sign convention and its form for isolated systems.", [
  st(1, r"**Function of state:** a quantity with a definite value for each [[equilibrium state]], whatever the history of the system. Examples: $p$, $V$, $T$, $U$.",
     r"What makes a quantity a function of state?", r"One definite value in each equilibrium state", [r"It never changes with time", r"It depends on the path taken"], r"It has no memory of how the state was reached."),
  st(1, r"**Exact differential:** the differential $\dd f$ of such a function; $\int\dd f=f_2-f_1$ on every path and $\oint\dd f=0$. **Inexact differential** (written $\dbar$): its integral depends on the [[path]].",
     r"What is the integral of an exact differential round a closed loop?", r"Zero", [r"Always positive", r"It depends on the loop"], r"You end where you started."),
  st(1, r"**Example 1, $f=xy$,** from (0,0) to (1,1): $\dd f=y\,\dd x+x\,\dd y$. Along $y=x$: $\int_0^12x\,\dd x=1$. Along (0,0) → (1,0) → (1,1): $0+1=1$. The same on both paths, so $\dd f$ is [[exact]].",
     r"The change in $xy$ from (0,0) to (1,1) is …", r"1 on both paths", [r"$\tfrac12$ on one and 0 on the other", r"0 on both paths"], r"It is just $xy$ at the end minus $xy$ at the start."),
  st(1, r"**Example 2, $y\,\dd x$:** along $y=x$: $\int_0^1x\,\dd x=\tfrac12$. Along the corner path: $0+0=0$. The two paths give different values, so it is [[inexact]].",
     r"And $\int y\,\dd x$ on the same two paths?", r"$\tfrac12$ on one and 0 on the other", [r"1 on both paths", r"0 on both paths"], r"On the corner path $y=0$, then $\dd x=0$."),
  st(2, r"**$U$ is a function of state.** Experiments like Joule’s show that taking a thermally isolated system between two given states always needs the [[same work]], however it is done. This work therefore measures a change $U_2-U_1$ that depends only on the two end states, so $\dd U$ is exact.",
     r"Take a thermally isolated system between two given states. The work needed is …", r"the same for every method", [r"different for each method", r"always zero"], r"This is what Joule found with paddles, electricity and compression."),
  st(1, r"**$Q$ and $W$ are not.** Cold hands can be warmed by a fire ($Q>0$, $W=0$) or by rubbing ($Q=0$, $W>0$). The change of state is the same but $Q$ and $W$ are different, so they depend on the path: $\dbar Q$ and $\dbar W$ are inexact.",
     r"Which example shows that $Q$ and $W$ depend on the path?", r"Warming hands by a fire or by rubbing", [r"Weighing a gas twice", r"Two thermometers in one bath"], r"Two methods, one result."),
  st(1, r"**First law:** energy is conserved, and heat and work are both forms of energy: $$\Delta U=\Delta Q+\Delta W,\qquad \dd U=\dbar Q+\dbar W$$",
     r"Write the first law for a finite change.", r"$\Delta U=\Delta Q+\Delta W$", [r"$\Delta Q=\Delta U+\Delta W$", r"$\Delta U=\Delta Q\times\Delta W$"], r"$\Delta W$ is the work done on the system."),
  st(1, r"**Signs:** $\Delta Q>0$ when heat is supplied [[to]] the system; $\Delta W>0$ when work is done [[on]] the system.",
     r"A gas expands and pushes a piston out. The sign of $\Delta W$ is …", r"negative", [r"positive", r"zero"], r"Is work done on the gas or by the gas?"),
  st(1, r"**Isolated systems.** Thermally isolated: $\Delta Q=0$, so $\Delta U=$ [[$\Delta W$]]. Completely isolated: no heat and no work, so $\Delta U=0$.",
     r"For a thermally isolated system the first law becomes …", r"$\Delta U=\Delta W$", [r"$\Delta U=\Delta Q$", r"$\Delta Q=\Delta W$"], r"Which term is zero?"),
], fig='paths', first=True, covers=['S17', 'S18', 'S19', 'S20', 'P9', 'P10'])

# ───────────────────────── Topic e: the first law and work ─────────────────────────
S(19, 'e', r"State the First Law of Thermodynamics in differential form. Clearly explain the sign conventions used for heat ($\Delta Q$) and work ($\Delta W$) and simplify the law for a thermally isolated system.", [
  r"Energy is conserved, and heat and work are both forms of energy: $\dd U=$ [[$\dbar Q+\dbar W$]] (for a finite change, $\Delta U=\Delta Q+\Delta W$).",
  r"**Signs.** $\Delta Q$ is positive when heat is supplied [[to]] the system and negative when heat leaves it. $\Delta W$ is positive when work is done [[on]] the system and negative when the system does work.",
  r"**Thermally isolated system:** no heat can flow, so $\dbar Q=0$ and $\dd U=\dbar W$. All the work done on it becomes internal energy.",
], fig='firstlaw')

S(20, 'e', r"What does the first law give for a thermally isolated system?", [
  r"No heat can enter or leave a thermally isolated system, so $\Delta Q=$ [[0]].",
  r"The first law $\Delta U=\Delta Q+\Delta W$ becomes $\Delta U=$ [[$\Delta W$]] (or $\dd U=\dbar W$).",
  r"So work done on the system all goes into its internal energy, and if the system does work its internal energy falls. For example, a gas compressed in an insulated cylinder gets [[hotter]].",
], fig='firstlaw')

S(21, 'e', r"Write the expression for the work done in compressing a gas. Why is there a negative sign?", [
  r"The work done on the gas is $\dbar W=$ [[$-p\,\dd V$]]. For a finite reversible change, $W=-\displaystyle\int_{V_1}^{V_2}p\,\dd V$.",
  r"In a compression the volume [[decreases]], so $\dd V$ is negative and $-p\,\dd V$ is positive.",
  r"The minus sign therefore makes the work done on the gas positive in a compression and negative in an expansion, as the sign convention for $W$ requires.",
], fig='piston')

L('P12', 'e', r"Briefly describe Joule's paddle-wheel experiment. What did it show about heat, and how did it disprove the caloric theory?", [
  st(1, r"**Apparatus.** A [[paddle wheel]] sits in a thermally insulated container of water. Falling weights turn it by means of a string and pulleys, and a thermometer measures the temperature of the water.",
     r"What drives the paddle wheel?", r"Falling weights", [r"A steam engine", r"An electric heater"], r"Gravity does the work."),
  st(1, r"**Procedure.** Weights of mass $m$ fall through a height $h$ and the paddles stir the water. This is repeated many times. After $n$ falls the work done on the water is $W=$ [[$n\,mgh$]].",
     r"A mass $m$ falls a height $h$, $n$ times. How much work is done on the water?", r"$n\,mgh$", [r"$mg/(nh)$", r"$\tfrac12mh^2$"], r"The potential energy lost, times $n$."),
  st(1, r"**Observation.** The water gets warmer although [[no heat]] is supplied, and the rise in temperature is proportional to the work done.",
     r"How much heat was supplied to the insulated water?", r"None", [r"An amount $mgh$", r"The caloric stored in the paddles"], r"The container is insulated and nothing hot is near it."),
  st(1, r"**Mechanical equivalent of heat.** The same rise always needs the same work: about [[4.2 J]] warms 1 g of water by 1 °C (1 calorie).",
     r"About how much work warms 1 g of water by 1 °C?", r"4.2 J", [r"1 J", r"42 J"], r"Remember $c=4184\ \mathrm{J\,K^{-1}\,kg^{-1}}$ for water."),
  st(1, r"**What it shows.** Work has the same effect on the water as heat, at a fixed rate of exchange. So heat is a form of [[energy]], and together with conservation of energy this gives the first law.",
     r"So what is heat?", r"A form of energy", [r"A weightless fluid", r"Another name for temperature"], r"It can be exchanged for work at a fixed rate."),
  st(1, r"**Against caloric.** The caloric theory said that heat is a fluid that is [[conserved]]: it can only flow from hot to cold and cannot be created. Here the water warms with no hotter body present, for as long as work is done. So heat is not a conserved fluid.",
     r"Caloric could not be created. What in the experiment contradicts that?", r"The water warms for as long as work is done", [r"The water eventually cools down", r"The weights stop at the floor"], r"Where would the endless caloric come from?"),
], fig='paddle', first=True)

L('P20', 'e', r"Show that the work done on a gas in a quasistatic compression is $\dd W = -p\,\dd V$. Mention when this expression fails.", [
  st(1, r"**Set-up.** Gas at pressure $p$ is held in a cylinder by a frictionless piston of area $A$. If the piston moves very slowly, the applied force only just balances the gas: $F=$ [[$pA$]].",
     r"Slow, frictionless piston of area $A$. What force balances the gas?", r"$F=pA$", [r"$F=p/A$", r"$F=A/p$"], r"Pressure is force per unit area."),
  st(1, r"**Work.** Push the piston in by a small distance $\dd x$. The work done on the gas is $\dd W=F\,\dd x=$ [[$pA\,\dd x$]].",
     r"Push the piston in by $\dd x$. How much work is done on the gas?", r"$pA\,\dd x$", [r"$p\,\dd x$", r"$pA/\dd x$"], r"Force times distance."),
  st(1, r"**Change of volume.** The volume [[decreases]], so $\dd V=-A\,\dd x$.",
     r"The gas is being compressed. What is $\dd V$?", r"$-A\,\dd x$", [r"$+A\,\dd x$", r"$-p\,\dd x$"], r"Is the volume growing or shrinking?"),
  st(1, r"Substituting $A\,\dd x=-\dd V$: [[$$\dd W=-p\,\dd V$$]] In a compression $\dd V<0$, so the work done on the gas is positive.",
     r"Combine the two results. $\dd W$ = ?", r"$-p\,\dd V$", [r"$+p\,\dd V$", r"$-V\,\dd p$"], r"Replace $A\,\dd x$ by $-\dd V$."),
  st(1, r"For a finite change $W=-\displaystyle\int_{V_1}^{V_2}p\,\dd V$. Its size is the [[area]] under the curve on a $p$–$V$ diagram.",
     r"For a finite change, $W$ = ?", r"$-\int p\,\dd V$", [r"$-p_1V_1$", r"$-\int V\,\dd p$"], r"Add up all the small pieces."),
  st(1, r"**When it fails.** It holds only for a [[reversible]] change. If the piston rubs, or moves so fast that the pressure in the gas is not uniform, the applied force must exceed $pA$ and the work is greater than $-p\,\dd V$. In a free expansion into vacuum the work is zero although $V$ increases.",
     r"When does $\dd W=-p\,\dd V$ fail?", r"With friction or fast motion", [r"When the gas is ideal", r"When the change is very slow"], r"When is $F$ no longer equal to $pA$?"),
], fig='piston', first=True)

L('E5', 'e', r"Trace the historical development of the first law: the caloric theory, Rumford, Mayer and Joule. State the law and write $\dd U = \dbar Q + \dbar W$. Derive the work expressions $\dbar W = F\,\dd x$ and $\dbar W = -p\,\dd V$. Explain that the second holds only for reversible changes.", [
  st(1, r"**Caloric theory** (Lavoisier, 1780s): heat is a weightless, invisible fluid called caloric, which is [[conserved]] and flows from hot bodies to cold ones.",
     r"In the caloric theory, heat is …", r"a fluid that cannot be created or destroyed", [r"the motion of molecules", r"a form of work"], r"A weightless substance."),
  st(1, r"**Rumford** (1798), boring cannon in Munich, found that friction gave an apparently [[inexhaustible]] supply of heat for as long as the boring went on. A conserved fluid stored in the metal could not do that, so heat must be linked to motion.",
     r"What did Rumford notice while boring cannon?", r"The supply of heat never ran out", [r"The metal became colder", r"The metal gained weight"], r"A stored fluid would be used up."),
  st(1, r"**Mayer** (1842) proposed that heat and work are [[equivalent]] and can be converted into each other. He estimated the rate of exchange from the difference $C_p-C_V$ for air.",
     r"Who estimated the exchange rate from $C_p-C_V$ of air, in 1842?", r"Mayer", [r"Joule", r"Rumford"], r"The relation $C_p-C_V=R$ is often named after him."),
  st(1, r"**Joule** (1840s) measured this rate carefully, most famously with falling weights that turned a paddle wheel in water. He always found the same value, about [[4.2 J]] of work for each calorie of heat.",
     r"What was the key point of Joule’s results?", r"The same work always gives the same heating", [r"Heat flows only from hot to cold", r"Water cannot be warmed by work"], r"A fixed rate of exchange."),
  st(1, r"**First law.** Energy is conserved, and heat and work are both forms of energy: $$\dd U=\dbar Q+\dbar W$$ $\dbar Q$ is the heat supplied to the system and $\dbar W$ the work done on it. $U$ is a function of state; $\dbar Q$ and $\dbar W$ are [[inexact]].",
     r"Why do $Q$ and $W$ get a bar ($\dbar$) but $U$ does not?", r"$Q$ and $W$ are not functions of state", [r"$Q$ and $W$ are always negative", r"$U$ cannot change"], r"Bar = inexact."),
  st(1, r"**Stretching a wire.** A tension $F$ stretches a wire by $\dd x$. Work = force × distance moved, so $\dbar W=$ [[$F\,\dd x$]].",
     r"A force $F$ stretches a wire by $\dd x$. The work done on the wire is …", r"$F\,\dd x$", [r"$F/\dd x$", r"$x\,\dd F$"], r"Force times distance."),
  st(2, r"**Compressing a gas.** A piston of area $A$ is pushed in slowly by $\dd x$ against a pressure $p$. Then $F=pA$ and $\dbar W=pA\,\dd x$. The volume falls, $\dd V=-A\,\dd x$, so $$\dbar W=-p\,\dd V$$ The minus sign makes the work done on the gas positive when it is compressed.",
     r"$F=pA$ and $\dd V=-A\,\dd x$. So $F\,\dd x$ becomes …", r"$-p\,\dd V$", [r"$p\,\dd V$", r"$-V\,\dd p$"], r"$A\,\dd x=-\dd V$."),
  st(2, r"**Reversible changes only.** We assumed that the force is exactly $pA$ and that the gas has one uniform pressure. With friction or rapid motion a larger force is needed, and the extra work is dissipated as heat, so $\dbar W>-p\,\dd V$. The first law $\dd U=\dbar Q+\dbar W$ itself [[always]] holds.",
     r"A piston is pushed in fast, against friction. The work you do is …", r"greater than $-p\,\dd V$", [r"less than $-p\,\dd V$", r"exactly $-p\,\dd V$"], r"You must push harder than $pA$."),
], fig='timeline', covers=['S21', 'P20'])

# ───────────────────────── Topic f: heat capacities from the first law ─────────────────────────
S(22, 'f', r"Show that $C_V = (\partial U/\partial T)_V$.", [
  r"The first law for a gas, with $\dbar W=-p\,\dd V$, is $\dd U=\dbar Q-p\,\dd V$, so $\dbar Q=$ [[$\dd U+p\,\dd V$]].",
  r"At constant volume $\dd V=$ [[0]]. No work is done, so $\dbar Q=\dd U$.",
  r"Dividing by the temperature rise at constant $V$: $C_V=\left(\dfrac{\partial Q}{\partial T}\right)_V=\left(\dfrac{\partial U}{\partial T}\right)_V$.",
])

S(23, 'f', r"Is the relation $\dd U = C_V\,\dd T$ valid for all gases? Justify your answer mathematically starting from $U = U(T,V)$.", [
  r"**No.** From $U=U(T,V)$: $\dd U=\left(\dfrac{\partial U}{\partial T}\right)_V\dd T+\left(\dfrac{\partial U}{\partial V}\right)_T\dd V=C_V\,\dd T+\left(\dfrac{\partial U}{\partial V}\right)_T\dd V$.",
  r"For an [[ideal]] gas $U$ depends only on $T$, so $\left(\dfrac{\partial U}{\partial V}\right)_T=0$ and $\dd U=C_V\,\dd T$ for every process.",
  r"In a real gas the molecules exert [[forces]] on one another, so $U$ also depends on their separation and hence on $V$. Then $\left(\dfrac{\partial U}{\partial V}\right)_T\neq0$ and $\dd U\neq C_V\,\dd T$, except when $V$ is constant.",
], fig='realgas')

S(24, 'f', r"Show that for an ideal gas $(\partial U/\partial V)_T = 0$, and explain why $\dd U = C_V\,\dd T$ holds for it.", [
  r"In an ideal gas there are no intermolecular forces, so there is no potential energy. $U$ is just the total [[kinetic]] energy of the molecules, which depends only on $T$ (for example $U=\tfrac32Nk_BT$ for a monatomic gas).",
  r"Changing $V$ at constant $T$ does not change this energy: $U=U(T)$ only, so $\left(\dfrac{\partial U}{\partial V}\right)_T=$ [[0]].",
  r"Then $\dd U=\left(\dfrac{\partial U}{\partial T}\right)_V\dd T+\left(\dfrac{\partial U}{\partial V}\right)_T\dd V=C_V\,\dd T+0$. So $\dd U=C_V\,\dd T$ in any process, even one in which the volume changes.",
], fig='realgas')

same(25, 'f', r"Is the relation $\dd U = C_V\,\dd T$ valid for all gases? Justify your answer mathematically starting from $U = U(T,V)$.", 'S23',
     r"No. This repeats A23: $\dd U=C_V\,\dd T+(\partial U/\partial V)_T\,\dd V$, and the last term is zero only for an ideal gas (or at constant $V$).")

S(26, 'f', r"Define the adiabatic index $\gamma$. Calculate its numerical value for an ideal monatomic gas given that its internal energy per mole is $U = (3/2)RT$.", [
  r"The adiabatic index is the ratio of the heat capacities: $\gamma=$ [[$C_p/C_V$]].",
  r"$C_V=\left(\dfrac{\partial U}{\partial T}\right)_V=\tfrac32R$, and for one mole of ideal gas $C_p=C_V+R=$ [[$\tfrac52R$]].",
  r"$\gamma=\dfrac{5R/2}{3R/2}=\dfrac53\approx$ [[1.67]].",
], fig='ladder')

L('P13', 'f', r"Derive $C_p - C_V = [\,(\partial U/\partial V)_T + p\,]\,(\partial V/\partial T)_p$. Hence show that $C_p - C_V = R$ for one mole of an ideal gas.", [
  st(1, r"Take $U=U(T,V)$: [[$$\dd U=\left(\frac{\partial U}{\partial T}\right)_V\dd T+\left(\frac{\partial U}{\partial V}\right)_T\dd V$$]]",
     r"Treat $U$ as a function of $T$ and $V$. What is $\dd U$?", r"$\left(\frac{\partial U}{\partial T}\right)_V\dd T+\left(\frac{\partial U}{\partial V}\right)_T\dd V$", [r"$\left(\frac{\partial U}{\partial T}\right)_V\dd V+\left(\frac{\partial U}{\partial V}\right)_T\dd T$", r"$\left(\frac{\partial U}{\partial T}\right)_V\dd T$ only"], r"One term for each variable, each with its own differential."),
  st(1, r"The first law $\dd U=\dbar Q-p\,\dd V$ gives $\dbar Q=$ [[$\dd U+p\,\dd V$]], so $$\dbar Q=\left(\frac{\partial U}{\partial T}\right)_V\dd T+\left[\left(\frac{\partial U}{\partial V}\right)_T+p\right]\dd V$$",
     r"From $\dd U=\dbar Q-p\,\dd V$, what is $\dbar Q$?", r"$\dd U+p\,\dd V$", [r"$\dd U-p\,\dd V$", r"$p\,\dd V-\dd U$"], r"Move $-p\,\dd V$ to the other side."),
  st(1, r"**Constant volume,** $\dd V=0$: $C_V=\left(\dfrac{\partial Q}{\partial T}\right)_V=$ [[$\left(\dfrac{\partial U}{\partial T}\right)_V$]].",
     r"Set $\dd V=0$ and divide by $\dd T$. What is $C_V$?", r"$\left(\frac{\partial U}{\partial T}\right)_V$", [r"$\left(\frac{\partial U}{\partial V}\right)_T$", r"$p\left(\frac{\partial V}{\partial T}\right)_p$"], r"Only the first term survives."),
  st(1, r"**Constant pressure:** divide by $\dd T$ with [[$p$ fixed]], then subtract $C_V$: $$C_p=\left(\frac{\partial U}{\partial T}\right)_V+\left[\left(\frac{\partial U}{\partial V}\right)_T+p\right]\left(\frac{\partial V}{\partial T}\right)_p$$ $$C_p-C_V=\left[\left(\frac{\partial U}{\partial V}\right)_T+p\right]\left(\frac{\partial V}{\partial T}\right)_p$$",
     r"Now divide by $\dd T$ at constant pressure. What does $\dd V/\dd T$ become?", r"$\left(\frac{\partial V}{\partial T}\right)_p$", [r"$\left(\frac{\partial V}{\partial T}\right)_V$", r"$\left(\frac{\partial p}{\partial T}\right)_V$"], r"The small letter shows what is held constant."),
  st(1, r"**Ideal gas.** $U$ depends only on $T$, so $\left(\dfrac{\partial U}{\partial V}\right)_T=$ [[0]] and $C_p-C_V=p\left(\dfrac{\partial V}{\partial T}\right)_p$.",
     r"For an ideal gas, what is $\left(\frac{\partial U}{\partial V}\right)_T$?", r"$0$", [r"$p$", r"$R$"], r"No forces between molecules, so $U$ does not care about $V$."),
  st(1, r"For one mole $V=RT/p$, so $\left(\dfrac{\partial V}{\partial T}\right)_p=$ [[$R/p$]] and $$C_p-C_V=p\cdot\frac Rp=R$$",
     r"One mole: $V=RT/p$. What is $\left(\frac{\partial V}{\partial T}\right)_p$?", r"$R/p$", [r"$-RT/p^2$", r"$R/V$"], r"Hold $p$ constant and differentiate with respect to $T$."),
], fig='cvcp', first=True)

L('P14', 'f', r"Show that $C_V = (3/2)R$, $C_p = (5/2)R$ and $\gamma = 5/3$ for an ideal monatomic gas.", [
  st(1, r"**Energy per molecule.** A monatomic molecule has only translational kinetic energy: on average $\tfrac12k_BT$ for each of [[three]] directions, or $\tfrac32k_BT$ in total.",
     r"In how many independent directions can a single atom move?", r"3", [r"5", r"6"], r"$x$, $y$ and …"),
  st(1, r"**One mole:** $U=N_A\times\tfrac32k_BT=$ [[$\tfrac32RT$]], because $N_Ak_B=R$.",
     r"Multiply by $N_A$. What is $U$ for one mole?", r"$\tfrac32RT$", [r"$\tfrac52RT$", r"$\tfrac32k_BT$"], r"$N_Ak_B=R$."),
  st(1, r"$C_V=\left(\dfrac{\partial U}{\partial T}\right)_V=$ [[$\tfrac32R$]] $\approx12.5\ \mathrm{J\,K^{-1}\,mol^{-1}}$.",
     r"Differentiate with respect to $T$. What is $C_V$?", r"$\tfrac32R$", [r"$\tfrac32RT$", r"$\tfrac34RT^2$"], r"$U$ is linear in $T$."),
  st(2, r"For one mole of ideal gas $C_p-C_V=$ [[$R$]], so $C_p=\tfrac32R+R=$ [[$\tfrac52R$]] $\approx20.8\ \mathrm{J\,K^{-1}\,mol^{-1}}$.",
     r"How do you get $C_p$ from $C_V$?", r"Add $R$", [r"Subtract $R$", r"Multiply by $R$"], r"$C_p$ is the bigger one."),
  st(1, r"$\gamma=\dfrac{C_p}{C_V}=\dfrac{5R/2}{3R/2}=$ [[$\dfrac53$]] $\approx1.67$.",
     r"So what is $\gamma=C_p/C_V$?", r"$\tfrac53$", [r"$\tfrac35$", r"$\tfrac75$"], r"$\gamma$ is always greater than 1."),
], fig='ladder')

L('P15', 'f', r"For an ideal gas, show that $C_V = R/(\gamma - 1)$ and $C_p = \gamma R/(\gamma - 1)$. Hence find the internal energy per unit volume, $u = p/(\gamma - 1)$.", [
  st(1, r"By definition $\gamma=C_p/C_V$, so $C_p=$ [[$\gamma C_V$]].",
     r"Write $C_p$ in terms of $\gamma$.", r"$\gamma C_V$", [r"$C_V/\gamma$", r"$\gamma+C_V$"], r"$\gamma=C_p/C_V$."),
  st(1, r"Put this into $C_p-C_V=R$ (one mole): $(\gamma-1)C_V=R$, so $C_V=$ [[$\dfrac{R}{\gamma-1}$]].",
     r"Substitute into $C_p-C_V=R$. What is $C_V$?", r"$\dfrac{R}{\gamma-1}$", [r"$\dfrac{R}{\gamma+1}$", r"$R(\gamma-1)$"], r"Take out the common factor $C_V$."),
  st(1, r"$C_p=\gamma C_V=$ [[$\dfrac{\gamma R}{\gamma-1}$]].",
     r"So $C_p$ is …", r"$\dfrac{\gamma R}{\gamma-1}$", [r"$\dfrac{R}{\gamma(\gamma-1)}$", r"$\dfrac{(\gamma-1)R}{\gamma}$"], r"Multiply $C_V$ by $\gamma$."),
  st(1, r"**Energy per mole.** For an ideal gas $\dd U=C_V\,\dd T$, so (with $U=0$ at $T=0$) $U=$ [[$C_VT$]] $=\dfrac{RT}{\gamma-1}$.",
     r"For an ideal gas $\dd U=C_V\,\dd T$. So $U$ per mole is …", r"$C_VT$", [r"$C_pT$", r"$RT$"], r"Integrate from $T=0$."),
  st(1, r"For one mole $RT=$ [[$pV$]], so $U=\dfrac{pV}{\gamma-1}$.",
     r"For one mole, what can replace $RT$?", r"$pV$", [r"$p/V$", r"$V/p$"], r"The ideal gas law."),
  st(1, r"**Per unit volume:** $u=\dfrac UV=$ [[$\dfrac{p}{\gamma-1}$]]. For a monatomic gas ($\gamma=\tfrac53$) this is $u=\tfrac32p$.",
     r"Divide by $V$. What is $u$?", r"$\dfrac{p}{\gamma-1}$", [r"$\dfrac{pV^2}{\gamma-1}$", r"$p(\gamma-1)$"], r"The $V$ cancels."),
])

L('E6', 'f', r"Starting from the first law, derive expressions for $C_V$ and $C_p$. Show that $C_p - C_V = R$ for an ideal gas. Obtain $C_V$, $C_p$ and $\gamma$ for a monatomic ideal gas, and the internal energy per mole and per unit volume in terms of $\gamma$.", [
  st(1, r"**First law for a gas:** $\dbar Q=$ [[$\dd U+p\,\dd V$]]. With $U=U(T,V)$, $$\dbar Q=\left(\frac{\partial U}{\partial T}\right)_V\dd T+\left[\left(\frac{\partial U}{\partial V}\right)_T+p\right]\dd V$$",
     r"Expand $\dd U$ and add $p\,\dd V$. What multiplies $\dd V$?", r"$\left(\frac{\partial U}{\partial V}\right)_T+p$", [r"$\left(\frac{\partial U}{\partial V}\right)_T-p$", r"$p$ only"], r"$\dd U$ has a $\dd V$ term of its own."),
  st(1, r"**At constant $V$** ($\dd V=0$): $C_V=\left(\dfrac{\partial Q}{\partial T}\right)_V=$ [[$\left(\dfrac{\partial U}{\partial T}\right)_V$]].",
     r"Which term survives at constant volume?", r"The $\dd T$ term", [r"The $\dd V$ term", r"Neither term"], r"$\dd V=0$."),
  st(1, r"**At constant $p$** the gas also [[expands]], which adds a second term: $$C_p=\left(\frac{\partial Q}{\partial T}\right)_p=\left(\frac{\partial U}{\partial T}\right)_V+\left[\left(\frac{\partial U}{\partial V}\right)_T+p\right]\left(\frac{\partial V}{\partial T}\right)_p$$",
     r"At constant pressure there is an extra term. It contains …", r"$\left(\frac{\partial V}{\partial T}\right)_p$", [r"$\left(\frac{\partial p}{\partial T}\right)_V$", r"$\left(\frac{\partial T}{\partial p}\right)_V$"], r"How the volume grows on heating at fixed $p$."),
  st(2, r"**Ideal gas.** There are no intermolecular forces, so $U$ depends only on $T$ and $\left(\dfrac{\partial U}{\partial V}\right)_T=$ [[0]]. For one mole $V=RT/p$, so $\left(\dfrac{\partial V}{\partial T}\right)_p=R/p$. Subtracting, $$C_p-C_V=p\cdot\frac Rp=R$$",
     r"For one mole of ideal gas, $p\left(\frac{\partial V}{\partial T}\right)_p$ equals …", r"$R$", [r"$RT$", r"$R/p$"], r"Differentiate $V=RT/p$, then multiply by $p$."),
  st(1, r"**Monatomic gas.** $U=\tfrac32RT$ per mole, so $C_V=$ [[$\tfrac32R$]] and $C_p=C_V+R=$ [[$\tfrac52R$]].",
     r"Monatomic gas, one mole: $C_V$ and $C_p$ are …", r"$\tfrac32R$ and $\tfrac52R$", [r"$\tfrac52R$ and $\tfrac32R$", r"$\tfrac52R$ and $\tfrac72R$"], r"$U=\tfrac32RT$, and $C_p$ is larger by $R$."),
  st(1, r"$\gamma=\dfrac{C_p}{C_V}=\dfrac{5R/2}{3R/2}=$ [[$\dfrac53$]].",
     r"So $\gamma$ is …", r"$\tfrac53$", [r"$\tfrac35$", r"$\tfrac75$"], r"The bigger over the smaller."),
  st(1, r"**In terms of $\gamma$.** $C_p=\gamma C_V$ and $C_p-C_V=R$ give $C_V=$ [[$\dfrac{R}{\gamma-1}$]] and $C_p=\dfrac{\gamma R}{\gamma-1}$.",
     r"Solve $C_p=\gamma C_V$ and $C_p-C_V=R$ for $C_V$.", r"$\dfrac{R}{\gamma-1}$", [r"$\dfrac{\gamma R}{\gamma-1}$", r"$\dfrac{R}{\gamma}$"], r"$(\gamma-1)C_V=R$."),
  st(1, r"**Energy per mole:** $U=C_VT=$ [[$\dfrac{RT}{\gamma-1}$]] (taking $U=0$ at $T=0$).",
     r"So the energy per mole is …", r"$\dfrac{RT}{\gamma-1}$", [r"$\dfrac{\gamma RT}{\gamma-1}$", r"$(\gamma-1)RT$"], r"$C_V$ times $T$."),
  st(1, r"**Energy per unit volume:** since $RT=$ [[$pV$]], $u=\dfrac UV=\dfrac{p}{\gamma-1}$.",
     r"And the energy per unit volume?", r"$\dfrac{p}{\gamma-1}$", [r"$\dfrac{p}{\gamma}$", r"$\dfrac{pV}{\gamma-1}$"], r"Use $RT=pV$, then divide by $V$."),
], fig='ladder', covers=['S22', 'S24', 'S26', 'P13', 'P14', 'P15'])

# ───────────────────────── Topic g: reversible, isothermal and adiabatic processes ─────────────────────────
S(27, 'g', r"What is a quasistatic process? Give two conditions for a process to be reversible.", [
  r"A quasistatic process is carried out so slowly that the system stays very close to [[equilibrium]] at every stage, so $p$, $V$ and $T$ are well defined throughout.",
  r"**Condition 1:** the process must be [[quasistatic]], with only infinitesimal differences of pressure and temperature between the system and its surroundings.",
  r"**Condition 2:** there must be no [[friction]] or other dissipation (no hysteresis).",
], fig='quasi')

S(28, 'g', r"What is a quasistatic process? Explain why rapid expansion or compression of a gas is irreversible, whereas a sufficiently slow process can be treated as reversible.", [
  r"A quasistatic process is one carried out so slowly that the system passes through a series of [[equilibrium]] states.",
  r"**Rapid change:** the gas near the piston is squeezed or rarefied before the rest can respond. Pressure and temperature become [[non-uniform]], and sound waves and turbulence are set up and die away as heat. Reversing the piston does not undo this.",
  r"**Slow change:** the gas has time to stay in equilibrium, and an [[infinitesimal]] change in the applied force reverses the motion, so the gas goes back through the same states. If there is also no friction, the process is reversible.",
], fig='quasi')

S(29, 'g', r"Define isothermal, adiathermal and adiabatic changes.", [
  r"**Isothermal:** a change at constant [[temperature]], $\Delta T=0$. (For an ideal gas $\Delta U=0$ as well.)",
  r"**Adiathermal:** a change with no flow of [[heat]], $\Delta Q=0$. The system is thermally isolated.",
  r"**Adiabatic:** a change that is both adiathermal and [[reversible]]. For an ideal gas it obeys $pV^{\gamma}=$ constant.",
], fig='three')

S(30, 'g', r"Why do adiabats have a steeper slope than isotherms on a $p$–$V$ diagram?", [
  r"**Isotherm:** $pV=$ constant, so $\left(\dfrac{\dd p}{\dd V}\right)_{\rm iso}=-\dfrac pV$. **Adiabat:** $pV^{\gamma}=$ constant, so $\left(\dfrac{\dd p}{\dd V}\right)_{\rm ad}=$ [[$-\gamma\dfrac pV$]].",
  r"Since $\gamma=C_p/C_V>1$, the adiabat through any point is $\gamma$ times [[steeper]] than the isotherm.",
  r"**Physical reason:** in an adiabatic expansion no heat comes in, so the gas [[cools]] as it does work. Its pressure falls because $V$ increases and also because $T$ decreases.",
], fig='adiabats')

L('P16', 'g', r"One mole of ideal gas expands isothermally from $V_1$ to $V_2$ at $T_0$. Explain why $U$ does not change. Calculate the work done by the gas and the heat absorbed.", [
  st(1, r"**Why $U$ is unchanged.** The internal energy of an ideal gas depends only on [[temperature]]: $\dd U=C_V\,\dd T$. Here $T=T_0$ throughout, so $\Delta U=0$.",
     r"The internal energy of an ideal gas depends only on …", r"temperature", [r"volume", r"pressure"], r"There are no forces between the molecules."),
  st(1, r"**First law:** $0=\dbar Q+\dbar W$, so $\dbar Q=-\dbar W=p\,\dd V$. The heat absorbed equals the work done [[by the gas]].",
     r"With $\dd U=0$, what is $\dbar Q$?", r"$+p\,\dd V$", [r"$-p\,\dd V$", r"$0$"], r"$\dbar W=-p\,\dd V$ is the work done on the gas."),
  st(1, r"For one mole at temperature $T_0$, $p=$ [[$\dfrac{RT_0}{V}$]].",
     r"Write $p$ in terms of $V$ for one mole.", r"$RT_0/V$", [r"$RT_0V$", r"$V/(RT_0)$"], r"$pV=RT_0$."),
  st(1, r"**Work done by the gas** (reversible expansion): $$W=\int_{V_1}^{V_2}p\,\dd V=RT_0\int_{V_1}^{V_2}\frac{\dd V}{V}=RT_0\ln\frac{V_2}{V_1}$$",
     r"What is $\int \dd V/V$ from $V_1$ to $V_2$?", r"$\ln(V_2/V_1)$", [r"$V_2-V_1$", r"$1/V_1-1/V_2$"], r"The integral of $1/x$."),
  st(1, r"**Heat absorbed:** $\Delta Q=$ [[$RT_0\ln(V_2/V_1)$]]. It is positive because $V_2>V_1$.",
     r"What is the sign of $\Delta Q$ in the expansion?", r"Positive, because $V_2>V_1$", [r"Negative, because the gas cools", r"Zero, because $T$ is constant"], r"Something must replace the energy that leaves as work."),
  st(1, r"All the heat taken in leaves as work. On a $p$–$V$ diagram it is the [[area]] under the isotherm between $V_1$ and $V_2$.",
     r"On a $p$–$V$ diagram, what represents this work?", r"The area under the isotherm", [r"The slope of the isotherm", r"The height of the isotherm"], r"$\int p\,\dd V$."),
], fig='isotherm')

L('P17', 'g', r"Derive $TV^{(\gamma-1)}$ = constant for a reversible adiabatic process in an ideal gas. Then deduce $T \propto p^{(1-1/\gamma)}$.", [
  st(1, r"**Set-up.** Adiabatic: $\dbar Q=0$, so $\dd U=\dbar W$. Reversible: $\dbar W=-p\,\dd V$. Ideal gas: $\dd U=C_V\,\dd T$. Hence [[$$C_V\,\dd T=-p\,\dd V$$]]",
     r"No heat flows. What does the first law become for an ideal gas?", r"$C_V\,\dd T=-p\,\dd V$", [r"$C_V\,\dd T=+p\,\dd V$", r"$C_V\,\dd T=0$"], r"The gas cools when it expands."),
  st(1, r"For one mole put $p=$ [[$RT/V$]] and separate the variables: $$\frac{\dd T}{T}=-\frac{R}{C_V}\,\frac{\dd V}{V}$$",
     r"Replace $p$ by …", r"$RT/V$", [r"$RV/T$", r"$RTV$"], r"One mole of ideal gas."),
  st(1, r"$\dfrac{R}{C_V}=\dfrac{C_p-C_V}{C_V}=$ [[$\gamma-1$]].",
     r"$R/C_V=(C_p-C_V)/C_V$ = ?", r"$\gamma-1$", [r"$\gamma$", r"$1-\gamma$"], r"Divide each term by $C_V$."),
  st(1, r"Integrate: $\ln T=-(\gamma-1)\ln V+\text{constant}$, so [[$$TV^{\gamma-1}=\text{constant}$$]]",
     r"Integrate $\dd T/T=-(\gamma-1)\,\dd V/V$. What stays constant?", r"$\ln T+(\gamma-1)\ln V$", [r"$\ln T-(\gamma-1)\ln V$", r"$T+(\gamma-1)V$"], r"Bring the $V$ term to the left."),
  st(1, r"**In terms of $p$.** Since $V=RT/p\propto T/p$, $\;T\left(\dfrac Tp\right)^{\gamma-1}=$ constant, that is, [[$T^{\gamma}p^{1-\gamma}$]] $=$ constant.",
     r"Put $V\propto T/p$ into $TV^{\gamma-1}$. What is constant?", r"$T^{\gamma}p^{1-\gamma}$", [r"$T^{\gamma}p^{\gamma-1}$", r"$T^{1-\gamma}p^{\gamma}$"], r"$p$ is in the denominator."),
  st(1, r"So $T^{\gamma}\propto p^{\gamma-1}$. Taking the [[$\gamma$-th root]], $$T\propto p^{(\gamma-1)/\gamma}=p^{\,1-1/\gamma}$$",
     r"$T^{\gamma}\propto p^{\gamma-1}$. So $T$ goes as $p$ to the power …", r"$1-\tfrac1\gamma$", [r"$1+\tfrac1\gamma$", r"$\gamma-1$"], r"Divide the power by $\gamma$."),
], fig='adiabats', first=True)

L('P18', 'g', r"One mole of an ideal monatomic gas at 300 K expands reversibly and adiabatically to twice its volume. Find the final temperature and the work done by the gas. Take $R = 8.31\ \mathrm{J\,mol^{-1}\,K^{-1}}$.", [
  st(1, r"**Which law.** Reversible and adiabatic, so $TV^{\gamma-1}=$ constant. For a monatomic gas $\gamma=\tfrac53$, so $\gamma-1=$ [[$\tfrac23$]].",
     r"For a monatomic gas, what is $\gamma-1$?", r"$\tfrac23$", [r"$\tfrac53$", r"$\tfrac25$"], r"$\gamma=\tfrac53$."),
  st(1, r"$T_2=T_1\left(\dfrac{V_1}{V_2}\right)^{\gamma-1}=300\times$ [[$\left(\tfrac12\right)^{2/3}$]].",
     r"The volume doubles. What multiplies 300 K?", r"$\left(\tfrac12\right)^{2/3}$", [r"$2^{2/3}$", r"$\tfrac12$"], r"The gas must cool, so the factor is less than 1."),
  st(1, r"$T_2=300\times0.630\approx$ [[189 K]].",
     r"$\left(\tfrac12\right)^{2/3}=0.630$. So what is $T_2$ in kelvin?", r"189", [], r"300 × 0.63.", n=[188, 190]),
  st(1, r"**Work.** Here $Q=0$, so the work done by the gas equals the fall in its internal energy: $W=-\Delta U=$ [[$C_V(T_1-T_2)$]].",
     r"$Q=0$. The work done by the gas is …", r"$C_V(T_1-T_2)$", [r"$C_p(T_1-T_2)$", r"$RT_1\ln2$"], r"The energy can come only from $U$."),
  st(1, r"With $C_V=\tfrac32R=12.47\ \mathrm{J\,K^{-1}\,mol^{-1}}$, $W=12.47\times(300-189)\approx$ [[$1.38\times10^{3}$ J]].",
     r"12.47 × 111 = ? (J)", r"1384", [], r"A little more than 12.5 × 110 = 1375.", n=[1370, 1395]),
  st(1, r"The gas cools by 111 K because it does 1.38 kJ of work at the expense of its own [[internal energy]].",
     r"Where did the energy for this work come from?", r"The internal energy of the gas", [r"Heat from the surroundings", r"The walls of the container"], r"No heat was allowed in."),
], fig='adiabats', first=True)

L('P19', 'g', r"Explain why a reversible process need not be free of heat exchange, but must be free of friction. Give an example of an irreversible process.", [
  st(1, r"**Reversible** means that an infinitesimal change in the conditions reverses the process, and that both the system and its surroundings can be returned to their starting states. It must be [[quasistatic]] and free of dissipation.",
     r"What does reversible mean?", r"System and surroundings can both be restored", [r"No heat is exchanged", r"The process is very fast"], r"You can run it backwards and leave no trace."),
  st(1, r"**Heat exchange is allowed.** If the system and a reservoir differ in temperature by only an [[infinitesimal]] amount, heat flows very slowly, and a tiny change of temperature reverses the flow.",
     r"When can heat flow reversibly?", r"Across an infinitesimal temperature difference", [r"Across a large temperature difference", r"Never"], r"A tiny change must be enough to reverse the flow."),
  st(1, r"*Example:* a slow isothermal expansion of an ideal gas absorbs $RT\ln(V_2/V_1)$ per mole from a reservoir. A slow compression back to $V_1$ returns exactly the [[same]] heat.",
     r"Which process absorbs heat and is still reversible?", r"A slow isothermal expansion", [r"A free expansion into vacuum", r"Stirring water with a paddle"], r"It stays in equilibrium with a reservoir."),
  st(1, r"**Friction is not allowed.** Friction turns work into heat whichever way the motion goes. Reversing the motion does not turn that heat back into work; it only produces [[more heat]]. The starting state cannot be restored.",
     r"Reverse the motion of a rubbing piston. What does friction do?", r"It produces more heat", [r"It gives the work back", r"It cools the gas"], r"Friction opposes motion in both directions."),
  st(1, r"**No heat flow is not enough either.** Joule’s paddle-wheel vessel is thermally isolated ($Q=0$), yet the process is [[irreversible]]: the water never cools down and lifts the weights back up.",
     r"In Joule’s experiment $Q=0$. Is it reversible?", r"No: the water never lifts the weights back", [r"Yes: no heat flows", r"Yes: energy is conserved"], r"Imagine the film run backwards."),
  st(1, r"**Examples of irreversible processes:** the free expansion of a gas into a [[vacuum]], heat flow across a finite temperature difference, the mixing of hot and cold water.",
     r"Which of these is irreversible?", r"A gas expanding freely into a vacuum", [r"A slow, frictionless compression", r"A slow isothermal expansion"], r"Which one never happens in reverse by itself?"),
], fig='quasi', first=True)

L('E7', 'g', r"Define quasistatic and reversible processes and discuss the role of friction and fast processes. Then derive the heat absorbed in a reversible isothermal expansion of an ideal gas, $\Delta Q = RT\ln(V_2/V_1)$, and show that $U$ is unchanged.", [
  st(1, r"**Quasistatic:** a process carried out so slowly that the system stays very close to [[equilibrium]] throughout, so $p$, $V$ and $T$ are defined at every stage.",
     r"In a quasistatic process the system is always …", r"very close to equilibrium", [r"thermally isolated", r"at constant volume"], r"It is given time to settle at every stage."),
  st(1, r"**Reversible:** an infinitesimal change in the conditions reverses the process, and both system and surroundings can be restored. It must be quasistatic and have no [[friction]] or other dissipation.",
     r"Quasistatic plus what makes a process reversible?", r"No friction or other dissipation", [r"No heat exchange", r"No change of volume"], r"What wastes work in both directions?"),
  st(1, r"**Role of friction.** Friction turns work into heat in both directions of motion, so reversing the motion does not recover the work. A slow process with friction is quasistatic but [[not reversible]].",
     r"A piston moves very slowly but rubs against the wall. The process is …", r"quasistatic but not reversible", [r"reversible but not quasistatic", r"both quasistatic and reversible"], r"Slow is not enough."),
  st(1, r"**Fast processes** take the gas out of equilibrium. Pressure and temperature differ from place to place, and sound waves and turbulence are set up and die away as heat. Reversing the piston cannot undo this.",
     r"Why is a sudden compression irreversible?", r"The gas is thrown out of equilibrium", [r"The gas loses molecules", r"No work is done on it"], r"The gas near the piston is squeezed first."),
  st(1, r"**The expansion.** Keep the gas in contact with a [[reservoir]] at temperature $T$ and lower the external pressure very slowly, so that it expands from $V_1$ to $V_2$ at constant $T$. Heat flows in reversibly.",
     r"How is the gas kept at temperature $T$ while it expands?", r"By contact with a heat reservoir at $T$", [r"By wrapping it in insulation", r"By a very fast expansion"], r"Heat has to come in as work goes out."),
  st(1, r"**$U$ is unchanged.** For an ideal gas $\dd U=C_V\,\dd T$. Here $\dd T=0$, so $\Delta U=$ [[0]].",
     r"Why does $U$ stay the same?", r"$U$ depends only on $T$, which is constant", [r"No heat enters the gas", r"No work is done by the gas"], r"Heat does enter and work is done, yet $U$ stays put."),
  st(1, r"**First law:** $\dbar Q=\dd U-\dbar W=$ [[$p\,\dd V$]], since the change is reversible and $\dbar W=-p\,\dd V$.",
     r"So the heat absorbed in a small step is …", r"$p\,\dd V$", [r"$-p\,\dd V$", r"$C_V\,\dd T$"], r"$\dd U=0$."),
  st(2, r"For one mole $p=RT/V$, so $$\Delta Q=\int_{V_1}^{V_2}\frac{RT}{V}\,\dd V=RT\ln\frac{V_2}{V_1}$$",
     r"Put $p=RT/V$ and integrate from $V_1$ to $V_2$.", r"$RT\ln(V_2/V_1)$", [r"$RT(V_2-V_1)$", r"$RT\ln(V_1/V_2)$"], r"$\int\dd V/V$, with the final volume on top."),
  st(1, r"$\Delta Q>0$ because $V_2>V_1$. All the heat absorbed leaves as [[work]] done by the gas. A slow compression back to $V_1$ returns the same heat, as expected for a reversible process.",
     r"Where does the absorbed heat end up?", r"As work done by the gas", [r"As internal energy of the gas", r"As heat in the piston"], r"$\Delta U=0$."),
], fig='isotherm', covers=['S27', 'S28', 'P16', 'P19'])

L('E8', 'g', r"Derive the relations $TV^{(\gamma-1)}$, $p^{(1-\gamma)}T^{\gamma}$ and $pV^{\gamma}$ = constant for a reversible adiabatic process of an ideal gas. Sketch isotherms and adiabats on a $p$–$V$ diagram and explain why adiabats are steeper. Compare the work and heat in isothermal and adiabatic expansions.", [
  st(1, r"**Set-up.** Adiabatic: $\dbar Q=0$. Reversible: $\dbar W=-p\,\dd V$. Ideal gas: $\dd U=C_V\,\dd T$. So for one mole [[$$C_V\,\dd T=-p\,\dd V=-\frac{RT}{V}\,\dd V$$]]",
     r"Start from the first law with $\dbar Q=0$. What do you get?", r"$C_V\,\dd T=-\dfrac{RT}{V}\,\dd V$", [r"$C_V\,\dd T=\dfrac{RT}{V}\,\dd V$", r"$C_p\,\dd T=-\dfrac{RT}{V}\,\dd V$"], r"$\dd U=\dbar W=-p\,\dd V$."),
  st(2, r"Separate the variables, use $R/C_V=(C_p-C_V)/C_V=$ [[$\gamma-1$]], and integrate: $$\frac{\dd T}{T}=-(\gamma-1)\frac{\dd V}{V}\quad\Rightarrow\quad TV^{\gamma-1}=\text{constant}$$",
     r"$\dd T/T=-(\gamma-1)\,\dd V/V$ integrates to …", r"$TV^{\gamma-1}=$ constant", [r"$TV^{1-\gamma}=$ constant", r"$TV^{\gamma}=$ constant"], r"$\ln T+(\gamma-1)\ln V$ is constant."),
  st(1, r"Put $V\propto$ [[$T/p$]]: $T\,(T/p)^{\gamma-1}=$ constant, so $p^{1-\gamma}T^{\gamma}=$ constant.",
     r"To bring in $p$, replace $V$ by something proportional to …", r"$T/p$", [r"$pT$", r"$p/T$"], r"$V=RT/p$."),
  st(1, r"Put $T\propto$ [[$pV$]]: $pV\cdot V^{\gamma-1}=$ constant, so $pV^{\gamma}=$ constant.",
     r"To remove $T$, use $T\propto pV$. What do you get?", r"$pV^{\gamma}=$ constant", [r"$pV=$ constant", r"$pV^{\gamma-1}=$ constant"], r"$V\cdot V^{\gamma-1}=V^{\gamma}$."),
  st(1, r"**Sketch.** The isotherms are the hyperbolas $pV=$ constant. The adiabats, $pV^{\gamma}=$ constant, cut across them and fall more [[steeply]].",
     r"In the sketch, how do the adiabats cross the isotherms?", r"They fall more steeply", [r"They fall less steeply", r"They never cross"], r"$\gamma>1$."),
  st(1, r"**Slopes at a point.** Isotherm: $\dfrac{\dd p}{\dd V}=-\dfrac pV$. Adiabat: $\dfrac{\dd p}{\dd V}=-\gamma\dfrac pV$. Since $\gamma>1$, the adiabat is [[$\gamma$]] times steeper.",
     r"What is the slope of the adiabat $pV^{\gamma}=$ constant?", r"$-\gamma p/V$", [r"$-p/V$", r"$-p/(\gamma V)$"], r"Take logs: $\ln p+\gamma\ln V$ is constant."),
  st(1, r"**Why.** In an adiabatic expansion no heat comes in, so the gas [[cools]] as it does work. Its pressure falls because $V$ rises and also because $T$ falls.",
     r"Why does the pressure fall faster on an adiabat?", r"The gas also cools", [r"The gas also gains heat", r"The gas loses molecules"], r"The energy for the work must come from somewhere."),
  st(1, r"**Isothermal expansion:** $\Delta T=0$ and $\Delta U=0$. The heat absorbed equals the work done by the gas, [[$RT\ln(V_2/V_1)$]].",
     r"In an isothermal expansion the work done by the gas is paid for by …", r"heat from the reservoir", [r"the internal energy of the gas", r"nothing: no work is done"], r"$\Delta U=0$."),
  st(1, r"**Adiabatic expansion:** $\Delta Q=$ [[0]]. The work done by the gas, $C_V(T_1-T_2)=\dfrac{p_1V_1-p_2V_2}{\gamma-1}$, comes from its internal energy, so it cools. From the same start to the same $V_2$, the isothermal expansion does more work, because the isotherm lies above the adiabat.",
     r"Same start, same final volume. Which expansion does more work?", r"The isothermal one", [r"The adiabatic one", r"Both do the same"], r"Compare the areas under the two curves."),
], fig='adiabats', first=True, covers=['S30', 'P17'])
