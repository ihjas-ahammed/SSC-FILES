# Week 1 · Day 2 readings

Each reading starts with its questions (printed by the builder from the index), then teaches everything they need. The answers to each topic's checks come at the end of the next topic; the last topic's answers come after Practice.

## Ordinary derivatives, the gradient and the del operator
@ Electrodynamics I: E4, E5

### How fast does a function change?

Take a function of one variable, $f(x)$. Change $x$ by a tiny amount $dx$. Then $f$ changes by a tiny amount $df$, and the two are proportional:

$$df=\left(\frac{df}{dx}\right)dx. \tag{1.33}$$

@ cue c-deriv | The **derivative** $df/dx$ is the factor that turns a small change $dx$ of the argument into the change $df$ of the function. Geometrically it is the **slope** of the graph of $f$ against $x$: rise over run. Example: $f=x^2$ has $df/dx=2x$, so at $x=3$ a step $dx=0.01$ changes $f$ by about $6\times0.01=0.06$.
@ check | $f=5x$. By how much does $f$ change when $x$ changes by $dx=0.2$?

@ wide t-slopes | Fig. 1.17: (a) $f$ varies slowly with $x$, so the slope $df/dx$ is small; (b) $f$ rises fast as you move away from $x=0$, so the slope is large there.

### Functions of three variables

The temperature in a room is different at different places: warm near the heater, cool near the window. Set up axes in one corner. Then for each point $(x,y,z)$ of the room the temperature has one value $T(x,y,z)$.

@ cue c-sfield | A **scalar function of position** (a scalar field) gives one number at each point of space, $T=T(x,y,z)$. Examples: the temperature in a room, the height $h(x,y)$ of the ground above sea level, the electric potential.
@ check | Is the wind velocity at each point of a room a scalar function of position? (yes / no)

How fast does $T$ change if we move a little? The answer depends on the direction: straight up toward the warm ceiling it may change fast, along a wall hardly at all. One derivative for each of the three axis directions is enough.

@ cue c-partial | The **partial derivative** $\partial T/\partial x$ is the rate of change of $T$ when $x$ changes and $y$ and $z$ are held fixed. To find it, differentiate with respect to $x$ and treat $y$ and $z$ as constants. In the picture, the glass sheet holds $y$ fixed and the tube shows how the height changes with $x$ alone.
@ check | $T=4xz+y^2$. Find $\partial T/\partial z$.

@ point seeit | $T(x,y,z)=x^2y+3z$. Hold $y$, $z$ fixed: $\partial T/\partial x=2xy$. Hold $x$, $z$ fixed: $\partial T/\partial y=x^2$. Hold $x$, $y$ fixed: $\partial T/\partial z=3$. At $(1,2,0)$ the three rates are 4, 1 and 3.

A theorem on partial derivatives says that a small step $dx$, $dy$, $dz$ in all three directions changes $T$ by the sum of the three separate changes:

$$dT=\left(\frac{\partial T}{\partial x}\right)dx+\left(\frac{\partial T}{\partial y}\right)dy+\left(\frac{\partial T}{\partial z}\right)dz. \tag{1.34}$$

### The gradient

Equation (1.34) is a dot product. The second factor is the **infinitesimal displacement** $d\mathbf l=dx\,\hat{\mathbf x}+dy\,\hat{\mathbf y}+dz\,\hat{\mathbf z}$ (the small step from Day 1; $\hat{\mathbf x},\hat{\mathbf y},\hat{\mathbf z}$ are the unit vectors along the axes). Recall that $\mathbf A\cdot\mathbf B=A_xB_x+A_yB_y+A_zB_z$:

$$\begin{aligned}dT&=\left(\frac{\partial T}{\partial x}\hat{\mathbf x}+\frac{\partial T}{\partial y}\hat{\mathbf y}+\frac{\partial T}{\partial z}\hat{\mathbf z}\right)\cdot(dx\,\hat{\mathbf x}+dy\,\hat{\mathbf y}+dz\,\hat{\mathbf z})\\&=(\nabla T)\cdot(d\mathbf l),\end{aligned} \tag{1.35}$$

where

$$\nabla T\equiv\frac{\partial T}{\partial x}\hat{\mathbf x}+\frac{\partial T}{\partial y}\hat{\mathbf y}+\frac{\partial T}{\partial z}\hat{\mathbf z}. \tag{1.36}$$

@ cue c-gradient | The **gradient** of $T$, written $\nabla T$ (“grad $T$”), is the vector whose components are the three partial derivatives of $T$. It is the three-dimensional derivative: $dT=\nabla T\cdot d\mathbf l$ is the three-dimensional form of $df=(df/dx)\,dx$.
@ check | $T=3x-2y+z$. Write $\nabla T$.

**What the gradient means.** Like any vector, $\nabla T$ has a magnitude and a direction. Write the dot product (1.35) with the angle $\theta$ between $\nabla T$ and the step $d\mathbf l$:

$$dT=\nabla T\cdot d\mathbf l=|\nabla T|\,|d\mathbf l|\cos\theta. \tag{1.37}$$

Keep the length $|d\mathbf l|$ of the step fixed and try different directions. $dT$ is largest when $\cos\theta=1$, that is when you step along $\nabla T$. So:

- **the gradient $\nabla T$ points in the direction of the fastest increase of $T$;**
- **its magnitude $|\nabla T|$ is the rate of increase (the slope) in that direction.**

Two more facts follow from the same equation. Stepping opposite to $\nabla T$ ($\theta=180^\circ$) gives the fastest decrease. Stepping at right angles to $\nabla T$ ($\theta=90^\circ$) gives $dT=0$: $T$ does not change.

@ wide w-hill | On a hillside, look around for the direction of steepest climb: that is the direction of the gradient of the height $h$. The slope (rise over run) in that direction is its magnitude.

@ cue c-contour | A **contour line** (level curve) joins points where the function has the same value, like the lines of equal height on a map. Along a contour $dT=0$, so a step along it is perpendicular to $\nabla T$: **the gradient is perpendicular to the contour lines**, and it is large where the contours are crowded.
@ check | On a map, the contour lines are close together on the east side of a hill and far apart on the west side. On which side is the gradient of the height larger?

@ wide t-contours | Contour lines of a hill seen from above. The gradient arrows (raspberry) cross every contour at right angles and point uphill; they are longest where the contours are closest.

@ example x-room | The temperature in a room is $T(x,y,z)=20+2x-y+0.5z$ (in °C, with $x,y,z$ in metres).
@ check | Write $\nabla T$.
@ check | At what rate (°C per metre) does $T$ increase along the direction of fastest increase?
@ check | You take the step $d\mathbf l=0.1\,\hat{\mathbf x}+0.2\,\hat{\mathbf y}$ m. Use Eq. (1.35) to find $dT$. What does the answer tell you about this step?

### Check answers: How fast does a function change?

1. $df=5\times0.2=1$.

### Where the gradient is zero: tops, bottoms and passes

If $\nabla T=\mathbf 0$ at a point, then $dT=0$ for every small step away from it. Such a point is a **stationary point**. In one variable a zero derivative marks a maximum, a minimum or an inflection; in more variables there are three main kinds (and the rarer “shoulder”).

@ cue c-summit | A **maximum** (a summit) is a stationary point where $T$ is larger than at all nearby points. Every step goes downhill.
@ check | At the top of a dome-shaped hill, what is $\nabla h$?

@ cue c-valley | A **minimum** (a valley floor) is a stationary point where $T$ is smaller than at all nearby points. Every step goes uphill.
@ check | A ball rests at the lowest point of a bowl. Is that point a maximum or a minimum of the height?

@ cue c-saddle | A **saddle point** (a mountain pass) is a stationary point where some directions go uphill and others go downhill. On a horse saddle you go up toward the front and back but down toward the sides.
@ check | At a mountain pass the road climbs to the north and to the south but falls to the east and to the west. Is the pass a summit, a valley or a saddle point?

So **to locate the top of a hill $h(x,y)$, set its gradient equal to zero**: both partial derivatives vanish there.

@ point prerequisite | **Background: telling a top from a pass (calculus).** At a point where $\partial h/\partial x=\partial h/\partial y=0$, work out the second derivatives $h_{xx}=\partial^2h/\partial x^2$, $h_{yy}=\partial^2h/\partial y^2$ and $h_{xy}=\partial^2h/\partial x\,\partial y$. If $h_{xx}h_{yy}-h_{xy}^2>0$ and $h_{xx}<0$, the point is a maximum. If $h_{xx}h_{yy}-h_{xy}^2>0$ and $h_{xx}>0$, it is a minimum. If $h_{xx}h_{yy}-h_{xy}^2<0$, it is a saddle point.

@ point method | **Finding the top of a hill $h(x,y)$.** (1) Find $\partial h/\partial x$ and $\partial h/\partial y$. (2) Set both equal to zero and solve the two linear equations for $x$ and $y$. (3) Put $x$ and $y$ back into $h$ to get the height. (4) Check with the Background test that the point is a maximum. Give the position in words: $x$ east and $y$ north of the reference point (a negative $x$ is west, a negative $y$ is south).

@ point seeit | $h(x,y)=50-x^2-y^2+4x$ (feet; $x$, $y$ in miles). Step 1: $h_x=-2x+4$, $h_y=-2y$. Step 2: $x=2$, $y=0$. Step 3: $h=50-4-0+8=54$ ft. Step 4: $h_{xx}=-2$, $h_{yy}=-2$, $h_{xy}=0$, so $h_{xx}h_{yy}-h_{xy}^2=4>0$ and $h_{xx}<0$: a maximum, 2 miles east of the reference point.

@ example t-hillex | The height of a hill (in feet) is $h(x,y)=5(xy-x^2-y^2+6x+3y+10)$, where $x$ is the distance east and $y$ the distance north (in miles) of a village. The map shows its contour lines.
@ check | Find $\partial h/\partial x$ and $\partial h/\partial y$.
@ check | Where is the top of the hill?
@ check | How high is the hill?

@ example x-hiker | A second hill has height $h(x,y)=100-x^2-2y^2$ (feet; $x$ east and $y$ north, in miles). A hiker stands at the point $(3,1)$.
@ check | Find $\nabla h$ at the hiker's position.
@ check | How steep is the slope (feet per mile) in the steepest direction there?
@ check | Does the steepest uphill direction point toward the top at $(0,0)$ or away from it? Is it exactly along the line to the top?

### Check answers: Functions of three variables and the gradient

2. No. The velocity has a direction, so it is a vector at each point, not a single number.
3. $\partial T/\partial z=4x$ (the $y^2$ term does not depend on $z$).
4. $\nabla T=3\hat{\mathbf x}-2\hat{\mathbf y}+\hat{\mathbf z}$.
5. On the east side: crowded contours mean a large slope.
6. $\nabla T=2\hat{\mathbf x}-\hat{\mathbf y}+0.5\hat{\mathbf z}$ °C/m.
7. $|\nabla T|=\sqrt{4+1+0.25}=2.29$ °C/m.
8. $dT=2(0.1)+(-1)(0.2)+0.5(0)=0$. The step is perpendicular to $\nabla T$: it runs along a surface of constant temperature.

### The gradient of a function of $r$

Many functions in electrodynamics depend on position only through the distance $r=\sqrt{x^2+y^2+z^2}$ from the origin. (Here $\mathbf r=x\hat{\mathbf x}+y\hat{\mathbf y}+z\hat{\mathbf z}$ is the **position vector** of the point, $r$ its magnitude, and $\hat{\mathbf r}=\mathbf r/r$ the unit vector pointing radially outward, as on Day 1.) To find a gradient we need the partial derivatives of $r$. Use the chain rule: $\dfrac{d}{du}\sqrt u=\dfrac{1}{2\sqrt u}$.

@ just
$$\begin{aligned}
\frac{\partial r}{\partial x}&=\frac{\partial}{\partial x}\left(x^2+y^2+z^2\right)^{1/2} && \why{definition of \(r\)}\\
&=\tfrac12\left(x^2+y^2+z^2\right)^{-1/2}\cdot2x && \why{chain rule, \(y,z\) fixed}\\
&=\frac{x}{\sqrt{x^2+y^2+z^2}}=\frac{x}{r} && \why{tidy}
\end{aligned}$$
In the same way $\partial r/\partial y=y/r$ and $\partial r/\partial z=z/r$.
@ end

@ example t-radial | A function of position is $f=r^2=x^2+y^2+z^2$. The figure shows a sphere of constant $r$ about the origin O and the point P at $(3,0,4)$ m.
@ check | Find $\partial f/\partial x$ and write $\nabla f$ in terms of $\mathbf r$.
@ check | Find $|\nabla f|$ at P.
@ check | Is $\nabla f$ at P along the sphere's surface or perpendicular to it?

### The del operator

The gradient looks like a vector, $\nabla$, “multiplying” a scalar $T$:

$$\nabla T=\left(\hat{\mathbf x}\frac{\partial}{\partial x}+\hat{\mathbf y}\frac{\partial}{\partial y}+\hat{\mathbf z}\frac{\partial}{\partial z}\right)T. \tag{1.38}$$

(The unit vectors are written on the left so nobody reads this as $\partial\hat{\mathbf x}/\partial x$, which is zero because $\hat{\mathbf x}$ is constant.)

@ cue c-del | The **del operator** is $\nabla=\hat{\mathbf x}\,\dfrac{\partial}{\partial x}+\hat{\mathbf y}\,\dfrac{\partial}{\partial y}+\hat{\mathbf z}\,\dfrac{\partial}{\partial z}$. It is not a vector that multiplies; it is a **vector operator**, an instruction to differentiate whatever follows it. It means nothing until we give it a function to act on.
@ check | What does $\nabla$ give when it acts on the scalar function $T=xy$?

$$\nabla=\hat{\mathbf x}\frac{\partial}{\partial x}+\hat{\mathbf y}\frac{\partial}{\partial y}+\hat{\mathbf z}\frac{\partial}{\partial z}. \tag{1.39}$$

With that one change (“act on” in place of “multiply”), $\nabla$ behaves like an ordinary vector in almost every way. An ordinary vector $\mathbf A$ can multiply in three ways, and so $\nabla$ can act in three ways:

| An ordinary vector $\mathbf A$ | The operator $\nabla$ | Name | Result |
| --- | --- | --- | --- |
| by a scalar: $\mathbf Aa$ | on a scalar function: $\nabla T$ | gradient | vector |
| dot a vector: $\mathbf A\cdot\mathbf B$ | dot a vector function: $\nabla\cdot\mathbf v$ | divergence | scalar |
| cross a vector: $\mathbf A\times\mathbf B$ | cross a vector function: $\nabla\times\mathbf v$ | curl | vector |

The next reading takes the divergence and the curl.

@ card
**Summary card: the gradient**

- **Gradient**: $\nabla T=\dfrac{\partial T}{\partial x}\hat{\mathbf x}+\dfrac{\partial T}{\partial y}\hat{\mathbf y}+\dfrac{\partial T}{\partial z}\hat{\mathbf z}$; a vector. Example: $\nabla(3x-2y)=3\hat{\mathbf x}-2\hat{\mathbf y}$.
- **Change in a step**: $dT=\nabla T\cdot d\mathbf l$. Example: $\nabla T=2\hat{\mathbf x}$, $d\mathbf l=0.1\hat{\mathbf x}$ gives $dT=0.2$.
- **Direction and size**: $\nabla T$ points up the steepest slope; $|\nabla T|$ is that slope; it is perpendicular to contours. Example: $|3\hat{\mathbf x}+4\hat{\mathbf y}|=5$ per unit length.
- **Top of a hill**: set $\partial h/\partial x=\partial h/\partial y=0$, solve, substitute. Example: $h=50-x^2-y^2+4x$ has its top at $(2,0)$, height 54.
- **Derivatives of $r$**: $\partial r/\partial x=x/r$, and likewise for $y$, $z$. Example: at $(3,0,4)$, $\partial r/\partial x=3/5$.
@ end

### Check answers: Where the gradient is zero

9. $\nabla h=\mathbf 0$: the top is a stationary point.
10. A minimum.
11. A saddle point (up two ways, down two ways).
12. $\partial h/\partial x=5(y-2x+6)$ and $\partial h/\partial y=5(x-2y+3)$.
13. $y-2x+6=0$ and $x-2y+3=0$. From the first, $y=2x-6$; then $x-4x+12+3=0$, so $x=5$ and $y=4$: 5 miles east and 4 miles north of the village. (Test: $h_{xx}=h_{yy}=-10$, $h_{xy}=5$, $100-25>0$: a maximum.)
14. $h=5(20-25-16+30+12+10)=5\times31=155$ ft.
15. $\nabla h=-2x\,\hat{\mathbf x}-4y\,\hat{\mathbf y}=-6\hat{\mathbf x}-4\hat{\mathbf y}$ ft/mi.
16. $|\nabla h|=\sqrt{36+16}=\sqrt{52}=7.21$ ft per mile.
17. Toward the top in general (both components point back toward the origin), but not exactly along the line to it: that line has direction $-3\hat{\mathbf x}-\hat{\mathbf y}$, while $\nabla h$ has direction $-6\hat{\mathbf x}-4\hat{\mathbf y}$, which is not parallel to it.

### Practice

1. The height of a hill (in feet) is $h(x,y)=10(xy-x^2-y^2+3x+6y+2)$, where $x$ is the distance east and $y$ the distance north (in miles) of a town.\
   a) Where is the top of the hill?\
   b) How high is the hill?\
   c) How steep is the slope (in feet per mile) at the point 1 mile east and 2 miles north of the town, and in what direction is it steepest there?
2. Let $r=\sqrt{x^2+y^2+z^2}$ be the distance of the point $(x,y,z)$ from the origin. Find the gradient of $f=1/r$. Show that it points toward the origin and that its magnitude is $1/r^2$.

### Check answers: The gradient of a function of $r$ and the del operator

18. $\partial f/\partial x=2x$; likewise $2y$ and $2z$, so $\nabla f=2x\hat{\mathbf x}+2y\hat{\mathbf y}+2z\hat{\mathbf z}=2\mathbf r$.
19. $|\nabla f|=2r=2\times5=10$ m at P.
20. Perpendicular to the sphere: $2\mathbf r$ points radially outward, and the sphere is a surface of constant $f$.
21. $\nabla(xy)=y\,\hat{\mathbf x}+x\,\hat{\mathbf y}$.

## The divergence and the curl
@ Electrodynamics I: E6, E7

### Vector functions

The gradient acts on a scalar function. Now we give the del operator a vector to act on.

@ cue c-vfield | A **vector function of position** (a vector field) gives a vector at every point: $\mathbf v(x,y,z)=v_x\hat{\mathbf x}+v_y\hat{\mathbf y}+v_z\hat{\mathbf z}$. It is really three functions, one for each component. Example: the velocity of the water at each point of a pond's surface. In a drawing we show arrows at a few points only.
@ check | $\mathbf v=xy\,\hat{\mathbf x}+z\,\hat{\mathbf z}$. Give the three component functions $v_x$, $v_y$, $v_z$.

### The divergence

The del operator (from the previous reading, $\nabla=\hat{\mathbf x}\,\partial/\partial x+\hat{\mathbf y}\,\partial/\partial y+\hat{\mathbf z}\,\partial/\partial z$) can be dotted with a vector function. Dot like components, as in $\mathbf A\cdot\mathbf B=A_xB_x+A_yB_y+A_zB_z$, with “multiply” read as “differentiate”:

$$\begin{aligned}\nabla\cdot\mathbf v&=\left(\hat{\mathbf x}\frac{\partial}{\partial x}+\hat{\mathbf y}\frac{\partial}{\partial y}+\hat{\mathbf z}\frac{\partial}{\partial z}\right)\cdot(v_x\hat{\mathbf x}+v_y\hat{\mathbf y}+v_z\hat{\mathbf z})\\&=\frac{\partial v_x}{\partial x}+\frac{\partial v_y}{\partial y}+\frac{\partial v_z}{\partial z}.\end{aligned} \tag{1.40}$$

@ cue c-div | The **divergence** $\nabla\cdot\mathbf v$ (“div $\mathbf v$”) is a measure of how much the vector function $\mathbf v$ spreads out (diverges) from the point in question. It is a **scalar**. Arrows that all point away from a point show a large positive divergence there.
@ check | Is $\nabla\cdot\mathbf v$ a scalar or a vector?

@ point seeit | Water on a long straight channel flows along $x$ with velocity $\mathbf v=x\,\hat{\mathbf x}$ (in m/s): at $x=1$ m it moves at 1 m/s, at $x=2$ m at 2 m/s. Each stretch of channel sends out more water at its far end than comes in at its near end. The formula agrees: $\nabla\cdot\mathbf v=\partial(x)/\partial x=1$, positive.

@ wide w-pond | Sprinkle sawdust on a pond. If it spreads out, you dropped it at a point of positive divergence; if it collects together, at a point of negative divergence. (Here $\mathbf v$ is the velocity of the water surface.)

@ cue c-dsource | A point of positive divergence is a **source** (a “faucet”): more flows out of a small region around it than flows in.
@ check | At a point P, $\nabla\cdot\mathbf v=-2$. Is P a source?

@ cue c-sink | A point of negative divergence is a **sink** (a “drain”): more flows in than flows out.
@ check | Water swirls into the plughole of a basin. Is the divergence of the surface velocity at the plughole positive or negative?

@ point check | **There is no divergence of a scalar.** $\nabla\cdot T$ means nothing when $T$ is a scalar function: a dot product needs two vectors.

@ example t-fields18 | Fig. 1.18 shows three vector functions: (a) $\mathbf v_a=\mathbf r=x\hat{\mathbf x}+y\hat{\mathbf y}+z\hat{\mathbf z}$, (b) $\mathbf v_b=\hat{\mathbf z}$, (c) $\mathbf v_c=z\,\hat{\mathbf z}$.
@ check | Find $\nabla\cdot\mathbf v_a$.
@ check | Find $\nabla\cdot\mathbf v_b$. Do the arrows in (b) spread out?
@ check | Find $\nabla\cdot\mathbf v_c$. The arrows in (c) are all parallel to the $z$ axis. Why is the divergence still positive?

@ example t-quiver | The surface velocity of a pond is $\mathbf v=3x^2\hat{\mathbf x}-2xy\,\hat{\mathbf y}+z\,\hat{\mathbf z}$ (arbitrary units).
@ check | Find $\nabla\cdot\mathbf v$.
@ check | Find the divergence at $(1,0,0)$. Is the point a source or a sink?
@ check | Find the divergence at $(-1,0,0)$. Is the point a source or a sink?

### Check answers: Vector functions

1. $v_x=xy$, $v_y=0$, $v_z=z$.

### The curl

Now cross the del operator with a vector function. Recall the cross product as a determinant: first row the unit vectors, second row the first vector, third row the second vector. Here the second row holds the three parts of $\nabla$:

$$\nabla\times\mathbf v=\begin{vmatrix}\hat{\mathbf x}&\hat{\mathbf y}&\hat{\mathbf z}\\ \partial/\partial x&\partial/\partial y&\partial/\partial z\\ v_x&v_y&v_z\end{vmatrix}.$$

Expand along the first row with the signs $+,-,+$ (the $2\times2$ rule $\begin{vmatrix}a&b\\ c&d\end{vmatrix}=ad-bc$, with “multiply” read as “differentiate”):

$$\begin{aligned}\nabla\times\mathbf v&=\hat{\mathbf x}\left(\frac{\partial v_z}{\partial y}-\frac{\partial v_y}{\partial z}\right)\\&\quad-\hat{\mathbf y}\left(\frac{\partial v_z}{\partial x}-\frac{\partial v_x}{\partial z}\right)\\&\quad+\hat{\mathbf z}\left(\frac{\partial v_y}{\partial x}-\frac{\partial v_x}{\partial y}\right)\\&=\hat{\mathbf x}\left(\frac{\partial v_z}{\partial y}-\frac{\partial v_y}{\partial z}\right)\\&\quad+\hat{\mathbf y}\left(\frac{\partial v_x}{\partial z}-\frac{\partial v_z}{\partial x}\right)\\&\quad+\hat{\mathbf z}\left(\frac{\partial v_y}{\partial x}-\frac{\partial v_x}{\partial y}\right).\end{aligned} \tag{1.41}$$

@ just
$$\begin{aligned}
x\text{ part}&:\ \tfrac{\partial}{\partial y}v_z-\tfrac{\partial}{\partial z}v_y && \why{cover row \(\hat{\mathbf x}\), column 1}\\
y\text{ part}&:\ -\left(\tfrac{\partial}{\partial x}v_z-\tfrac{\partial}{\partial z}v_x\right) && \why{middle sign is minus}\\
z\text{ part}&:\ \tfrac{\partial}{\partial x}v_y-\tfrac{\partial}{\partial y}v_x && \why{cover column 3}
\end{aligned}$$
Memory aid: the $x$ part uses only $y$, $z$ (cycle $x\to y\to z\to x$).
@ end

**Why the curl is a vector.** $\nabla\times\mathbf v$ is a cross product, and a cross product of two vectors is a vector. Equation (1.41) shows it: it has three components, one along each unit vector, so it has a magnitude and a direction. Its direction is the axis of the swirl, given by the right-hand rule (fingers curl with the flow, thumb gives the direction of $\nabla\times\mathbf v$).

@ cue c-curl | The **curl** $\nabla\times\mathbf v$ (“curl $\mathbf v$”) is a measure of how much the vector function $\mathbf v$ swirls around the point in question. It is a **vector**: its magnitude tells how strong the swirl is and its direction is the axis of the swirl (right-hand rule). Test: float a small paddlewheel (a cork with toothpicks) on the water; if it starts to rotate, the curl there is not zero.
@ check | Water swirls anticlockwise as seen from above (from $+z$). By the right-hand rule, does $\nabla\times\mathbf v$ point along $+z$ or $-z$?

@ wide w-paddle | A whirlpool is a region of large curl: a paddlewheel at its centre spins. The direction of the curl is along the paddlewheel's axle, by the right-hand rule.

@ point check | **There is no curl of a scalar.** $\nabla\times T$ means nothing for a scalar function $T$. And the order matters: $\nabla\times\mathbf v$ is not $\mathbf v\times\nabla$ (the second is an operator waiting for a function).

@ example t-fields19 | Fig. 1.19 shows two vector functions in the $xy$ plane: (a) $\mathbf v_a=-3y\,\hat{\mathbf x}+3x\,\hat{\mathbf y}$, which circles round the $z$ axis anticlockwise, and (b) $\mathbf v_b=2x\,\hat{\mathbf y}$, which points along $y$ with a strength that grows with $x$.
@ check | Use Eq. (1.41) to find $\nabla\times\mathbf v_a$. Give its magnitude and direction.
@ check | Find $\nabla\times\mathbf v_b$. A paddlewheel at $(1,0,0)$ in field (b): does it turn?
@ check | Find $\nabla\cdot\mathbf v_a$ and $\nabla\cdot\mathbf v_b$. Do these fields spread out?

### Check answers: The divergence

2. A scalar.
3. No. Negative divergence: P is a sink.
4. Negative: the water collects into the plughole, which is a sink.
5. $\nabla\cdot\mathbf v_a=1+1+1=3$.
6. $\nabla\cdot\mathbf v_b=0+0+0=0$. No: equal parallel arrows do not spread out.
7. $\nabla\cdot\mathbf v_c=0+0+1=1$. $v_z$ grows as $z$ increases, so more leaves the top of a small box than enters its bottom.
8. $\nabla\cdot\mathbf v=6x-2x+1=4x+1$.
9. $4(1)+1=5>0$: a source.
10. $4(-1)+1=-3<0$: a sink.

### Fields with no curl

@ cue c-irrot | A **curl-less field** (an irrotational field) is a vector function whose curl is zero at every point: $\nabla\times\mathbf v=\mathbf 0$ everywhere. It has no swirl anywhere, so a paddlewheel placed anywhere in it does not turn. Examples: the uniform field $\mathbf v=\hat{\mathbf z}$ and the outward field $\mathbf v=\mathbf r$.
@ check | Is the field $\mathbf v=y\,\hat{\mathbf x}$ curl-less? Find $\nabla\times\mathbf v$.

@ point seeit | $\mathbf v=\mathbf r=x\hat{\mathbf x}+y\hat{\mathbf y}+z\hat{\mathbf z}$. $x$ part: $\partial z/\partial y-\partial y/\partial z=0-0$. $y$ part: $\partial x/\partial z-\partial z/\partial x=0-0$. $z$ part: $\partial y/\partial x-\partial x/\partial y=0-0$. So $\nabla\times\mathbf r=\mathbf 0$ at every point: the arrows spread out but do not swirl.

A field can spread out without swirling ($\mathbf v=\mathbf r$: divergence 3, curl $\mathbf 0$), and it can swirl without spreading out (field (a) of Fig. 1.19: divergence 0, curl $6\hat{\mathbf z}$). The divergence and the curl measure two different things.

@ example x-whirl | Two vector functions: $\mathbf v_1=yz\,\hat{\mathbf x}+xz\,\hat{\mathbf y}+xy\,\hat{\mathbf z}$ and $\mathbf v_2=-z\,\hat{\mathbf x}+x\,\hat{\mathbf z}$. A paddlewheel can be placed anywhere.
@ check | Find $\nabla\times\mathbf v_1$. Is $\mathbf v_1$ curl-less?
@ check | Find $\nabla\times\mathbf v_2$. Is $\mathbf v_2$ curl-less?
@ check | In which field would a paddlewheel turn?

@ point method | **Writing an answer: the curl and curl-less fields.** (1) Define $\nabla\times\mathbf v$ by the determinant (1.41). (2) Say why it is a vector: it is the cross product of the vector operator $\nabla$ with $\mathbf v$, with three components. (3) Give its meaning: swirl about the point; direction is the axis by the right-hand rule; paddlewheel test. (4) Work one field and state the magnitude and direction of the curl. (5) A curl-less field has $\nabla\times\mathbf v=\mathbf 0$ everywhere: no swirl; give an example and check it.

@ card
**Summary card: divergence and curl**

- **Divergence**: $\nabla\cdot\mathbf v=\partial v_x/\partial x+\partial v_y/\partial y+\partial v_z/\partial z$; a scalar; spreading out. Example: $\nabla\cdot(x\hat{\mathbf x})=1$.
- **Source and sink**: $\nabla\cdot\mathbf v>0$ source, $\nabla\cdot\mathbf v<0$ sink. Example: $4x+1$ at $x=-1$ is $-3$, a sink.
- **Curl**: determinant (1.41); a vector; swirl, axis by right-hand rule. Example: $\nabla\times(-3y\hat{\mathbf x}+3x\hat{\mathbf y})=6\hat{\mathbf z}$.
- **Curl-less**: $\nabla\times\mathbf v=\mathbf 0$ everywhere; no swirl. Example: $\nabla\times\mathbf r=\mathbf 0$.
- **Only for vectors**: no divergence or curl of a scalar. Example: $\nabla\cdot T$ is meaningless.
@ end

### Check answers: The curl

11. Along $+z$ (fingers curl anticlockwise seen from above, thumb up).
12. $x$: $0-0$; $y$: $0-0$; $z$: $\partial(3x)/\partial x-\partial(-3y)/\partial y=3+3=6$. So $\nabla\times\mathbf v_a=6\hat{\mathbf z}$: magnitude 6, along $+z$.
13. $\nabla\times\mathbf v_b=\hat{\mathbf z}\,\partial(2x)/\partial x=2\hat{\mathbf z}$. Yes: the curl is not zero, so it turns (anticlockwise seen from $+z$: the flow on its right side is stronger).
14. $\nabla\cdot\mathbf v_a=\partial(-3y)/\partial x+\partial(3x)/\partial y=0$, and $\nabla\cdot\mathbf v_b=\partial(2x)/\partial y=0$. No: both swirl but do not spread out.

### Practice

1. Let $\mathbf v=x^2y\,\hat{\mathbf x}+2xz\,\hat{\mathbf y}-yz\,\hat{\mathbf z}$.\
   a) Find $\nabla\cdot\mathbf v$.\
   b) Find $\nabla\times\mathbf v$ and use it to show that the curl of a vector function is a vector.\
   c) Give the magnitude of the curl at the point $(1,1,1)$.
2. Two vector functions in the $xy$ plane are $\mathbf a=2x\,\hat{\mathbf x}+2y\,\hat{\mathbf y}$ and $\mathbf b=y\,\hat{\mathbf x}-x\,\hat{\mathbf y}$.\
   a) Sketch each field at a few points.\
   b) Which one is a curl-less field? Show it by calculation.\
   c) Find the divergence of each and say which is a source.

### Check answers: Fields with no curl

15. $\nabla\times\mathbf v=\hat{\mathbf z}\left(0-\partial y/\partial y\right)=-\hat{\mathbf z}$. No, it is not curl-less.
16. $x$: $\partial(xy)/\partial y-\partial(xz)/\partial z=x-x=0$; $y$: $\partial(yz)/\partial z-\partial(xy)/\partial x=y-y=0$; $z$: $\partial(xz)/\partial x-\partial(yz)/\partial y=z-z=0$. $\nabla\times\mathbf v_1=\mathbf 0$: curl-less.
17. $x$: $0-0$; $y$: $\partial(-z)/\partial z-\partial x/\partial x=-1-1=-2$; $z$: $0-0$. $\nabla\times\mathbf v_2=-2\hat{\mathbf y}$: not curl-less.
18. In $\mathbf v_2$ (curl $-2\hat{\mathbf y}$, axis along $y$).

## Two bodies reduced to one
@ Mechanics II: M7

### Two bodies pulling on each other

On Day 1 the Sun stayed fixed at the origin while a planet moved. That is only an approximation: the planet pulls the Sun too, and both bodies move. Here we treat both bodies exactly.

@ cue c-twobody | The **two-body problem** is the motion of two particles that act on each other by a force along the line joining them, with no other force on them. Examples: the Earth and the Moon; the two stars of a binary star; the proton and the electron of a hydrogen atom.
@ check | A satellite orbits the Earth while the Moon also pulls on it. Is this exactly a two-body problem? (yes / no)

@ cue c-isolated | An **isolated system** is a group of bodies on which no external force acts. The only forces are the forces of the bodies on each other.
@ check | Two ice skaters push off each other on smooth ice. Ignoring friction and air, is the pair an isolated system?

Let the masses be $m_1$ and $m_2$, at the position vectors $\mathbf r_1$ and $\mathbf r_2$ from a fixed origin.

@ cue c-relpos | The **relative position vector** $\mathbf r=\mathbf r_1-\mathbf r_2$ points from body 2 to body 1. Its magnitude $r=|\mathbf r_1-\mathbf r_2|$ is the distance between the bodies, and $\hat{\mathbf r}=\mathbf r/r$ is the unit vector from body 2 toward body 1.
@ check | Body 1 is at $\mathbf r_1=5\hat{\mathbf x}$ m and body 2 at $\mathbf r_2=2\hat{\mathbf x}$ m. Find $\mathbf r$ and $r$.

$$\mathbf r=\mathbf r_1-\mathbf r_2,\qquad r=|\mathbf r_1-\mathbf r_2|. \tag{9.1}$$

The force on body 1 is $f(r)\hat{\mathbf r}$: along the line joining the bodies, with a size that depends only on their distance. By Newton's third law the force on body 2 is equal and opposite. (As on Day 1, $f(r)<0$ means attraction and $f(r)>0$ repulsion.) The two equations of motion are

$$m_1\ddot{\mathbf r}_1=f(r)\,\hat{\mathbf r},\qquad m_2\ddot{\mathbf r}_2=-f(r)\,\hat{\mathbf r}. \tag{9.2a, b}$$

The two equations are **coupled**: each contains $r=|\mathbf r_1-\mathbf r_2|$, which depends on both positions. We cannot solve one without the other. The way out is to change to two new vectors.

@ wide t-twobody | Two bodies and the new coordinates: $\mathbf r_1$ and $\mathbf r_2$ from the origin O, the relative vector $\mathbf r=\mathbf r_1-\mathbf r_2$ from body 2 to body 1, and the centre of mass C at $\mathbf R$ on the line between them, nearer the heavier body.

### The centre of mass moves uniformly

@ cue c-com | The **centre of mass** of the two bodies is the point $\mathbf R=\dfrac{m_1\mathbf r_1+m_2\mathbf r_2}{m_1+m_2}$, the mass-weighted average of their positions. It lies on the line joining them, nearer the heavier body; a rod carrying the two masses balances there.
@ check | A 1 kg ball is at $x=0$ and a 3 kg ball at $x=4$ m. Where is the centre of mass?

**Step 1: add the equations.** Add (9.2a) and (9.2b). The forces cancel (Newton's third law):

$$m_1\ddot{\mathbf r}_1+m_2\ddot{\mathbf r}_2=f(r)\hat{\mathbf r}-f(r)\hat{\mathbf r}=\mathbf 0.$$

Differentiate the definition of $\mathbf R$ twice; the masses are constant:

$$(m_1+m_2)\ddot{\mathbf R}=m_1\ddot{\mathbf r}_1+m_2\ddot{\mathbf r}_2=\mathbf 0\qquad\Longrightarrow\qquad \ddot{\mathbf R}=\mathbf 0.$$

So the centre of mass has no acceleration. Integrating twice,

$$\mathbf R=\mathbf R_0+\mathbf V t, \tag{9.3}$$

where $\mathbf R_0$ (its position at $t=0$) and $\mathbf V$ (its constant velocity) are constant vectors fixed by the initial conditions. **The centre of mass moves with constant velocity.** If we put the origin at the centre of mass and move with it, $\mathbf R_0=\mathbf 0$ and $\mathbf V=\mathbf 0$.

### Check answers: Two bodies pulling on each other

1. No: there is a third body (the Moon) pulling on the satellite.
2. Yes: the only horizontal forces are their pushes on each other (their weights are balanced by the ice).
3. $\mathbf r=5\hat{\mathbf x}-2\hat{\mathbf x}=3\hat{\mathbf x}$ m, $r=3$ m.

### The relative motion: the reduced mass

**Step 2: divide and subtract.** Divide (9.2a) by $m_1$ and (9.2b) by $m_2$, then subtract the second from the first:

$$\begin{aligned}\ddot{\mathbf r}_1-\ddot{\mathbf r}_2&=\frac{f(r)}{m_1}\hat{\mathbf r}-\left(-\frac{f(r)}{m_2}\hat{\mathbf r}\right)=\left(\frac1{m_1}+\frac1{m_2}\right)f(r)\,\hat{\mathbf r}.\end{aligned}$$

The left side is $\ddot{\mathbf r}$, because $\mathbf r=\mathbf r_1-\mathbf r_2$. Combine the fractions, $\dfrac1{m_1}+\dfrac1{m_2}=\dfrac{m_1+m_2}{m_1m_2}$, and multiply both sides by $m_1m_2/(m_1+m_2)$:

$$\left(\frac{m_1m_2}{m_1+m_2}\right)\ddot{\mathbf r}=f(r)\,\hat{\mathbf r}.$$

@ cue c-redmass | The **reduced mass** of two bodies is $\mu=\dfrac{m_1m_2}{m_1+m_2}$, or $\dfrac1\mu=\dfrac1{m_1}+\dfrac1{m_2}$. It is smaller than either mass. With it, the relative motion of the two bodies is the motion of **one** particle of mass $\mu$.
@ check | Find the reduced mass of a 2 kg body and a 2 kg body.

$$\mu\,\ddot{\mathbf r}=f(r)\,\hat{\mathbf r}. \tag{9.4}$$

**This is the one-body problem.** Equation (9.4) is the equation of motion of a single particle of mass $\mu$, at position $\mathbf r$, acted on by the force $f(r)\hat{\mathbf r}$ from a fixed centre at the origin. No trace of the two-body problem remains. The two-body problem has become two simple problems: the centre of mass moves uniformly (Eq. 9.3), and the relative vector obeys a one-body equation (Eq. 9.4).

@ point seeit | **When one body is much heavier.** If $m_2\gg m_1$, then $\mu=\dfrac{m_1}{1+m_1/m_2}\approx m_1$, and the centre of mass sits almost on body 2. For the Sun and the Earth, $\mu=0.999997\,m_{\rm Earth}$. That is why Day 1 could treat the Sun as fixed. For the Earth ($5.97\times10^{24}$ kg) and the Moon ($7.35\times10^{22}$ kg), $\mu=0.988\,m_{\rm Moon}$, and the centre of mass is $4.67\times10^6$ m from the Earth's centre, inside the Earth (radius $6.37\times10^6$ m).

**Step 3: get back the two positions.** Once $\mathbf r(t)$ is known from (9.4) and $\mathbf R(t)$ from (9.3), solve the two definitions for $\mathbf r_1$ and $\mathbf r_2$:

@ just
$$\begin{aligned}
(m_1+m_2)\mathbf R&=m_1\mathbf r_1+m_2\mathbf r_2 && \why{definition of \(\mathbf R\)}\\
&=m_1\mathbf r_1+m_2(\mathbf r_1-\mathbf r) && \why{\(\mathbf r_2=\mathbf r_1-\mathbf r\)}\\
&=(m_1+m_2)\mathbf r_1-m_2\mathbf r && \why{collect \(\mathbf r_1\)}\\
\mathbf r_1&=\mathbf R+\frac{m_2}{m_1+m_2}\,\mathbf r && \why{divide by \(m_1+m_2\)}
\end{aligned}$$
@ end

$$\mathbf r_1=\mathbf R+\frac{m_2}{m_1+m_2}\,\mathbf r,\qquad \mathbf r_2=\mathbf R-\frac{m_1}{m_1+m_2}\,\mathbf r. \tag{9.6a, b}$$

Measured from the centre of mass, body 1 is at $\frac{m_2}{m_1+m_2}\mathbf r$ and body 2 at $-\frac{m_1}{m_1+m_2}\mathbf r$: on opposite sides, at distances in the inverse ratio of the masses. Both bodies trace orbits of the same shape about the centre of mass, the lighter one on the larger orbit.

@ wide t-cmorbits | Fig. 9.2 style: both bodies circle their common centre of mass C, the heavier one on the smaller circle; the two are always on opposite sides of C. The relative vector from one star to the other moves exactly like a single body of mass $\mu$.

@ point check | **Only two bodies.** This method cannot be extended to three or more bodies: there is no way to turn their equations into one-body equations. That is why the three-body problem has no general exact solution.

@ example x-dumbbell | Two small balls are joined by a light spring on a smooth table: $m_1=2.0$ kg at $x_1=0$ and $m_2=6.0$ kg at $x_2=4.0$ m.
@ check | Find the centre of mass $X$.
@ check | Find the reduced mass $\mu$.
@ check | Find the distance of each ball from the centre of mass, and check it with Eq. (9.6).

@ example x-binary | A binary star has $m_1=3M$ and $m_2=M$ ($M$ is the mass of the Sun). The stars are a constant $4.0$ AU apart (AU: the Earth–Sun distance).
@ check | Find the reduced mass in terms of $M$.
@ check | How far is each star from the centre of mass?
@ check | Which star moves on the larger circle?

@ point method | **Writing an answer: reducing the two-body problem.** (1) Write the two equations (9.2) with equal and opposite forces. (2) Define $\mathbf R$ and $\mathbf r$. (3) Add: $\ddot{\mathbf R}=0$, so $\mathbf R=\mathbf R_0+\mathbf Vt$. (4) Divide and subtract: $\mu\ddot{\mathbf r}=f(r)\hat{\mathbf r}$ with $\mu=m_1m_2/(m_1+m_2)$, a one-body equation. (5) Recover $\mathbf r_1$, $\mathbf r_2$ from (9.6) and say what $\mu$ becomes when one mass is much larger.

@ card
**Summary card: two bodies to one**

- **Centre of mass**: $\mathbf R=(m_1\mathbf r_1+m_2\mathbf r_2)/(m_1+m_2)$, moves with constant velocity. Example: 1 kg at 0, 3 kg at 4 m gives $X=3$ m.
- **Relative vector**: $\mathbf r=\mathbf r_1-\mathbf r_2$, from body 2 to body 1. Example: $5\hat{\mathbf x}-2\hat{\mathbf x}=3\hat{\mathbf x}$.
- **Reduced mass**: $\mu=m_1m_2/(m_1+m_2)$; $\mu\ddot{\mathbf r}=f(r)\hat{\mathbf r}$. Example: 2 kg and 2 kg give $\mu=1$ kg.
- **Back to the bodies**: $\mathbf r_1=\mathbf R+\frac{m_2}{m_1+m_2}\mathbf r$, $\mathbf r_2=\mathbf R-\frac{m_1}{m_1+m_2}\mathbf r$. Example: 2 kg and 6 kg, 4 m apart: 3 m and 1 m from C.
@ end

### Check answers: The centre of mass

4. $X=(1\times0+3\times4)/(1+3)=3$ m, nearer the heavier ball.

### Practice

1. Two bodies of masses $3.0$ kg and $6.0$ kg attract each other with a central force and move on a smooth horizontal table, with no other horizontal force. At one instant they are $0.90$ m apart.\
   a) Show that their centre of mass moves with constant velocity.\
   b) Find the reduced mass, and write the one-body equation for their relative position.\
   c) Find the distance of each body from the centre of mass at that instant.

### Check answers: The reduced mass

5. $\mu=2\times2/(2+2)=1$ kg.
6. $X=(2.0\times0+6.0\times4.0)/8.0=3.0$ m.
7. $\mu=2.0\times6.0/8.0=1.5$ kg.
8. Ball 1 is 3.0 m from C and ball 2 is 1.0 m from C. Eq. (9.6) with $r=4.0$ m: $\frac{6}{8}\times4.0=3.0$ m and $\frac{2}{8}\times4.0=1.0$ m.
9. $\mu=3M\cdot M/4M=0.75M$.
10. Star 1: $\frac{M}{4M}\times4.0=1.0$ AU; star 2: $\frac{3M}{4M}\times4.0=3.0$ AU.
11. The lighter star ($m_2=M$), on the 3.0 AU circle.


## The equations of motion in polar coordinates
@ Mechanics II: MM8

### Polar coordinates

The previous reading turned the two-body problem into one particle (mass $\mu$) moving about a fixed centre. Day 1 showed that under a central force the motion stays in one plane. So two coordinates describe it. We now find its equations of motion. As in Hamill, we write $m$ for the moving mass and keep $M$ fixed at the origin; for two bodies, read $m$ as $\mu$.

@ cue c-polar | **Plane polar coordinates** $(r,\theta)$ give a point in a plane by its distance $r$ from the origin and the angle $\theta$ between a fixed reference line and the line to the point. They are related to Cartesian coordinates by $x=r\cos\theta$, $y=r\sin\theta$.
@ check | A point has $r=2$ m and $\theta=90^\circ$. Give $x$ and $y$.

@ cue c-rhat | The **radial unit vector** $\hat{\mathbf r}$ points from the origin straight out through the particle: $\hat{\mathbf r}=\cos\theta\,\hat{\mathbf x}+\sin\theta\,\hat{\mathbf y}$.
@ check | Write $\hat{\mathbf r}$ at $\theta=0$.

@ cue c-thetahat | The **transverse unit vector** $\hat{\boldsymbol\theta}$ points at right angles to $\hat{\mathbf r}$, in the direction of increasing $\theta$ (anticlockwise): $\hat{\boldsymbol\theta}=-\sin\theta\,\hat{\mathbf x}+\cos\theta\,\hat{\mathbf y}$.
@ check | Write $\hat{\boldsymbol\theta}$ at $\theta=0$.

@ wide t-polar | Plane polar coordinates: $\hat{\mathbf r}$ and $\hat{\boldsymbol\theta}$ at the particle P. Unlike $\hat{\mathbf x}$ and $\hat{\mathbf y}$, they turn as P moves.

**The unit vectors turn.** Differentiate the components with respect to time; only $\theta$ changes along $\hat{\mathbf r}$ and $\hat{\boldsymbol\theta}$ (write $\dot\theta=d\theta/dt$):

$$\begin{aligned}\frac{d\hat{\mathbf r}}{dt}&=(-\sin\theta\,\hat{\mathbf x}+\cos\theta\,\hat{\mathbf y})\,\dot\theta=\dot\theta\,\hat{\boldsymbol\theta},\\ \frac{d\hat{\boldsymbol\theta}}{dt}&=(-\cos\theta\,\hat{\mathbf x}-\sin\theta\,\hat{\mathbf y})\,\dot\theta=-\dot\theta\,\hat{\mathbf r}.\end{aligned}$$

**Velocity and acceleration** (Hamill's Chapter 2 result, from Mechanics I). Differentiate $\mathbf r=r\hat{\mathbf r}$ with the product rule:

$$\begin{aligned}\mathbf v=\dot{\mathbf r}&=\dot r\,\hat{\mathbf r}+r\dot\theta\,\hat{\boldsymbol\theta},\\ \ddot{\mathbf r}&=\ddot r\,\hat{\mathbf r}+\dot r\dot\theta\,\hat{\boldsymbol\theta}+\dot r\dot\theta\,\hat{\boldsymbol\theta}+r\ddot\theta\,\hat{\boldsymbol\theta}-r\dot\theta^2\,\hat{\mathbf r}\\&=(\ddot r-r\dot\theta^2)\,\hat{\mathbf r}+(r\ddot\theta+2\dot r\dot\theta)\,\hat{\boldsymbol\theta}.\end{aligned} \tag{2.14}$$

@ example x-turntable | A bead slides along a straight rod that turns about a pin at the centre of a turntable. At one instant the bead is at $r=0.5$ m, moving out along the rod at $\dot r=0.2$ m/s, and the rod is at $\theta=90^\circ$, turning at $\dot\theta=2.0$ rad/s.
@ check | Write $\hat{\mathbf r}$ and $\hat{\boldsymbol\theta}$ at $\theta=90^\circ$ in terms of $\hat{\mathbf x}$ and $\hat{\mathbf y}$.
@ check | Find the velocity $\mathbf v$ of the bead in polar form.
@ check | Find the speed of the bead.

### Newton's second law in polar form

Take a planet of mass $m$ attracted by a much larger mass $M$ fixed at the origin. Newton's law of gravitation gives the force $\mathbf F=-\dfrac{GMm}{r^2}\hat{\mathbf r}$, so the equation of motion is

$$m\ddot{\mathbf r}=-G\frac{Mm}{r^2}\hat{\mathbf r},\qquad\text{or}\qquad \ddot{\mathbf r}=-\frac{GM}{r^2}\hat{\mathbf r}. \tag{10.1}$$

Put Eq. (2.14) on the left:

$$(\ddot r-r\dot\theta^2)\,\hat{\mathbf r}+(r\ddot\theta+2\dot r\dot\theta)\,\hat{\boldsymbol\theta}=-\frac{GM}{r^2}\hat{\mathbf r}.$$

Two vectors are equal only if their $\hat{\mathbf r}$ parts are equal and their $\hat{\boldsymbol\theta}$ parts are equal. This gives two scalar equations:

$$\ddot r-r\dot\theta^2=-\frac{GM}{r^2},\qquad r\ddot\theta+2\dot r\dot\theta=0. \tag{10.2}$$

@ cue c-coupled | **Coupled differential equations** each contain more than one unknown function, so they must be solved together. In (10.2) the radial equation contains $\dot\theta$, and the $\theta$ equation contains $\dot r$: like two meshed gears, neither turns alone.
@ check | In Eq. (10.2), which unknown functions of time appear in the radial equation?

### Check answers: Polar coordinates

1. $x=2\cos90^\circ=0$ and $y=2\sin90^\circ=2$ m.
2. $\hat{\mathbf r}=\hat{\mathbf x}$.
3. $\hat{\boldsymbol\theta}=\hat{\mathbf y}$.
4. $\hat{\mathbf r}=\cos90^\circ\hat{\mathbf x}+\sin90^\circ\hat{\mathbf y}=\hat{\mathbf y}$; $\hat{\boldsymbol\theta}=-\sin90^\circ\hat{\mathbf x}+\cos90^\circ\hat{\mathbf y}=-\hat{\mathbf x}$.
5. $\mathbf v=\dot r\,\hat{\mathbf r}+r\dot\theta\,\hat{\boldsymbol\theta}=0.2\,\hat{\mathbf r}+1.0\,\hat{\boldsymbol\theta}$ m/s (that is, $-1.0\,\hat{\mathbf x}+0.2\,\hat{\mathbf y}$ m/s).
6. $v=\sqrt{0.2^2+1.0^2}=1.02$ m/s.

### The $\theta$ equation says the angular momentum is constant

The $\theta$ equation is easy to understand through the **angular momentum** $\mathbf l=\mathbf r\times\mathbf p=\mathbf r\times m\mathbf v$ (Day 1: constant for any central force). With $\mathbf v=\dot r\hat{\mathbf r}+r\dot\theta\hat{\boldsymbol\theta}$, and $\hat{\mathbf r}\times\hat{\mathbf r}=\mathbf 0$, $\hat{\mathbf r}\times\hat{\boldsymbol\theta}=\hat{\mathbf k}$ (the unit vector perpendicular to the plane of motion):

$$\mathbf l=mr\hat{\mathbf r}\times(\dot r\hat{\mathbf r}+r\dot\theta\hat{\boldsymbol\theta})=mr(r\dot\theta)\hat{\mathbf k}=mr^2\dot\theta\,\hat{\mathbf k}. \tag{10.3}$$

Take its time derivative. For a central force $\mathbf l$ is constant, so the left side is zero:

$$0=\frac{d}{dt}\left(mr^2\dot\theta\right)=m\left(2r\dot r\dot\theta+r^2\ddot\theta\right)=mr\left(2\dot r\dot\theta+r\ddot\theta\right).$$

Neither $m$ nor $r$ is zero, so $r\ddot\theta+2\dot r\dot\theta=0$. **This is exactly the $\theta$ equation of (10.2).** So the $\theta$ equation is a statement that the angular momentum is constant, and we can replace it by the simpler relation

$$l=mr^2\dot\theta=\text{constant},\qquad\text{so}\qquad \dot\theta=\frac{l}{mr^2}. \tag{10.4}$$

@ point seeit | A planet has $l$ fixed. If it moves in to half its distance from the Sun, $r^2$ falls to a quarter, so by (10.4) its angular speed $\dot\theta=l/mr^2$ becomes four times as large: it sweeps round faster when it is closer.

@ example t-twor | A small body moves under a central force. At one moment it is at $r=2.0$ m with $\dot\theta=3.0$ rad/s; its mass is $0.10$ kg.
@ check | Find its angular momentum $l=mr^2\dot\theta$.
@ check | Later it is at $r=1.0$ m. Find $\dot\theta$ there.
@ check | At $r=4.0$ m, is $\dot\theta$ larger or smaller than 3.0 rad/s? Find it.

**The radial equation in $r$ alone.** Replace $\dot\theta$ in the first equation of (10.2) by $l/mr^2$ from (10.4). Then $r\dot\theta^2=r\,l^2/m^2r^4=l^2/m^2r^3$, and

$$\ddot r-\frac{l^2}{m^2r^3}=-\frac{GM}{r^2}. \tag{10.5}$$

@ cue c-decouple | To **decouple** the equations is to remove one unknown from an equation so that it can be solved alone. Using the constant $l$ removes $\theta$ from the radial equation (10.5), which then contains only $r$: a “one-dimensional equation”. Once $r(t)$ is known, (10.4) gives $\theta(t)$.
@ check | Which unknown function of time appears in Eq. (10.5)?

The motion still takes place in two dimensions; the decoupling only lets us find $r(t)$ first. The term $l^2/m^2r^3$ comes from the turning of $\hat{\mathbf r}$ (the $-r\dot\theta^2$ part of the acceleration).

### Check answers: Newton's second law in polar form

7. Both $r(t)$ and $\theta(t)$ (through $\dot\theta$).

### The same equations from the Lagrangian

@ point prerequisite | **Background: the Lagrangian method (Mechanics I).** Describe the system by coordinates $q_i$ (here $r$ and $\theta$). Form $L=T-V$ from the kinetic energy $T$ and the potential energy $V$. Each coordinate obeys a **Lagrange equation** $\dfrac{d}{dt}\dfrac{\partial L}{\partial\dot q_i}-\dfrac{\partial L}{\partial q_i}=0$. Partial derivatives treat $q_i$ and $\dot q_i$ as separate variables.

@ cue c-lagrangian | The **Lagrangian** of a particle is $L=T-V$: its kinetic energy minus its potential energy, written in terms of its coordinates and their rates of change. Example: a ball on a spring along $x$ has $L=\tfrac12m\dot x^2-\tfrac12kx^2$.
@ check | A particle has $T=\tfrac12m\dot x^2$ and $V=mgx$. Write its Lagrangian.

**Step 1: the kinetic energy in polar coordinates** (Hamill Exercise 10.5). The unit vectors are perpendicular, so $\hat{\mathbf r}\cdot\hat{\mathbf r}=\hat{\boldsymbol\theta}\cdot\hat{\boldsymbol\theta}=1$ and $\hat{\mathbf r}\cdot\hat{\boldsymbol\theta}=0$:

@ just
$$\begin{aligned}
T&=\tfrac12m\,\mathbf v\cdot\mathbf v && \why{\(T=\tfrac12mv^2\)}\\
&=\tfrac12m(\dot r\hat{\mathbf r}+r\dot\theta\hat{\boldsymbol\theta})\cdot(\dot r\hat{\mathbf r}+r\dot\theta\hat{\boldsymbol\theta}) && \why{Eq. 2.14}\\
&=\tfrac12m\dot r^2+\tfrac12mr^2\dot\theta^2 && \why{cross terms vanish}
\end{aligned}$$
@ end

**Step 2: the Lagrangian.** With $V(r)=-GMm/r$ (Day 1),

$$L=\tfrac12m\dot r^2+\tfrac12mr^2\dot\theta^2+\frac{GMm}{r}.$$

**Step 3: the partial derivatives** (Hamill Exercise 10.6):

$$\begin{gathered}\frac{\partial L}{\partial\dot r}=m\dot r,\qquad \frac{\partial L}{\partial r}=mr\dot\theta^2-\frac{GMm}{r^2},\\ \frac{\partial L}{\partial\dot\theta}=mr^2\dot\theta,\qquad \frac{\partial L}{\partial\theta}=0.\end{gathered}$$

**Step 4: the two Lagrange equations.**

$$\frac{d}{dt}(m\dot r)-mr\dot\theta^2+\frac{GMm}{r^2}=0, \tag{10.6}$$

$$\frac{d}{dt}\left(mr^2\dot\theta\right)=0,\qquad\text{or}\qquad \frac{dl}{dt}=0. \tag{10.7}$$

Equation (10.7) gives $\dot\theta=l/mr^2$ at once, and with it (10.6) becomes

$$\ddot r-\frac{l^2}{m^2r^3}=-\frac{GM}{r^2}. \tag{10.8}$$

These are the same equations as (10.4) and (10.5) from Newton's second law, but with less work.

@ cue c-ignorable | An **ignorable coordinate** (cyclic coordinate) is one that does not appear in the Lagrangian, though its rate does. Here $\theta$ is ignorable ($\partial L/\partial\theta=0$), because turning the whole orbit about the origin changes nothing. The Lagrange equation then says $\partial L/\partial\dot\theta$ is constant: here the angular momentum $mr^2\dot\theta$.
@ check | $L=\tfrac12m(\dot x^2+\dot y^2)-mgy$. Which coordinate is ignorable, and what quantity is then constant?

**Any central force.** Nothing above used the form of gravity except in $V$. For a central force $f(r)\hat{\mathbf r}$ with potential energy $V(r)$, and for two bodies with $m$ replaced by the reduced mass $\mu$, the same steps give

$$\mu\ddot r-\frac{l^2}{\mu r^3}=f(r),\qquad l=\mu r^2\dot\theta=\text{constant}.$$

@ example x-spring | A $0.50$ kg puck on a smooth air table is tied to a fixed central pin by a spring with force $\mathbf F=-kr\,\hat{\mathbf r}$, $k=8.0$ N/m (natural length taken as zero), so $V=\tfrac12kr^2$ (Hamill Exercise 10.7).
@ check | Write the Lagrangian of the puck in polar coordinates.
@ check | Write the radial equation from the Lagrangian. Is the angular momentum conserved?
@ check | For a circular path ($\ddot r=0$), find $\dot\theta$.

@ point method | **Writing an answer: equations of motion in polar coordinates.** (1) Newton: write $\ddot{\mathbf r}$ in polar form (2.14), equate the $\hat{\mathbf r}$ and $\hat{\boldsymbol\theta}$ parts to get (10.2). (2) Show $\frac{d}{dt}(mr^2\dot\theta)=mr(r\ddot\theta+2\dot r\dot\theta)$, so the $\theta$ equation is $l=$ constant. (3) Use $\dot\theta=l/mr^2$ to get the radial equation in $r$ only. (4) Lagrangian: $T=\frac12m(\dot r^2+r^2\dot\theta^2)$, $L=T-V$, two Lagrange equations, same results.

@ card
**Summary card: equations of motion**

- **Acceleration**: $\ddot{\mathbf r}=(\ddot r-r\dot\theta^2)\hat{\mathbf r}+(r\ddot\theta+2\dot r\dot\theta)\hat{\boldsymbol\theta}$. Example: circular motion, $\ddot{\mathbf r}=-r\dot\theta^2\hat{\mathbf r}$.
- **Radial equation**: $\ddot r-r\dot\theta^2=-GM/r^2$. Example: circle, $r\dot\theta^2=GM/r^2$.
- **Angular momentum**: $l=mr^2\dot\theta$ constant, $\dot\theta=l/mr^2$. Example: halve $r$, $\dot\theta$ is four times.
- **Radial in $r$ only**: $\ddot r-l^2/m^2r^3=-GM/r^2$. Example: the $\theta$ equation is no longer needed to find $r(t)$.
- **Lagrangian**: $L=\frac12m(\dot r^2+r^2\dot\theta^2)-V(r)$; $\theta$ ignorable. Example: spring, $V=\frac12kr^2$.
@ end

### Check answers: The $\theta$ equation

8. $l=0.10\times2.0^2\times3.0=1.2$ kg m²/s.
9. $\dot\theta=l/mr^2=1.2/(0.10\times1.0)=12$ rad/s.
10. Smaller: $\dot\theta=1.2/(0.10\times16)=0.75$ rad/s.
11. Only $r(t)$.

### Practice

1. A particle of mass $m$ moves in a plane under the attractive central force $\mathbf F=-\dfrac{k}{r^4}\hat{\mathbf r}$ ($k>0$) from a fixed point.\
   a) Find its potential energy $V(r)$, taking $V(\infty)=0$.\
   b) Write its Lagrangian in plane polar coordinates.\
   c) Obtain the two equations of motion, and show that the $\theta$ equation means the angular momentum is constant.\
   d) Write the radial equation in terms of $r$ alone.

### Check answers: The same equations from the Lagrangian

12. $L=\tfrac12m\dot x^2-mgx$.
13. $x$ is ignorable (only $\dot x$ appears), so $\partial L/\partial\dot x=m\dot x$, the $x$ momentum, is constant.
14. $L=\tfrac12m(\dot r^2+r^2\dot\theta^2)-\tfrac12kr^2$ with $m=0.50$ kg, $k=8.0$ N/m.
15. $m\ddot r-mr\dot\theta^2+kr=0$; $\theta$ is ignorable, so $mr^2\dot\theta$ is constant: yes.
16. $mr\dot\theta^2=kr$, so $\dot\theta=\sqrt{k/m}=\sqrt{8.0/0.50}=4.0$ rad/s, for any radius.

## Einstein's postulates and the relativity of time
@ Modern Physics: P5

### Two postulates

Day 1 ended with the Michelson–Morley null result: no ether wind, the same speed of light in every direction, and no Galilean addition $c\pm u$ for light. In 1905 Einstein built a new theory on two postulates.

@ cue c-relprin | The **principle of relativity** (first postulate): the laws of physics are the same in all inertial reference frames. Laws that hold for one inertial observer cannot be broken for any inertial observer, so no experiment can pick out one inertial frame as “at rest”.
@ check | A physicist does an optics experiment in a laboratory at rest and then in a train moving at constant velocity. Must the laws she finds be the same? (yes / no)

@ cue c-constc | The **constancy of the speed of light** (second postulate): the speed of light in free space has the same value $c$ in all inertial reference frames, whatever the motion of the source or the observer.
@ check | An observer moves toward a lamp at $c/3$. By Galilean velocity addition, what speed of the light should she measure? What does the second postulate say she measures?

(An **inertial frame**, from Day 1, is one in which Newton's first law holds: not accelerating, not rotating.)

@ point seeit | Observer B is at rest. Observers A and C move away from B in opposite directions, each at $c/4$. B fires a light beam toward A. The Galilean transformation says B measures $c$, A measures $c-c/4=3c/4$ and C measures $c+c/4=5c/4$. The second postulate says all three measure the same speed $c$.

@ wide x-observers | Three observers along a light beam: one moving away, one at rest, one moving the other way. All three measure the same speed $c$ for the beam.

**What the postulates explain.** The second postulate explains the Michelson–Morley result at once: the up-and-back and across speeds are both $c$, so there is no phase difference between the two beams. The postulates also dispose of the ether. The first allows no preferred frame (all inertial frames are equivalent). The second allows no single frame in which light moves at $c$, because it moves at $c$ in all frames. The ether, as a preferred frame in which light has a special speed, is unnecessary.

@ point method | **Writing an answer: the postulates.** State both postulates in one sentence each, in the words above. Add one line on each: the first means there is no preferred (absolute) frame; the second goes against Galilean velocity addition for light. Then say what they explain (the null result, no ether).

### The relativity of time

The postulates force us to rethink how time is measured. We use a clock made of light.

@ cue c-lightclock | A **light clock** is a flashing light source S and a mirror M a distance $L_0$ away. A flash goes from S to M and back; when it returns, the clock ticks and a new flash leaves. At rest, one tick takes $\Delta t_0=2L_0/c$.
@ check | A light clock has $L_0=1.5$ m. How long is one tick when the clock is at rest?

$$\Delta t_0=\frac{2L_0}{c} \tag{2.6}$$

@ wide t-lightclock | Fig. 2.8: the light clock at rest. The flash goes up from S to M and back down, a path $2L_0$; emission and detection are at the same place.

Now take two observers. O stands on the ground. O′ moves past with speed $u$ and carries the light clock, set so the flash goes at right angles to the motion. Both are inertial observers with identical clocks.

**What O sees.** The flash leaves S when the clock is at A, reflects from M when it is at B, and returns to S when it is at C. In the interval $\Delta t$ (as O measures it) the clock moves forward $u\,\Delta t$. So the light goes along the two slanted sides of a triangle. Each side has length $L$, the hypotenuse of a right triangle with sides $L_0$ and $u\Delta t/2$ (Pythagoras):

$$L=\sqrt{L_0^2+(u\Delta t/2)^2}.$$

@ wide t-zigzag | Fig. 2.9: in the frame of O the clock moves at $u$, so the flash travels the slanted path A–B–C of length $2L$, longer than $2L_0$.

By the second postulate O also measures the speed of the light as $c$. So

$$\Delta t=\frac{2L}{c}=\frac{2\sqrt{L_0^2+(u\Delta t/2)^2}}{c}. \tag{2.7}$$

**Solve for $\Delta t$.** Square both sides, and use $L_0=c\,\Delta t_0/2$ from (2.6):

$$\begin{aligned}
\Delta t^2&=\frac{4}{c^2}\left(L_0^2+\frac{u^2\Delta t^2}{4}\right)\\&=\frac{4}{c^2}\cdot\frac{c^2\Delta t_0^2}{4}+\frac{u^2\Delta t^2}{c^2}\\
\Delta t^2-\frac{u^2}{c^2}\Delta t^2&=\Delta t_0^2\\
\Delta t^2\left(1-\frac{u^2}{c^2}\right)&=\Delta t_0^2
\end{aligned}$$

Take the positive square root:

$$\Delta t=\frac{\Delta t_0}{\sqrt{1-u^2/c^2}}. \tag{2.8}$$

**Why the result has this form.** O sees the light go a longer path (the slanted sides) at the same speed $c$, so O counts a longer tick. The factor $\sqrt{1-u^2/c^2}$ is less than 1, so $\Delta t>\Delta t_0$, whatever the direction of $\mathbf u$.

@ cue c-propertime | The **proper time** $\Delta t_0$ is the time interval measured by an observer for whom the beginning and the end of the interval happen **at the same place**. It is read on one clock that stays at both events.
@ check | A passenger on a train claps twice at her seat. Who measures the proper time between the claps: the passenger or an observer on the platform?

@ cue c-dilation | **Time dilation**: an observer relative to whom a clock moves at speed $u$ measures a longer interval $\Delta t=\Delta t_0/\sqrt{1-u^2/c^2}$ than the proper time $\Delta t_0$. All clocks, biological clocks included, run slow according to an observer in relative motion.
@ check | A clock in a spacecraft ticks once a second on board. Does an observer on the Earth, who sees the spacecraft move fast, measure more or less than one second per tick?

@ cue c-gamma | The **Lorentz factor** is $\gamma=\dfrac{1}{\sqrt{1-u^2/c^2}}$. It is 1 at $u=0$, grows slowly at first and becomes very large as $u$ approaches $c$. With it, time dilation reads $\Delta t=\gamma\,\Delta t_0$.
@ check | Find $\gamma$ for $u=0.6c$.

@ point check | **Read the right side: who has the proper time?** Ask “for which observer do both events happen at the same place?” That observer measures $\Delta t_0$, the shorter interval. The usual mistake is to give the proper time to the observer who is “at rest on the ground”. The ground observer measures the proper time only of events that happen at one place on the ground.

@ point seeit | **Everyday speeds.** A jet flies at $u=300$ m/s. Then $u^2/c^2=(300/3.00\times10^8)^2=1.0\times10^{-12}$, and by the binomial approximation $\gamma\approx1+\tfrac12u^2/c^2=1+5\times10^{-13}$. A one-hour flight gains about 2 ns. Time dilation is real but far too small to notice at ordinary speeds.

@ example t-zigzag2 | A light clock has $L_0=0.30$ m. It moves past observer O at $u=0.60c$ ($c=3.00\times10^8$ m/s).
@ check | Find the proper tick time $\Delta t_0$.
@ check | Find $\gamma$.
@ check | Find the tick time $\Delta t$ that O measures.

@ example w-muon | A **muon** is an unstable elementary particle with a proper lifetime of $2.2\ \mu$s. Muons are made about 6.0 km up, when cosmic rays strike air molecules. Take one muon moving straight down at $u=0.998c$.
@ check | Find $\gamma$ for the muon.
@ check | Find the muon's lifetime measured by an observer on the ground.
@ check | How far does the muon travel in that time? Could it reach the ground from 6.0 km up? How far would it go without time dilation?

@ example x-capsule | An astronaut in a capsule moving at $0.80c$ past a space station sets off two flashes next to her hand, $3.0\ \mu$s apart by her stopwatch.
@ check | Who measures the proper time between the flashes?
@ check | Find the interval between the flashes measured on the station.
@ check | The station also has a clock. Does the astronaut see the station's clock run fast, slow or at the same rate as hers?

@ card
**Summary card: postulates and time**

- **Postulate 1**: the laws of physics are the same in all inertial frames. Example: optics in a steady train gives the same laws.
- **Postulate 2**: light in free space has speed $c$ in all inertial frames. Example: observers at $\pm c/4$ all measure $c$.
- **Light clock**: $\Delta t_0=2L_0/c$. Example: $L_0=0.30$ m gives 2.0 ns.
- **Time dilation**: $\Delta t=\gamma\Delta t_0$, $\gamma=1/\sqrt{1-u^2/c^2}$. Example: $u=0.6c$, $\gamma=1.25$.
- **Proper time**: measured where both events are at one place. Example: the passenger's two claps.
@ end

### Check answers: Two postulates

1. Yes: by the first postulate the laws are the same in all inertial frames.
2. Galilean: $c+c/3=4c/3$. The second postulate: $c$.

### Practice

1. a) State the two postulates of the special theory of relativity.\
   b) An astronaut's heart beats once every $1.0$ s by her own watch. She flies past the Earth at $0.80c$. What interval between beats does an observer on the Earth measure?\
   c) She shines a torch forward. By Galilean velocity addition, what speed of the light would the Earth observer expect? What does he measure, by the second postulate?

### Check answers: The relativity of time

3. $\Delta t_0=2\times1.5/(3.00\times10^8)=1.0\times10^{-8}$ s $=10$ ns.
4. The passenger: both claps happen at her seat.
5. More than one second: the moving clock runs slow.
6. $\gamma=1/\sqrt{1-0.36}=1/0.8=1.25$.
7. $\Delta t_0=2\times0.30/(3.00\times10^8)=2.0\times10^{-9}$ s $=2.0$ ns.
8. $\gamma=1.25$.
9. $\Delta t=1.25\times2.0=2.5$ ns.
10. $\gamma=1/\sqrt{1-0.998^2}=1/\sqrt{0.003996}=15.8$.
11. $15.8\times2.2=34.8\ \mu$s.
12. $0.998\times3.00\times10^8\times34.8\times10^{-6}=1.04\times10^4$ m $=10.4$ km: yes, more than 6.0 km. Without dilation: $0.998c\times2.2\ \mu$s $=0.66$ km.
13. The astronaut: both flashes are at her hand.
14. $\gamma=1/\sqrt{1-0.64}=1/0.6=1.67$, so $\Delta t=1.67\times3.0=5.0\ \mu$s.
15. Slow. The effect is symmetric: to her the station moves at $0.80c$, so its clock runs slow.

## The relativity of length
@ Modern Physics: P6, P7, P8

### The length of a moving clock

Turn the light clock of the previous reading on its side, so that the light travels along the direction of motion. (Recall: in its own rest frame the clock has source S and mirror M a distance $L_0$ apart, and one tick takes the proper time $\Delta t_0=2L_0/c$; $\gamma=1/\sqrt{1-u^2/c^2}$.) Observer O′ carries the clock at speed $u$ past observer O. To O the clock has some length $L$, which may differ from $L_0$.

@ wide t-sideclock | Fig. 2.10: the clock moves along its length. Going out, the light must catch up with the receding mirror; coming back, the source moves toward the light.

**Going out.** The flash leaves the source when the clock is at A and reaches the mirror a time $\Delta t_1$ later. In that time the light goes the length $L$ of the clock plus the distance $u\,\Delta t_1$ the mirror has moved:

$$c\,\Delta t_1=L+u\,\Delta t_1. \tag{2.9}$$

**Coming back.** The flash returns to the source in a time $\Delta t_2$. The source moves toward it, so the light goes $L$ less the distance $u\,\Delta t_2$:

$$c\,\Delta t_2=L-u\,\Delta t_2. \tag{2.10}$$

**Total time.** Solve each for the time and add:

$$\begin{aligned}\Delta t_1&=\frac{L}{c-u},\qquad \Delta t_2=\frac{L}{c+u},\\ \Delta t&=\Delta t_1+\Delta t_2=\frac{L(c+u)+L(c-u)}{c^2-u^2}\\&=\frac{2Lc}{c^2-u^2}=\frac{2L}{c}\,\frac{1}{1-u^2/c^2}.\end{aligned} \tag{2.11}$$

**The same tick, by time dilation.** The clock is the same clock, so by Eq. (2.8) with $\Delta t_0=2L_0/c$:

$$\Delta t=\frac{\Delta t_0}{\sqrt{1-u^2/c^2}}=\frac{2L_0}{c}\,\frac{1}{\sqrt{1-u^2/c^2}}. \tag{2.12}$$

**Set them equal.** Equations (2.11) and (2.12) describe the same interval:

$$\frac{2L}{c}\,\frac{1}{1-u^2/c^2}=\frac{2L_0}{c}\,\frac{1}{\sqrt{1-u^2/c^2}}.$$

Cancel $2/c$ and multiply by $1-u^2/c^2$; note $(1-u^2/c^2)/\sqrt{1-u^2/c^2}=\sqrt{1-u^2/c^2}$:

$$L=L_0\sqrt{1-u^2/c^2}=\frac{L_0}{\gamma}. \tag{2.13}$$

@ cue c-properlength | The **proper length** (rest length) $L_0$ of an object is its length measured by an observer at rest relative to the object.
@ check | A rod lies at rest on a table beside a measuring tape. Is the tape reading its proper length?

@ cue c-contraction | **Length contraction** (also called the **Lorentz contraction** or Lorentz–FitzGerald contraction): an observer relative to whom an object moves at speed $u$ along its length measures a shorter length $L=L_0\sqrt{1-u^2/c^2}$, the **relativistic (contracted) length**. Every observer in relative motion measures a length less than $L_0$.
@ check | A rocket has proper length 50 m. Does an observer it flies past measure more or less than 50 m?

**Why the result has this form.** Out and back along the motion takes longer than across and back (the race in the river of Day 1). The clock is the same, so its tick must match the dilated tick of (2.12). The only way both can hold is for O to measure the clock shorter, by the factor $\sqrt{1-u^2/c^2}$.

@ cue c-transverse | **Transverse lengths are unchanged.** Length contraction happens only along the direction of motion. Lengths at right angles to the motion (transverse lengths) are the same for all observers.
@ check | A cube of side 1 m moves fast along one of its edges. Which of its three edge lengths does a passing observer find shorter?

@ wide t-shapes | Fig. 2.11: objects moving to the right. Each is shortened only along the motion: a square becomes a narrow rectangle, a circle an ellipse. The heights do not change.

### What contraction means

**Both observers see the other contracted.** To observers on the Earth a fast rocket is contracted along its motion; to an observer on the rocket it is the passing Earth that is contracted. The objects do not actually shrink: different observers measure different lengths. The effect is tiny at ordinary speeds: a 100 m rocket at 11.2 km/s is shorter, to an observer on the Earth, by only about $7\times10^{-8}$ m (70 nm), less than a thousandth of the width of a hair.

@ wide w-rocket | To the Earth, a rocket at nearly the speed of light is shortened along its motion. Its height is unchanged.

@ point method | **Finding the speed for a given contraction.** Square Eq. (2.13): $L^2/L_0^2=1-u^2/c^2$, so $u=c\sqrt{1-(L/L_0)^2}$. Put in the measured ratio $L/L_0$.

@ example x-rocketfast | A rocket is measured by an observer on the Earth.
@ check | The measured length is $0.60$ of the proper length. Find the rocket's speed.
@ check | At what speed is the measured length $0.80$ of the proper length?
@ check | At $u=0.28c$, by what percentage is the rocket shortened?

**Time dilation in one frame is length contraction in another.** Take a muon from the previous reading: proper lifetime $2.2\ \mu$s, speed $0.998c$, $\gamma=15.8$. To the Earth the muon's clock runs slow, so it lives long enough to cross the air. To an observer moving with the muon, its lifetime is the proper $2.2\ \mu$s, but the air is moving and is contracted along the motion, so there is less of it to cross. Both observers agree that the muon reaches the ground.

@ point check | **Read the right side: proper time and proper length can belong to different observers.** The proper length is measured by the observer for whom the object (the measuring stick) is at rest. The proper time is measured by the observer for whom the two events are at one place. For the muon, the Earth observer measures the proper length of the air but a dilated time; the muon's observer measures the proper time but a contracted length. The usual mistake is to give both “proper” values to the same observer.

@ example x-muonframe | A muon is made 6.0 km above the ground (as measured on the Earth) and moves straight down at $0.998c$ ($\gamma=15.8$).
@ check | Who measures the proper length of the 6.0 km of air: the Earth observer or the muon's observer?
@ check | Find the thickness of that air in the muon's frame.
@ check | In the muon's frame, how long does the ground take to arrive? Is that shorter than the muon's proper lifetime of $2.2\ \mu$s?

@ example x-platform | An observer O stands on a platform of proper length 80 m on a space station. A rocket passes at $0.60c$ parallel to the platform. O notes that the front and back of the rocket line up with the two ends of the platform at the same instant.
@ check | Find the rest length of the rocket.
@ check | Find the length of the platform measured by an observer on the rocket.
@ check | Who measures the proper length of the platform?

### Check answers: The length of a moving clock

1. Yes: the rod and the tape are at rest relative to each other.
2. Less than 50 m.
3. Only the edge along the motion. The other two stay 1 m.

### A tilted rod

Length contraction acts only along the motion. So for a rod that is tilted to the direction of motion, split the rod into components.

@ point method | **Length and angle of a moving tilted rod.** (1) In the rod's rest frame write its components along and across the motion: $L_{0x}=L_0\cos\theta_0$ and $L_{0y}=L_0\sin\theta_0$. (2) Contract only the component along the motion: $L_x=L_{0x}\sqrt{1-u^2/c^2}$, $L_y=L_{0y}$. (3) Recombine by Pythagoras: $L=\sqrt{L_x^2+L_y^2}$. (4) Find the angle from $\tan\theta=L_y/L_x$. The measured angle is larger than $\theta_0$, because only the $x$ component shrinks.

@ wide t-rod | A rod at rest (left) at angle $\theta_0$ to the $x$ axis, and the same rod moving along $x$ at speed $u$ (right): its $x$ component is contracted, its $y$ component is not, so the rod is shorter and steeper.

@ point seeit | A metre stick ($L_0=1.00$ m) makes $\theta_0=60^\circ$ with the $x$ axis in its rest frame and moves along $x$ at $u=0.80c$, so $\sqrt{1-u^2/c^2}=0.60$. Step 1: $L_{0x}=0.500$ m, $L_{0y}=0.866$ m. Step 2: $L_x=0.500\times0.60=0.300$ m, $L_y=0.866$ m. Step 3: $L=\sqrt{0.090+0.750}=0.917$ m. Step 4: $\tan\theta=0.866/0.300=2.89$, $\theta=70.9^\circ$, steeper than $60^\circ$.

@ example t-rodex | A rod of proper length $2.0$ m makes $30^\circ$ with the $x$ axis in its rest frame. It moves along the $x$ axis at $0.60c$.
@ check | Find the $x$ and $y$ components of its length measured by a stationary observer.
@ check | Find the measured length.
@ check | Find the angle the moving rod makes with the $x$ axis.

(A question may write the speed of the rod as $v$ instead of $u$; it is the same quantity.)

@ card
**Summary card: length**

- **Proper length**: $L_0$, measured at rest relative to the object. Example: the rod beside the tape.
- **Length contraction**: $L=L_0\sqrt{1-u^2/c^2}=L_0/\gamma$, along the motion only. Example: $u=0.6c$, $L=0.8L_0$.
- **Speed for a contraction**: $u=c\sqrt{1-(L/L_0)^2}$. Example: $L=0.6L_0$ gives $u=0.8c$.
- **Tilted rod**: contract $L_x$ only; $L=\sqrt{L_x^2+L_y^2}$, $\tan\theta=L_y/L_x$. Example: 1 m at $60^\circ$, $0.8c$: 0.917 m at $70.9^\circ$.
- **Who measures what**: proper length where the object is at rest; proper time where the events are at one place. Example: the Earth has the air's proper length, the muon its proper lifetime.
@ end

### Check answers: What contraction means

4. $u=c\sqrt{1-0.36}=0.80c$.
5. $u=c\sqrt{1-0.64}=0.60c$.
6. $\sqrt{1-0.0784}=\sqrt{0.9216}=0.96$: shortened by 4 %.
7. The Earth observer: the air is at rest relative to the Earth.
8. $L=6.0/15.8=0.38$ km $=380$ m.
9. $380/(0.998\times3.00\times10^8)=1.27\times10^{-6}$ s $=1.27\ \mu$s: yes, shorter than $2.2\ \mu$s.
10. O measures the rocket as 80 m, its contracted length, so $L_0=80/\sqrt{1-0.36}=80/0.8=100$ m.
11. $D=80\times0.8=64$ m.
12. O (and anyone at rest on the station).

### Practice

1. a) What are meant by the proper length and the relativistic length of a rod? How are they related?\
   b) A spaceship has a proper length of 120 m. What length does an observer measure when it passes at $0.60c$?
2. How fast must a rod move along its length for its measured length to be one quarter of its proper length? Give the speed as a fraction of $c$.
3. A rod of proper length $1.5$ m makes an angle of $45^\circ$ with the $x$ axis in its rest frame. It moves along the $x$ axis at $0.80c$.\
   a) Find the length of the rod measured by a stationary observer.\
   b) Find the angle the rod makes with the $x$ axis for that observer.

### Check answers: A tilted rod

13. $L_x=2.0\cos30^\circ\times0.80=1.73\times0.80=1.39$ m; $L_y=2.0\sin30^\circ=1.0$ m.
14. $L=\sqrt{1.39^2+1.0^2}=1.71$ m.
15. $\tan\theta=1.0/1.39=0.722$, so $\theta=35.8^\circ$.
