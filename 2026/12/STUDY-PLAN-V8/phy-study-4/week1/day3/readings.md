# Week 1 · Day 3 readings

Each reading starts with its questions (printed by the builder from the index), then teaches everything they need. The answers to each topic's checks come at the end of the next topic; the last topic's answers come after Practice.

## Product rules and second derivatives
@ Electrodynamics I: E8, E9, E10

### The three first derivatives again

Day 2 built three derivatives from the **del operator** $\nabla=\hat{\mathbf x}\,\partial/\partial x+\hat{\mathbf y}\,\partial/\partial y+\hat{\mathbf z}\,\partial/\partial z$. Here $\hat{\mathbf x},\hat{\mathbf y},\hat{\mathbf z}$ are the unit vectors along the axes, and $\partial/\partial x$ means “differentiate with respect to $x$ and keep $y$, $z$ fixed”.

| Derivative | Formula | Result |
| --- | --- | --- |
| gradient $\nabla f$ of a scalar | $\hat{\mathbf x}\,\partial f/\partial x+\hat{\mathbf y}\,\partial f/\partial y+\hat{\mathbf z}\,\partial f/\partial z$ | vector |
| divergence $\nabla\cdot\mathbf A$ of a vector | $\partial A_x/\partial x+\partial A_y/\partial y+\partial A_z/\partial z$ | scalar |
| curl $\nabla\times\mathbf A$ of a vector | $x$ part $\partial A_z/\partial y-\partial A_y/\partial z$; cycle $x,y,z$ | vector |

A **scalar** is one number at each point (temperature). A **vector** has a size and a direction at each point (water velocity). $A_x$ is the $x$ component of $\mathbf A$.

@ point prerequisite | **The product rule (calculus).** For two functions of $x$, $\dfrac{d}{dx}(fg)=f\dfrac{dg}{dx}+g\dfrac{df}{dx}$. Example: with $f=x^2$ and $g=x^3$ the product is $x^5$, and $x^2(3x^2)+x^3(2x)=5x^4$.

### Product rules

Sums are easy: the gradient, divergence and curl of a sum are the sums of the separate ones, and a constant $c$ comes outside, for example $\nabla\cdot(c\mathbf A)=c\,(\nabla\cdot\mathbf A)$. Products need care.

@ cue k-product | A **vector product rule** says how $\nabla$ acts on a product of two functions. There are six, because a product can be a scalar ($fg$ or $\mathbf A\cdot\mathbf B$) or a vector ($f\mathbf A$ or $\mathbf A\times\mathbf B$). Each scalar product has a gradient rule, and each vector product has a divergence rule and a curl rule.
@ check | $f$ and $g$ are scalar functions and $\mathbf A$ is a vector function. Is $f\mathbf A$ a scalar or a vector?

The six rules. Rules (i) and (ii) are gradients, (iii) and (iv) divergences, (v) and (vi) curls.

$$\begin{aligned}
\text{(i)}\quad&\nabla(fg)=f\,\nabla g+g\,\nabla f\\
\text{(ii)}\quad&\nabla(\mathbf A\cdot\mathbf B)=\mathbf A\times(\nabla\times\mathbf B)+\mathbf B\times(\nabla\times\mathbf A)\\
&\qquad\qquad\quad+(\mathbf A\cdot\nabla)\mathbf B+(\mathbf B\cdot\nabla)\mathbf A\\
\text{(iii)}\quad&\nabla\cdot(f\mathbf A)=f\,(\nabla\cdot\mathbf A)+\mathbf A\cdot(\nabla f)\\
\text{(iv)}\quad&\nabla\cdot(\mathbf A\times\mathbf B)=\mathbf B\cdot(\nabla\times\mathbf A)-\mathbf A\cdot(\nabla\times\mathbf B)\\
\text{(v)}\quad&\nabla\times(f\mathbf A)=f\,(\nabla\times\mathbf A)-\mathbf A\times(\nabla f)\\
\text{(vi)}\quad&\nabla\times(\mathbf A\times\mathbf B)=(\mathbf B\cdot\nabla)\mathbf A-(\mathbf A\cdot\nabla)\mathbf B\\
&\qquad\qquad\quad+\mathbf A\,(\nabla\cdot\mathbf B)-\mathbf B\,(\nabla\cdot\mathbf A)
\end{aligned}$$

Rules (ii) and (vi) use a new symbol.

@ cue k-along | The **operator** $\mathbf A\cdot\nabla=A_x\,\partial/\partial x+A_y\,\partial/\partial y+A_z\,\partial/\partial z$ measures change along the arrow $\mathbf A$, weighted by its size. It acts on each component of $\mathbf B$ in turn, so $(\mathbf A\cdot\nabla)\mathbf B$ is a vector. It is not the divergence $\nabla\cdot\mathbf A$.
@ check | $\mathbf A=2\,\hat{\mathbf x}$ and $\mathbf B=x\,\hat{\mathbf y}$. Find $(\mathbf A\cdot\nabla)\mathbf B$.

**Where a rule comes from.** Every rule is the ordinary product rule used three times. Take rule (iii).

@ just
*Proof.* The components of $f\mathbf A$ are $fA_x$, $fA_y$, $fA_z$, so the divergence is

$$\nabla\cdot(\textcolor{warmdeep}{f}\textcolor{accent}{\mathbf A})=\frac{\partial(\textcolor{warmdeep}{f}\textcolor{accent}{A_x})}{\partial x}+\frac{\partial(\textcolor{warmdeep}{f}\textcolor{accent}{A_y})}{\partial y}+\frac{\partial(\textcolor{warmdeep}{f}\textcolor{accent}{A_z})}{\partial z}.$$

The product rule splits the first term in two:

$$\frac{\partial(\textcolor{warmdeep}{f}\textcolor{accent}{A_x})}{\partial x}=\textcolor{warmdeep}{f}\,\frac{\partial\textcolor{accent}{A_x}}{\partial x}+\textcolor{accent}{A_x}\,\frac{\partial\textcolor{warmdeep}{f}}{\partial x}.$$

The $y$ and $z$ terms split the same way. Collect the three terms with $f$, then the three with $\mathbf A$:

$$\nabla\cdot(\textcolor{warmdeep}{f}\textcolor{accent}{\mathbf A})=\textcolor{warmdeep}{f}\,(\nabla\cdot\textcolor{accent}{\mathbf A})+\textcolor{accent}{\mathbf A}\cdot\nabla\textcolor{warmdeep}{f}.\qquad\blacksquare$$

So a divergence appears either because the arrows spread ($\nabla\cdot\mathbf A$) or because they grow stronger along their own direction ($\mathbf A\cdot\nabla f$).
@ end

@ example t-fa | A scalar $f=x^2$ multiplies the vector $\mathbf A=x\,\hat{\mathbf x}+y\,\hat{\mathbf y}$. The arrows of $f\mathbf A$ are drawn in the figure; the dashed lines mark $f=$ constant.
@ check | Find $\nabla\cdot\mathbf A$ and $\nabla f$.
@ check | Use rule (iii) to find $\nabla\cdot(f\mathbf A)$.
@ check | Write out $f\mathbf A$ and take its divergence directly. Give the result.

@ cue k-quotient | A **quotient rule** gives a derivative of a ratio with $g\neq0$. It follows from a product rule, using $f/g=f\times(1/g)$: $\nabla(f/g)=(g\,\nabla f-f\,\nabla g)/g^2$.
@ check | $f=x$ and $g=y$. Find $\nabla(f/g)$ at the point $(1,1,0)$.

@ point method | **Choosing a rule.** (1) Say whether the product is a scalar or a vector. (2) Say which derivative is asked: gradient, divergence or curl. (3) Pick the rule with that pair, and check that both sides are the same kind of object: a vector must equal a vector.

@ point seeit | To find $\nabla\times(f\mathbf A)$: the product $f\mathbf A$ is a vector (1), the derivative is a curl (2), so the pair is rule (v) (3). Both sides are vectors.

### Check answers: The three first derivatives again

### Second derivatives

Apply $\nabla$ twice. The gradient $\nabla T$ is a vector, so we can take its divergence or its curl. The divergence $\nabla\cdot\mathbf v$ is a scalar, so we can take only its gradient. The curl $\nabla\times\mathbf v$ is a vector, so we can take its divergence or its curl. Here $T$ is a scalar function and $\mathbf v$ a vector function.

@ cue k-five | A **second derivative** of a field applies $\nabla$ twice. There are exactly five kinds: divergence of gradient, curl of gradient, gradient of divergence, divergence of curl and curl of curl.
@ check | Which of these is meaningless: the curl of a divergence, or the curl of a curl?

@ wide t-second | The five second derivatives. Follow the arrows from the field on the left: the first derivative fixes which second derivative is allowed.

### The Laplacian

**(1) Divergence of gradient.** First take the gradient, then dot $\nabla$ into it:

$$\begin{aligned}\nabla T&=\frac{\partial T}{\partial x}\hat{\mathbf x}+\frac{\partial T}{\partial y}\hat{\mathbf y}+\frac{\partial T}{\partial z}\hat{\mathbf z},\\\nabla\cdot(\nabla T)&=\frac{\partial^2T}{\partial x^2}+\frac{\partial^2T}{\partial y^2}+\frac{\partial^2T}{\partial z^2}.\end{aligned} \tag{1.42}$$

Here $\partial^2T/\partial x^2$ means “differentiate twice with respect to $x$”.

@ cue k-laplacian | The **Laplacian** of a scalar $T$ is $\nabla^2T=\nabla\cdot(\nabla T)$, the sum of the three second partial derivatives. It is a **scalar**: the divergence of a vector is always a scalar. Example: $T=x^2+3y^2$ has $\nabla^2T=2+6=8$.
@ check | $T=x^2+y^2+z^2$. Find $\nabla^2T$.

@ cue k-veclap | The **Laplacian of a vector** $\mathbf v$ is the vector $\nabla^2\mathbf v$ whose components are the Laplacians of $v_x$, $v_y$, $v_z$. So the Laplacian keeps the kind of object: scalar to scalar, vector to vector.
@ check | $\mathbf v=x^2\,\hat{\mathbf x}+3z^2\,\hat{\mathbf y}$. Find $\nabla^2\mathbf v$.

@ point seeit | $T=x^2y+z$. Twice in $x$: $\partial T/\partial x=2xy$, then $2y$. Twice in $y$: $x^2$, then $0$. Twice in $z$: $1$, then $0$. So $\nabla^2T=2y$: one number at each point, a scalar.

**What it measures.** In one variable $d^2T/dx^2>0$ means the graph bends upward: the point lies below the average of its neighbours. The Laplacian does this in three directions at once. At the bottom of a bowl $\nabla^2T>0$; at the top of a dome $\nabla^2T<0$.

@ wide t-bend | A point below the average of its two neighbours has a positive second derivative (left). A point above the average has a negative one (right).

@ example x-bowl | Two height functions: a bowl $T_1=x^2+y^2$ and a dome $T_2=9-2x^2-y^2$.
@ check | Find $\nabla^2T_1$.
@ check | Find $\nabla^2T_2$.
@ check | Is the value of $T_2$ at the origin above or below the average of its neighbours?

### Check answers: Product rules

1. A vector: a number times a vector.
2. $(\mathbf A\cdot\nabla)\mathbf B=2\,\partial(x\hat{\mathbf y})/\partial x=2\,\hat{\mathbf y}$.
3. $\nabla\cdot\mathbf A=2$ and $\nabla f=2x\,\hat{\mathbf x}$.
4. $f(\nabla\cdot\mathbf A)+\mathbf A\cdot\nabla f=2x^2+x(2x)=4x^2$.
5. $f\mathbf A=x^3\hat{\mathbf x}+x^2y\,\hat{\mathbf y}$, divergence $3x^2+x^2=4x^2$: the same.
6. $\nabla(x/y)=\hat{\mathbf x}/y-x\,\hat{\mathbf y}/y^2$, which is $\hat{\mathbf x}-\hat{\mathbf y}$ at $(1,1,0)$.

### The curl of a gradient is zero

**(2) Curl of gradient.** The proof rests on one fact of calculus.

@ cue k-mixed | **Mixed partial derivatives** are equal: differentiating first in $y$ then in $x$ gives the same as the other order, $\dfrac{\partial^2T}{\partial x\,\partial y}=\dfrac{\partial^2T}{\partial y\,\partial x}$, when the second derivatives are continuous (no jumps).
@ check | $T=x^3y^2$. Find $\partial^2T/\partial x\,\partial y$ and compare it with $\partial^2T/\partial y\,\partial x$.

@ just
*Proof.* Let $\mathbf v=\nabla T$. Its components are

$$v_x=\frac{\partial T}{\partial x},\qquad v_y=\frac{\partial T}{\partial y},\qquad v_z=\frac{\partial T}{\partial z}.$$

The $x$ component of the curl is

$$\big(\nabla\times(\nabla T)\big)_x=\frac{\partial v_z}{\partial y}-\frac{\partial v_y}{\partial z}=\textcolor{accent}{\frac{\partial^2T}{\partial y\,\partial z}}-\textcolor{warmdeep}{\frac{\partial^2T}{\partial z\,\partial y}}.$$

The two terms are mixed partial derivatives of $T$ in opposite order, so they are equal:

$$\big(\nabla\times(\nabla T)\big)_x=0.$$

The $y$ and $z$ components vanish in the same way (cycle $x\to y\to z$). Hence

$$\nabla\times(\nabla T)=\mathbf 0\quad\text{for every }T.\qquad\blacksquare \tag{1.44}$$

A field that is a gradient can never swirl.
@ end

@ point check | It is tempting to say “$\nabla\times\nabla$ is zero because a vector crossed with itself is zero”. That is not a proof: $\nabla$ is an operator, not an ordinary vector. Write the components and use the equal mixed derivatives.

@ example t-gradcurl | Take $T=x^2y+yz$.
@ check | Find $\nabla T$.
@ check | Find the $x$ component of $\nabla\times(\nabla T)$, showing the two terms.
@ check | Can the field $\mathbf v=-y\,\hat{\mathbf x}+x\,\hat{\mathbf y}$ be the gradient of some $T$? Its curl is $2\hat{\mathbf z}$.

### Check answers: Second derivatives and the Laplacian

7. The curl of a divergence: a divergence is a scalar, and a scalar has no curl.
8. $\nabla^2T=2+2+2=6$.
9. $\nabla^2\mathbf v=2\,\hat{\mathbf x}+6\,\hat{\mathbf y}$.
10. $\nabla^2T_1=4$.
11. $\nabla^2T_2=-4-2=-6$.
12. Above: $\nabla^2T_2$ is negative (it is the top of the dome).

### The divergence of a curl is zero

**(3) Gradient of divergence**, $\nabla(\nabla\cdot\mathbf v)$, seldom appears in physics and has no special name. It is **not** the same as $\nabla^2\mathbf v$.

**(4) Divergence of curl.** Write the curl first, then take its divergence.

@ cue k-identity | A **vector identity** is an equation between derivatives that holds for every field, not only for some. Two of them are $\nabla\times(\nabla T)=\mathbf 0$ and $\nabla\cdot(\nabla\times\mathbf v)=0$.
@ check | Is $\nabla\cdot\mathbf v=0$ true for every field $\mathbf v$? (yes / no)

@ just
*Proof.* The curl of $\mathbf v$ is

$$\begin{aligned}\nabla\times\mathbf v={}&\hat{\mathbf x}\left(\frac{\partial v_z}{\partial y}-\frac{\partial v_y}{\partial z}\right)+\hat{\mathbf y}\left(\frac{\partial v_x}{\partial z}-\frac{\partial v_z}{\partial x}\right)\\&+\hat{\mathbf z}\left(\frac{\partial v_y}{\partial x}-\frac{\partial v_x}{\partial y}\right).\end{aligned}$$

Its divergence differentiates the three brackets in $x$, $y$ and $z$:

$$\begin{aligned}&\nabla\cdot(\nabla\times\mathbf v)=\\&\quad\textcolor{accent}{\frac{\partial^2v_z}{\partial x\,\partial y}-\frac{\partial^2v_z}{\partial y\,\partial x}}\\&\quad+\textcolor{warmdeep}{\frac{\partial^2v_y}{\partial z\,\partial x}-\frac{\partial^2v_y}{\partial x\,\partial z}}\\&\quad+\textcolor{method}{\frac{\partial^2v_x}{\partial y\,\partial z}-\frac{\partial^2v_x}{\partial z\,\partial y}}.\end{aligned}$$

Each line holds two equal mixed derivatives with opposite signs, so every line is zero:

$$\nabla\cdot(\nabla\times\mathbf v)=0.\qquad\blacksquare \tag{1.46}$$

The swirl of a field neither starts nor ends anywhere: it has no sources.
@ end

@ example t-divcurl | Take $\mathbf v=xy\,\hat{\mathbf x}+yz\,\hat{\mathbf y}+zx\,\hat{\mathbf z}$.
@ check | Find $\nabla\times\mathbf v$.
@ check | Find the divergence of your curl.
@ check | A field $\mathbf w$ has $\nabla\cdot\mathbf w=3$. Can $\mathbf w$ be the curl of some field?

### Check answers: The curl of a gradient is zero

13. Both equal $6x^2y$.
14. $\nabla T=2xy\,\hat{\mathbf x}+(x^2+z)\,\hat{\mathbf y}+y\,\hat{\mathbf z}$.
15. $\partial y/\partial y-\partial(x^2+z)/\partial z=1-1=0$.
16. No: a gradient has zero curl, and this curl is not zero.

### Curl of curl

**(5) Curl of curl** gives nothing new:

$$\nabla\times(\nabla\times\mathbf v)=\nabla(\nabla\cdot\mathbf v)-\nabla^2\mathbf v. \tag{1.47}$$

@ point seeit | $\mathbf v=y^2\,\hat{\mathbf x}$. Left side: $\nabla\times\mathbf v=-2y\,\hat{\mathbf z}$, and its curl is $-2\,\hat{\mathbf x}$. Right side: $\nabla\cdot\mathbf v=0$, and $\nabla^2\mathbf v=2\,\hat{\mathbf x}$, so $0-2\hat{\mathbf x}=-2\hat{\mathbf x}$. The two sides agree.

@ card
**Summary card: the five second derivatives**

- $\nabla\cdot(\nabla T)=\nabla^2T$: the Laplacian, a scalar. Example: $\nabla^2(x^2)=2$.
- $\nabla\times(\nabla T)=\mathbf 0$: always. Example: $\nabla(xy)$ has no swirl.
- $\nabla(\nabla\cdot\mathbf v)$: a vector, rarely needed. Example: $\nabla(2x)=2\hat{\mathbf x}$.
- $\nabla\cdot(\nabla\times\mathbf v)=0$: always. Example: the curl $2\hat{\mathbf z}$ has divergence 0.
- $\nabla\times(\nabla\times\mathbf v)=\nabla(\nabla\cdot\mathbf v)-\nabla^2\mathbf v$. Example: $\mathbf v=y^2\hat{\mathbf x}$ gives $-2\hat{\mathbf x}$.
@ end

@ example t-curlcurl | Take $\mathbf v=x^2\,\hat{\mathbf y}$.
@ check | Find $\nabla\times\mathbf v$ and then $\nabla\times(\nabla\times\mathbf v)$.
@ check | Find $\nabla\cdot\mathbf v$ and $\nabla^2\mathbf v$, and test Eq. (1.47).

### Practice

1. A scalar field is $\phi=3x^2y-z^3$.\
   a) Find the Laplacian of $\phi$.\
   b) State whether your answer is a scalar or a vector, and give its value at $(1,2,1)$.
2. Take $T=e^{x}\sin y+xz^2$.\
   a) Find the gradient of $T$.\
   b) Show by components that the curl of this gradient vanishes.
3. Take $\mathbf v=x^2z\,\hat{\mathbf x}+y^2x\,\hat{\mathbf y}+z^2y\,\hat{\mathbf z}$.\
   a) Find the curl of $\mathbf v$.\
   b) Verify that the divergence of this curl is zero.\
   c) Prove the same result for a general field.

### Check answers: The divergence of a curl and the curl of curl

17. No. It holds only for some fields.
18. $\nabla\times\mathbf v=-y\,\hat{\mathbf x}-z\,\hat{\mathbf y}-x\,\hat{\mathbf z}$.
19. $\partial(-y)/\partial x+\partial(-z)/\partial y+\partial(-x)/\partial z=0$.
20. No: the divergence of every curl is zero, and $3\neq0$.
21. $\nabla\times\mathbf v=2x\,\hat{\mathbf z}$; its curl is $-2\,\hat{\mathbf y}$.
22. $\nabla\cdot\mathbf v=0$ and $\nabla^2\mathbf v=2\,\hat{\mathbf y}$, so the right side is $-2\,\hat{\mathbf y}$: they agree.

## Line, surface and volume integrals: the gradient theorem
@ Electrodynamics I: E11

### Line integrals

Push a box along a floor and add up “force times small step” over the whole way. That sum is a line integral.

@ wide w-push | Pushing a crate along a winding path: at every step only the part of the force along the step does work.

@ cue k-line | A **line integral** $\displaystyle\int_a^b\mathbf v\cdot d\mathbf l$ adds, along a chosen path from point $a$ to point $b$, the dot product of the field $\mathbf v$ with each tiny step $d\mathbf l=dx\,\hat{\mathbf x}+dy\,\hat{\mathbf y}+dz\,\hat{\mathbf z}$. It is a **scalar**. Example: a constant force of 5 N along a 2 m straight step gives $10$ J.
@ check | A force of $3\,\hat{\mathbf x}$ N acts while a particle moves $4\,\hat{\mathbf y}$ m. What is $\int\mathbf F\cdot d\mathbf l$?

The dot product is $\mathbf v\cdot d\mathbf l=v_x\,dx+v_y\,dy+v_z\,dz$. It picks out only the part of $\mathbf v$ along the step.

@ cue k-loop | A **closed line integral** $\oint\mathbf v\cdot d\mathbf l$ is a line integral round a loop, so the start $a$ and the end $b$ are the same point. The circle on the sign says “closed path”. It is also called the circulation of $\mathbf v$.
@ check | A path goes from $(0,0)$ to $(1,0)$ and straight back to $(0,0)$. Is it a closed loop?

@ point method | **Evaluating a line integral.** (1) Split the path into straight or curved pieces. (2) On each piece write which coordinates are fixed, so their $d$ is zero, or how $y$ depends on $x$. (3) Put the values into $v_x\,dx+v_y\,dy+v_z\,dz$, so that one variable is left. (4) Integrate and add the pieces.

@ point seeit | $\mathbf v=y\,\hat{\mathbf x}$ from $(0,0)$ to $(1,2)$. Path A goes along $x$ first: on it $y=0$, so it gives $0$, and on the upward piece $dx=0$, so it gives $0$. Total $0$. Path B is the straight line $y=2x$: $\int_0^1 2x\,dx=1$. Two paths, two answers.

@ example t-paths | The field is $\mathbf v=2y\,\hat{\mathbf x}+x\,\hat{\mathbf y}$. Path 1 goes from $O$ $(0,0)$ along the $x$ axis to $(2,0)$ and then up to $b$ $(2,1)$. Path 2 is the straight line $y=x/2$ from $O$ to $b$.
@ check | Find the integral along path 1.
@ check | Find the integral along path 2.
@ check | Go out along path 1 and come back along path 2. What is $\oint\mathbf v\cdot d\mathbf l$?

### Surface and volume integrals

Rain falls through an open window frame. The amount per second depends on the speed of the rain, the area of the frame and the angle of the frame.

@ wide w-rain | The rain caught through a frame depends on how the frame is turned: only the flow across the surface counts.

@ cue k-da | An **area element** $d\mathbf a$ is a tiny patch of a surface written as a vector: its size is the patch area and its direction is **perpendicular** to the patch. On the face $x=$ constant of a box, $d\mathbf a=\pm\,dy\,dz\,\hat{\mathbf x}$.
@ check | A patch lies flat in the $xy$ plane. Along which axis does $d\mathbf a$ point?

@ cue k-flux | A **surface integral** $\displaystyle\int_S\mathbf v\cdot d\mathbf a$, also called the **flux** of $\mathbf v$ through the surface $S$, adds the part of $\mathbf v$ that crosses each patch. Flow that runs along the surface adds nothing. Example: $\mathbf v=3\,\hat{\mathbf z}$ through a $2\times2$ square in the $xy$ plane gives flux $12$.
@ check | Water flows parallel to a net’s surface. What is the flux through the net?

@ wide w-balloon | A balloon is a closed surface: air leaving it crosses the skin outward everywhere.

@ cue k-closed | A **closed surface** wraps a volume completely, like a balloon. Its integral is written $\oint$, and $d\mathbf a$ always points **outward**. An open surface (a sheet) has two sides, so you must choose the direction.
@ check | Is the surface of a cube with its lid removed a closed surface? (yes / no)

@ cue k-volume | A **volume integral** $\displaystyle\int_V T\,d\tau$ adds a scalar $T$ over a volume $V$, with the **volume element** $d\tau=dx\,dy\,dz$. If $T$ is the mass per unit volume, the integral is the total mass.
@ check | A box of volume $2$ m$^3$ has a uniform density of $5$ kg/m$^3$. Find $\int_V T\,d\tau$.

@ example t-box | The field is $\mathbf v=x\,\hat{\mathbf x}+2\,\hat{\mathbf z}$. The cube $0\le x,y,z\le1$ is drawn with its outward normals.
@ check | Find the flux through the face $x=1$.
@ check | Find the flux through the face $x=0$.
@ check | Find the total outward flux through the faces $z=0$ and $z=1$ together.

### Check answers: Line integrals

1. $0$: the force is at right angles to the step.
2. Yes: it ends where it started.
3. On the first piece $y=0$ and $dy=0$, so it gives $0$. On the second $x=2$, $dx=0$: $\int_0^1 2\,dy=2$. Total $2$.
4. $y=x/2$, $dy=dx/2$: $\int_0^2\left(2\cdot\frac x2+x\cdot\frac12\right)dx=\int_0^2\frac{3x}{2}\,dx=3$.
5. $2-3=-1$.

### The fundamental theorem for gradients

First the one-variable version.

@ cue k-ftc | The **fundamental theorem of calculus** says that $\displaystyle\int_a^b\frac{df}{dx}\,dx=f(b)-f(a)$: adding all the small changes $df$ gives the total change, which depends only on the two end values.
@ check | $f(1)=4$ and $f(3)=10$. Find $\int_1^3 (df/dx)\,dx$.

Three variables work the same way. A small step $d\mathbf l$ changes the scalar $T(x,y,z)$ by $dT=\nabla T\cdot d\mathbf l$ (Day 2). Walk from $a$ to $b$ in many small steps and add all the changes. The changes add up to the total change.

@ just
*Proof.* Divide the path from $a$ to $b$ into tiny steps $d\mathbf l_1,d\mathbf l_2,\dots$ On each step the function changes by

$$dT=\textcolor{accent}{\nabla T}\cdot\textcolor{warmdeep}{d\mathbf l}=\frac{\partial T}{\partial x}dx+\frac{\partial T}{\partial y}dy+\frac{\partial T}{\partial z}dz.$$

The end of one step is the start of the next, so the sum of all the changes is the value at the end minus the value at the start:

$$\int_a^b dT=T(b)-T(a).$$

Replace $dT$ by the dot product:

$$\int_a^b\textcolor{accent}{(\nabla T)}\cdot\textcolor{warmdeep}{d\mathbf l}=T(b)-T(a).\qquad\blacksquare \tag{1.55}$$

The right side mentions only the two end points, so the path does not matter.
@ end

@ wide w-tower | Two ways to measure a tower: add the rise of every stair, or subtract the two end heights.

@ point seeit | **Meaning.** To find the height of a tower, climb the stairs and add the rise of every step (the left side), or read a height meter at the bottom and at the top and subtract (the right side). Both give the same number, by any stairway.

@ cue k-pathind | A line integral is **path independent** when every path between the same two points gives the same value. The line integral of a **gradient** always has this property (first corollary).
@ check | $\int_a^b\nabla T\cdot d\mathbf l=7$ along a straight path. What is it along a curved path from $a$ to $b$?

@ point method | **Second corollary.** Round a closed loop $a=b$, so $T(b)-T(a)=0$ and therefore $\oint\nabla T\cdot d\mathbf l=0$.

@ point seeit | $T=xy$. Go round the unit square with corners $(0,0)$, $(1,0)$, $(1,1)$, $(0,1)$. The four sides give $0$, $1$, $-1$, $0$, which add to $0$.

@ wide t-gradpaths | A function $T$ with contours $T=$ constant. Paths 1 and 2 both climb from the contour at $a$ to the contour at $b$, so both integrals equal $T(b)-T(a)$; the closed loop gives $0$.

@ point method | **Discussing the theorem in an answer.** (1) State $\int_a^b\nabla T\cdot d\mathbf l=T(b)-T(a)$. (2) Give the argument: $dT=\nabla T\cdot d\mathbf l$ on each step, then add. (3) State the two corollaries: path independence and zero round a loop. (4) Give the geometrical meaning with the tower. (5) Verify it for one function along two paths.

@ example t-verify | Take $T=x^2y$, with $a=(0,0)$ and $b=(1,2)$.
@ check | Find $\nabla T$.
@ check | Integrate $\nabla T\cdot d\mathbf l$ along the $x$ axis to $(1,0)$ and then up to $b$.
@ check | What does the theorem say the value must be?

### Check answers: Surface and volume integrals

6. The $z$ axis (perpendicular to the patch).
7. $0$: nothing crosses it.
8. No: with the lid off it does not wrap a volume.
9. $5\times2=10$ kg.
10. $x=1$, $d\mathbf a=dy\,dz\,\hat{\mathbf x}$: flux $=1\times1=1$.
11. $x=0$ there, so $\mathbf v\cdot d\mathbf a=0$: flux $0$.
12. $z=1$ gives $+2$, $z=0$ gives $-2$ (outward is $-\hat{\mathbf z}$): total $0$.

### Why this matters

Fields that are gradients are called **conservative**. A conservative force does the same work by every route between two points, so it has a potential energy. In electrostatics this is why one voltage can be given to each point.

@ point check | Path independence belongs to gradients, not to every field. In the field $2y\,\hat{\mathbf x}+x\,\hat{\mathbf y}$ above the two paths gave 2 and 3, so that field is not a gradient of any scalar.

### Practice

1. Take $T=x^2+3xy+z^2$, with $a=(0,0,0)$ and $b=(2,1,1)$.\
   a) Integrate $\nabla T\cdot d\mathbf l$ from $a$ to $b$ along the straight line.\
   b) Integrate it along the path that goes along $x$, then along $y$, then along $z$.\
   c) Compare both with $T(b)-T(a)$ and state the theorem used.

### Check answers: The fundamental theorem for gradients

13. $f(3)-f(1)=6$.
14. Also $7$.
15. $\nabla T=2xy\,\hat{\mathbf x}+x^2\,\hat{\mathbf y}$.
16. Along $x$ (where $y=0$): $0$. Up (where $x=1$): $\int_0^2 1\,dy=2$. Total $2$.
17. $T(b)-T(a)=1^2\times2-0=2$.

## Energy and the effective potential energy
@ Mechanics II: M9

### One number that stays constant

A planet of mass $m$ moves round a star of mass $M$ fixed at the origin. Its place is given by the distance $r$ from the star and the angle $\theta$. A dot means a time rate: $\dot r=dr/dt$ and $\dot\theta=d\theta/dt$. $G$ is the gravitational constant.

@ cue m-energy | The **total energy** $E$ of the planet is its kinetic energy plus its potential energy. Gravity is a conservative force, so $E$ stays **constant** during the motion.
@ check | A planet speeds up as it falls toward the star. Does its total energy $E$ increase, decrease or stay the same?

The velocity has a part along the radius, $\dot r$, and a part across it, $r\dot\theta$. These are at right angles, so

$$E=\tfrac12m\left(\dot r^2+r^2\dot\theta^2\right)-\frac{GMm}{r}.$$

On Day 2 you saw that the angular momentum $l=mr^2\dot\theta$ is constant for a central force. So $\dot\theta=l/mr^2$, and the angle drops out.

@ just
*Proof.* Put $\dot\theta=l/mr^2$ into the energy:

$$E=\tfrac12m\dot r^2+\tfrac12mr^2\left(\frac{l}{mr^2}\right)^2-\frac{GMm}{r}.$$

Simplify the middle term:

$$E=\textcolor{method}{\tfrac12m\dot r^2}+\textcolor{warmdeep}{\frac{l^2}{2mr^2}}-\textcolor{accent}{\frac{GMm}{r}}.\qquad\blacksquare \tag{10.9}$$

The energy now contains only one variable, $r$, and its rate $\dot r$.
@ end

@ example t-orbitvel | A planet with $m=2$ kg has at one instant $r=3$ m, $\dot r=4$ m/s and $\dot\theta=1$ rad/s. The potential energy there is $-30$ J.
@ check | Find the angular momentum $l$.
@ check | Find the radial part $\tfrac12m\dot r^2$ and the angular part $l^2/2mr^2$ of the kinetic energy.
@ check | Find the total energy $E$.

### The effective potential energy

@ cue m-radial | The **radial kinetic energy** $\tfrac12m\dot r^2$ is the part of the kinetic energy from moving **toward or away from** the centre. It is zero when the distance is not changing, even if the planet is still going round.
@ check | A planet moves in a circle about the star. What is its radial kinetic energy?

The other two terms depend only on the position $r$. They behave like a potential energy.

@ cue m-veff | The **effective potential energy** is $V_{\rm eff}(r)=\dfrac{l^2}{2mr^2}-\dfrac{GMm}{r}$. It is not a true potential energy, because its first term is really kinetic energy of the going-round motion. With it, $E=\tfrac12m\dot r^2+V_{\rm eff}$.
@ check | In $V_{\rm eff}=4/r^2-8/r$ (joules, $r$ in metres), find $V_{\rm eff}$ at $r=1$ and at $r=2$.

@ cue m-barrier | The **centrifugal term** $+\dfrac{l^2}{2mr^2}$ is **positive**. It grows very fast as $r\to0$ and pushes outward like a wall, the **centrifugal barrier**. It keeps a planet with $l\neq0$ from reaching the centre.
@ check | If $l$ is doubled at the same $r$, by what factor does this term grow?

@ cue m-gravterm | The **gravitational term** $-\dfrac{GMm}{r}$ is **negative**. It is the attraction: it pulls the planet inward and makes a **potential well**. It dies away slowly, so it wins at large $r$.
@ check | At very large $r$, is $V_{\rm eff}$ slightly positive or slightly negative?

**Which term wins.** As $r\to0$, $1/r^2$ is far bigger than $1/r$, so $V_{\rm eff}$ is large and positive. As $r\to\infty$, $1/r^2$ is far smaller than $1/r$, so $V_{\rm eff}$ is small and negative. In between there is a lowest point.

@ wide t-veff | The effective potential energy (thick) is the sum of the positive centrifugal term (upper dashed curve) and the negative gravitational term (lower dashed curve). The curve is high near $r=0$, dips to a minimum at $r_c$, and rises toward zero from below.

**The lowest point.** Set the slope to zero:

$$\frac{dV_{\rm eff}}{dr}=-\frac{l^2}{mr^3}+\frac{GMm}{r^2}=0,$$

$$r_c=\frac{l^2}{GMm^2},\qquad V_{\min}=-\frac{G^2M^2m^3}{2l^2}.$$

$r_c$ is the radius at which the pull of gravity is just what the circular motion needs.

@ example t-veffnum | Take $V_{\rm eff}(r)=4/r^2-8/r$ (joules, $r$ in metres).
@ check | At what $r$ is $V_{\rm eff}=0$?
@ check | At what $r$ is $V_{\rm eff}$ lowest?
@ check | What is that lowest value?

### Check answers: One number that stays constant

1. It stays the same: kinetic energy rises as potential energy falls.
2. $l=mr^2\dot\theta=2\times9\times1=18$ kg m$^2$/s.
3. Radial: $\tfrac12\times2\times16=16$ J. Angular: $18^2/(2\times2\times9)=9$ J.
4. $E=16+9-30=-5$ J.

### Energy diagrams and turning points

@ wide w-well | An energy diagram works like a ball in a trough: the total energy sets how high up the sides it can reach.

@ cue m-diagram | An **energy diagram** draws $V_{\rm eff}$ against $r$ with the total energy $E$ as a horizontal line. The height of the line above the curve is $\tfrac12m\dot r^2$. Since a square is never negative, motion is possible only where **$E\ge V_{\rm eff}$**.
@ check | At some $r$, $V_{\rm eff}=5$ J and $E=3$ J. Can the planet be there?

Rearranging Eq. (10.9) gives the radial speed:

$$\tfrac12m\dot r^2=E-V_{\rm eff},\qquad\dot r=\pm\sqrt{\frac{2}{m}\big[E-V_{\rm eff}(r)\big]}. \tag{10.12}$$

@ cue m-turning | A **turning point** is a distance where $E=V_{\rm eff}$. There $\dot r=0$: the planet stops moving in or out and reverses. It does **not** stop: it still moves round with $\dot\theta=l/mr^2$.
@ check | At a turning point $r=2$ m with $l\neq0$, is the planet at rest?

@ wide t-levels | Four energies on one effective potential curve. $E_1>0$ and $E_0=0$ meet the curve once; a negative $E_2$ meets it twice, at $r_2$ and $r_3$; $E_3$ only touches the minimum.

@ cue m-bound | In **bound** motion $r$ stays between two limits, so the planet never escapes. This happens when **$E<0$**.
@ check | A body has $E=-2$ J. Can it get infinitely far from the star?

@ cue m-unbound | In **unbound** motion the body comes in from far away, turns once at the closest point and goes back to infinity. This happens when **$E\ge0$**.
@ check | How many turning points does a body with $E=+4$ J have?

@ cue m-conic | A **conic section** is a curve cut from a cone by a flat plane: circle, ellipse, parabola or hyperbola. The orbit is one of these four, and the energy decides which.
@ check | Which of the four conics are closed curves?

| Energy | Turning points | Motion | Orbit |
| --- | --- | --- | --- |
| $E>0$ | one | unbound, still moving far away | hyperbola |
| $E=0$ | one | unbound, speed falls to zero far away | parabola |
| $V_{\min}<E<0$ | two | bound, $r$ oscillates | ellipse |
| $E=V_{\min}$ | one radius at all times | bound, $r$ constant | circle |

@ wide t-conics | The four kinds of orbit about a star (the dot), all with the same closest distance on the right: circle, ellipse, parabola and hyperbola.

@ point seeit | $V_{\rm eff}=4/r^2-8/r$ and $E=-3$ J. Turning points: $4/r^2-8/r=-3$, so $3r^2-8r+4=0$, giving $r=\tfrac23$ m and $r=2$ m. Two turning points and $E<0$: a bound, elliptical orbit.

@ point method | **Answering “effective potential” questions.** (1) Write $V_{\rm eff}=l^2/2mr^2-GMm/r$ and name every symbol. (2) Positive term: centrifugal barrier, strong at small $r$. (3) Negative term: gravitational attraction, stronger at large $r$. (4) Draw both terms and their sum, with axes labelled. (5) Mark the minimum (circle), $E<0$ (ellipse), $E=0$ (parabola), $E>0$ (hyperbola).

@ example t-levelsnum | For $V_{\rm eff}=4/r^2-8/r$ three bodies have energies $-4$ J, $-1.75$ J and $+5$ J.
@ check | Which body moves in a circle?
@ check | Find the two turning points for $E=-1.75$ J.
@ check | Name the kind of orbit for the body with $E=+5$ J.

### Check answers: The effective potential energy

5. Zero: $r$ does not change.
6. $V_{\rm eff}(1)=4-8=-4$ J; $V_{\rm eff}(2)=1-4=-3$ J.
7. By 4: the term goes as $l^2$.
8. Slightly negative: the gravitational term wins.
9. $4/r^2=8/r$ gives $r=0.5$ m.
10. $-8/r^3+8/r^2=0$ gives $r=1$ m.
11. $4-8=-4$ J.

### Practice

1. A planet moves round a fixed star with effective potential energy $V_{\rm eff}=9/r^2-12/r$ (joules, $r$ in metres).\
   a) State which term is the centrifugal one and which the gravitational one, with what each does.\
   b) Find the radius of the circular orbit and its energy.\
   c) Find the turning points for $E=-3$ J and name the orbit.\
   d) Sketch the curve and mark your results.

### Check answers: Energy diagrams and turning points

12. No: $\tfrac12m\dot r^2$ would be $-2$ J.
13. No: it has no radial speed, but it still goes round.
14. No: with $E<0$ it is bound.
15. One.
16. The circle and the ellipse.
17. The body with $-4$ J: that is $V_{\min}$.
18. $4/r^2-8/r=-1.75$ gives $1.75r^2-8r+4=0$, so $7r^2-32r+16=0$: $r=4$ m and $r=\tfrac47$ m.
19. A hyperbola.

## Solving the radial equation of motion
@ Mechanics II: MM10

### From second order to first order

Day 2 gave the radial equation of the planet (mass $m$, star of mass $M$, angular momentum $l$):

$$\ddot r=\frac{l^2}{m^2r^3}-\frac{GM}{r^2}. \tag{10.5}$$

Here $\ddot r=d^2r/dt^2$. To “solve” it means to find $r$ as a function of the time $t$.

@ cue m-order | A **second-order differential equation** contains a second derivative such as $\ddot r$. A **first-order** equation contains only a first derivative such as $\dot r$. Each integration lowers the order by one.
@ check | Is $\dot r=3/r$ of first or second order?

**The trick.** Write the acceleration through the speed $v=\dot r$: by the chain rule $\ddot r=\dfrac{dv}{dt}=\dfrac{dv}{dr}\dfrac{dr}{dt}=v\dfrac{dv}{dr}$. Now Eq. (10.5) can be integrated over $r$, and the result is the energy equation. So we may start from the energy at once.

@ just
*Proof.* Put $\ddot r=v\,dv/dr$ into the radial equation and multiply by $m\,dr$:

$$mv\,dv=\left(\frac{l^2}{mr^3}-\frac{GMm}{r^2}\right)dr.$$

Integrate both sides. The constant of integration is called $E$:

$$\tfrac12mv^2=E-\textcolor{warmdeep}{\frac{l^2}{2mr^2}}+\textcolor{accent}{\frac{GMm}{r}}.$$

Solve for $v=\dot r$:

$$\frac{dr}{dt}=\pm\sqrt{\frac{2}{m}\left(E-\textcolor{warmdeep}{\frac{l^2}{2mr^2}}+\textcolor{accent}{\frac{GMm}{r}}\right)}.\qquad\blacksquare \tag{10.13}$$

Take $+$ when the planet moves outward and $-$ when it moves inward.
@ end

@ example t-speed | A particle with $m=2$ kg and $l=2$ kg m$^2$/s has potential energy $-6/r$ (joules) and energy $E=-2$ J.
@ check | Find $l^2/2mr^2$ and $-6/r$ at $r=1$ m.
@ check | Find the radial speed at $r=1$ m.

### Separating the variables

@ cue m-separate | To **separate the variables** is to put everything with $r$ on one side and everything with $t$ on the other, so that each side can be integrated on its own.
@ check | Separate the variables in $dr/dt=3r^2$.

Divide Eq. (10.13) by the square root and integrate from the start, $r=r_0$ at $t=0$, taking outward motion:

$$t=\int_{r_0}^{r}\frac{dr'}{\sqrt{\dfrac{2}{m}\left(E-\dfrac{l^2}{2mr'^2}+\dfrac{GMm}{r'}\right)}}.$$

The prime on $r'$ only marks the variable that runs inside the integral.

@ cue m-quadrature | A solution **as an integral** (also called a quadrature) gives the answer as a definite integral that can be worked out, by formula or by computer. Here it gives the time $t$ needed to reach the distance $r$.
@ check | In this solution, which is given as a function of which: $t$ of $r$, or $r$ of $t$?

@ cue m-invert | To **invert** $t(r)$ is to solve it for $r$, giving $r(t)$. In principle this finishes the problem; in practice it often cannot be written as a simple formula.
@ check | If $t=r^2/4$ for $r\ge0$, find $r(t)$.

@ cue m-constants | The **constants of the motion** $E$ and $l$, with the starting values $r_0$ and $\theta_0$, are the four numbers that pick one motion out of all the solutions. Two second-order equations need four.
@ check | How many constants are needed to fix the motion in $r$ and $\theta$?

**The angle.** Once $r(t)$ is known, $\dot\theta=l/mr^2$ gives the angle by one more integral:

$$\theta(t)=\theta_0+\int_0^t\frac{l}{m\,r(t')^2}\,dt'.$$

@ wide t-flow | The route of the solution: radial equation, one integration to the energy equation, separation and a second integration to $t(r)$, inversion to $r(t)$, and a last integration to $\theta(t)$.

@ example t-circle | A particle with $m=2$ kg and $l=8$ kg m$^2$/s moves on a circle of radius $r_0=2$ m, with $\theta_0=0$.
@ check | What is $\dot r$ on this circle?
@ check | Find $\dot\theta$.
@ check | Find $\theta$ at $t=3$ s.

### Check answers: From second order to first order

1. First order.
2. $l^2/2mr^2=4/4=1$ J and $-6/r=-6$ J.
3. $\dot r=\sqrt{(2/2)(-2-1+6)}=\sqrt3=1.73$ m/s.

### A case that can be finished: the parabolic orbit

For $E=0$ the integral has a simple form. Write $k=GMm$ and $a=l^2/2m$, both constant.

@ cue m-parabolic | The **parabolic case** is the motion with total energy **$E=0$**. The body just escapes. Its closest distance is where $k/r=a/r^2$, that is $r_{\min}=a/k=l^2/2GMm^2$.
@ check | For $k=1$ and $a=1$ (SI units), find $r_{\min}$.

@ just
*Proof.* With $E=0$, Eq. (10.13) becomes

$$\frac{dr}{dt}=\sqrt{\frac{2}{m}\,\frac{kr-a}{r^2}},\qquad\text{so}\qquad dt=\sqrt{\frac m2}\,\frac{r\,dr}{\sqrt{kr-a}}.$$

Put $\textcolor{warmdeep}{u^2}=kr-a$, so that $r=(u^2+a)/k$ and $dr=2u\,du/k$:

$$dt=\sqrt{\frac m2}\,\frac{2}{k^2}\left(\textcolor{warmdeep}{u^2}+a\right)du.$$

Integrate from the closest point, where $\textcolor{warmdeep}{u}=0$ and $t=0$:

$$\begin{aligned}t&=\sqrt{\frac m2}\,\frac{2}{k^2}\left(\frac{u^3}{3}+au\right)\\&=\frac{\sqrt{2m}}{3k^2}\,(kr+2a)\sqrt{kr-a}.\qquad\blacksquare\end{aligned}$$

The formula gives $t$ for a chosen $r$, but solving it for $r$ means solving a cubic.
@ end

@ example x-comet | A comet-like particle has $m=2$ kg, $l=2$ kg m$^2$/s and $E=0$, with $k=1$ J m.
@ check | Find $a$ and $r_{\min}$.
@ check | How long does it take to go from $r_{\min}$ to $r=2$ m?
@ check | How long from $r_{\min}$ to $r=5$ m?

@ point method | **Answering “solve the radial equation”.** (1) State the radial equation. (2) Use $\ddot r=v\,dv/dr$, or energy conservation, to get $\dot r$. (3) Separate and write $t=\int dr/\dot r$. (4) Say that inverting gives $r(t)$ and that $\theta(t)$ follows from $\dot\theta=l/mr^2$. (5) Name the four constants.

@ point check | $r(t)$ (where the planet is at a given time) is not the same as $r(\theta)$ (the shape of the path). This reading finds $r(t)$; the shape of the path is found later.

### Check answers: Separating the variables

4. $dr/r^2=3\,dt$.
5. $t$ is given as a function of $r$.
6. $r=2\sqrt t$.
7. Four.
8. $\dot r=0$: the radius is constant.
9. $\dot\theta=l/mr_0^2=8/(2\times4)=1$ rad/s.
10. $\theta=3$ rad.

### Practice

1. A particle of mass $m=2$ kg moves along a radius ($l=0$) with total energy $E=0$, under the potential energy $-9/r$ joules ($r$ in metres). It is moving **inward**.\
   a) Write $dr/dt$ as a function of $r$.\
   b) Separate the variables and find the time taken to go from $r=4$ m to $r=1$ m.\
   c) Find the speed at $r=1$ m.

### Check answers: A case that can be finished

11. $r_{\min}=a/k=1$ m.
12. $a=l^2/2m=1$ J m$^2$, so $r_{\min}=1$ m.
13. $t=\dfrac{\sqrt4}{3}(2+2)\sqrt{2-1}=\dfrac83$ s.
14. $t=\dfrac23(5+2)\sqrt4=\dfrac{28}{3}$ s.

## Relativistic velocity addition
@ Modern Physics: PM9

### The old rule and why it fails

Two observers: $O$ stands on the ground, and $O'$ rides in a ship that moves at speed $u$ away from $O$. The ship sends out a particle forward. $O'$ measures its speed as $v'$. $O$ measures its speed as $v$.

@ wide w-ship | $O$ watches from the ground while $O'$ rides in the moving ship and sends a particle forward.

@ cue p-galilean | The **classical (Galilean) velocity rule** simply adds: $v=v'+u$. It works at everyday speeds.
@ check | A ball is thrown forward at 10 m/s inside a train moving at 20 m/s. What speed does a person on the ground measure?

For light the rule gives $v=c+u$, more than $c$. Einstein’s second postulate (Day 2) says every inertial observer measures $c=3.0\times10^8$ m/s. So the rule must change.

@ cue p-frames | **Which speed is whose.** $u$ is the speed of $O'$ **relative to** $O$; $v'$ is the particle’s speed **relative to** $O'$; $v$ is its speed **relative to** $O$. Mixing up $v$ and $v'$ is the usual mistake.
@ check | A ship leaves Earth at $0.6c$ and fires a probe at $0.3c$ measured from the ship. Which symbol is $0.3c$?

### Deriving the law

Time intervals and lengths change between observers. From Day 2: a moving clock runs slow, $\Delta t=\gamma\Delta t_0$, and a moving length contracts, $L=L_0/\gamma$, where $\gamma=1/\sqrt{1-u^2/c^2}$. Here $\Delta t_0$ and $L_0$ are measured by the observer at rest with the device.

@ cue p-device | The **timing device** is a gedanken (thought) experiment: a source $P$ shoots a particle to a flash bulb $F$ a distance $L_0$ away; the bulb’s light returns to a detector $D$ beside $P$. The round trip is one tick.
@ check | In the device’s own frame, what travels on the way out and what on the way back?

@ wide t-device | The device rides with $O'$ and moves to the right at $u$ relative to $O$. Out: the particle. Back: the light flash.

**Time for $O'$.** The particle covers $L_0$ at $v'$ and the light returns at $c$:

$$\Delta t_0=\frac{L_0}{v'}+\frac{L_0}{c}. \tag{2.14}$$

**Time for $O$.** The length is $L$. On the way out the particle must cover $L$ and also catch the bulb, which moves away. On the way back the light meets the detector, which comes toward it.

@ just
*Proof.* Out, the particle goes $v\,\Delta t_1$, which is the length plus the distance the bulb moved:

$$v\,\Delta t_1=L+u\,\Delta t_1\quad\Rightarrow\quad\Delta t_1=\frac{L}{v-u}.$$

Back, the light goes $c\,\Delta t_2$, the length less the distance the detector moved:

$$c\,\Delta t_2=L-u\,\Delta t_2\quad\Rightarrow\quad\Delta t_2=\frac{L}{c+u}.$$

Add the two times:

$$\Delta t=\Delta t_1+\Delta t_2=\frac{L\,(c+v)}{(v-u)(c+u)}.$$

Use $\Delta t=\textcolor{warmdeep}{\gamma}\,\Delta t_0$ with Eq. (2.14), and $L=L_0/\textcolor{warmdeep}{\gamma}$:

$$\frac{L_0\,(c+v)}{\textcolor{warmdeep}{\gamma}\,(v-u)(c+u)}=\textcolor{warmdeep}{\gamma}\,L_0\,\frac{c+v'}{v'c}.$$

Cancel $L_0$ and put $\gamma^2=\dfrac{c^2}{(c-u)(c+u)}$:

$$\frac{c+v}{v-u}=\frac{c\,(c+v')}{v'\,(c-u)}.$$

Cross-multiply and cancel the terms that appear on both sides:

$$v\,(c^2+uv')=c^2\,(v'+u).$$

Divide:

$$v=\frac{v'+u}{1+v'u/c^2}.\qquad\blacksquare \tag{2.17}$$

The top is the old rule; the bottom is the correction that keeps $v$ below $c$.
@ end

@ cue p-addlaw | The **relativistic velocity addition law** is $v=\dfrac{v'+u}{1+v'u/c^2}$ for motion along the direction of $u$. Speeds with opposite direction take a minus sign.
@ check | With $v'=0.5c$ and $u=0.5c$, find $v$.

@ point seeit | A ship moves at $u=0.6c$ and fires forward at $v'=0.6c$. Classical: $1.2c$. Relativistic: $v=1.2c/(1+0.36)=0.882c$, below $c$.

### Check answers: The old rule and why it fails

1. $30$ m/s.
2. It is $v'$, the speed relative to the ship.

### What the law says

@ cue p-limit | The **speed limit**: if $v'$ and $u$ are below $c$, then $v$ is also below $c$. If $v'=c$, then $v=(c+u)/(1+u/c)=c$. Light has speed $c$ for every observer.
@ check | A ship moving at $0.9c$ sends a light pulse forward. What speed does Earth measure?

@ cue p-lowspeed | The **low-speed limit**: when $v'u$ is tiny compared with $c^2$, the bottom is practically $1$ and $v\approx v'+u$. Relativity contains the old rule.
@ check | For $v'=u=300$ m/s, what is $v'u/c^2$, in powers of ten?

@ wide t-addgraph | The speed $v$ seen by $O$ against the ship speed $u$, for $v'=0.5c$. The dashed classical line passes $c$; the relativistic curve only approaches it.

@ cue p-inverse | The **inverse law** gives the speed for $O'$ when $O$’s value is known: $v'=\dfrac{v-u}{1-vu/c^2}$. It is Eq. (2.17) with $u$ replaced by $-u$ and the two speeds exchanged.
@ check | Earth measures a probe at $v=0.9c$; the ship moves at $u=0.6c$. Find $v'$.

@ point method | **Solving a velocity problem.** (1) Choose $O$ and $O'$ and the positive direction. (2) Write $u$, then decide whether the given particle speed is $v$ or $v'$. (3) Give each a sign. (4) Use Eq. (2.17) or its inverse. (5) Check that the answer is below $c$.

@ example x-back | A ship moves away from Earth at $0.8c$. It fires a capsule **backward** (toward Earth) at $0.5c$ measured from the ship.
@ check | Write $u$ and $v'$ with signs.
@ check | Find $v$, the capsule’s velocity relative to Earth.
@ check | Is the capsule moving toward Earth or away from it, as Earth sees it?

### Check answers: Deriving the law

3. Out, the particle; back, the light.
4. $v=c/1.25=0.8c$.

### Practice

1. Two particles leave a laboratory in exactly opposite directions, each at $0.75c$ relative to the laboratory.\
   a) What does the classical rule give for the speed of one seen from the other?\
   b) State which frame you take as $O'$ and give $u$ and $v$ with signs.\
   c) Find the relativistic value.

### Check answers: What the law says

5. $c$.
6. $9\times10^4/9\times10^{16}=10^{-12}$.
7. $v'=0.3c/(1-0.54)=0.652c$.
8. $u=+0.8c$, $v'=-0.5c$.
9. $v=0.3c/(1-0.4)=0.5c$.
10. Away: $v$ is positive.

## The relativistic Doppler effect
@ Modern Physics: P10

### The Doppler effect for sound

A siren sounds higher as the ambulance comes toward you and lower as it leaves.

@ cue p-doppler | The **Doppler effect** is the change in the observed frequency of a wave because the source and the observer move relative to each other. **Frequency** is the number of waves per second, in hertz (Hz).
@ check | A source moves away from you. Is the frequency you receive higher or lower than the emitted one?

For sound in air, with wave speed $v_s$, observer speed $v_O$ and source speed $v_S$, each measured **relative to the air**:

$$f'=f\,\frac{v_s\pm v_O}{v_s\mp v_S}.$$

Take the upper signs for motion toward each other. $f$ is the emitted frequency and $f'$ the received one.

@ cue p-medium | A **medium** is the material that carries a wave, such as air for sound. Because of the medium, sound gives one result when the source moves and a different one when the observer moves, even at the same relative speed.
@ check | Does light in empty space need a medium?

@ example x-siren | A source emits $900$ Hz. The speed of sound is $340$ m/s and the air is still.
@ check | The source moves toward you at $34$ m/s. What do you hear?
@ check | You move toward the resting source at $34$ m/s. What do you hear?

### Why light needs a new formula

Light needs no medium, and by Einstein’s first postulate no inertial frame is special. So the shift can depend only on the **relative** speed $u$ of source and observer.

@ cue p-proper | The **proper frequency** $f$ is the frequency measured in the rest frame of the source. It comes with a proper time: $N$ waves leave the source in $\Delta t_0=N/f$.
@ check | A source sends $600$ waves at its proper frequency $200$ Hz. Find $\Delta t_0$.

@ wide t-doppler | Seen by observer $O'$: the source moves away at $u$. While it sends out $N$ waves, the first wave travels $c\,\Delta t'$ toward $O'$ and the source travels $u\,\Delta t'$ the other way.

@ just
*Proof.* Let the source send $N$ waves. In the source frame this takes $\Delta t_0=N/f$. For $O'$ the source clock is moving, so the time is longer:

$$\Delta t'=\textcolor{warmdeep}{\gamma}\,\Delta t_0=\frac{\Delta t_0}{\sqrt{1-u^2/c^2}}.$$

For $O'$ the $N$ waves are spread over the distance $c\Delta t'+u\Delta t'$, so the wavelength is

$$\lambda'=\frac{(c+u)\,\Delta t'}{N}.$$

The frequency is $f'=c/\lambda'$:

$$f'=\frac{cN}{(c+u)\,\Delta t'}=f\,\frac{\Delta t_0}{\Delta t'}\,\frac{1}{1+u/c}.$$

Put in $\Delta t_0/\Delta t'=\sqrt{(1-u/c)(1+u/c)}$:

$$f'=f\sqrt{\frac{1-u/c}{1+u/c}}.\qquad\blacksquare \tag{2.22}$$

This is for source and observer **moving apart** along the line joining them.
@ end

@ cue p-shift | The **relativistic Doppler shift** is $f'=f\sqrt{\dfrac{1-u/c}{1+u/c}}$ for separation. For approach replace $u$ by $-u$: $f'=f\sqrt{\dfrac{1+u/c}{1-u/c}}$. Only the relative speed appears.
@ check | For $u=0.6c$ and separation, find $f'/f$.

@ point seeit | $u=0.8c$, moving apart: $f'/f=\sqrt{0.2/1.8}=1/3$. Moving together: $f'/f=\sqrt{1.8/0.2}=3$.

### Check answers: The Doppler effect for sound

1. Lower.
2. No.
3. $900\times340/306=1000$ Hz.
4. $900\times374/340=990$ Hz.

### Red shift and blue shift

Since $c=f\lambda$, a lower frequency means a longer wavelength:

$$\lambda'=\lambda\sqrt{\frac{1+u/c}{1-u/c}}\quad\text{(separating)}.$$

@ cue p-redshift | A **red shift** is a shift to a longer wavelength (lower frequency). It shows that source and observer are **moving apart**. Distant galaxies show it.
@ check | A spectral line of $500$ nm is received at $520$ nm. Is the source approaching or receding?

@ cue p-blueshift | A **blue shift** is a shift to a shorter wavelength (higher frequency). It shows that source and observer are **approaching**.
@ check | A star moves toward Earth. Which shift does its light show?

@ wide t-shiftgraph | The ratio $f'/f$ against $u/c$. Approach (upper curve) rises above 1; separation (lower curve) falls toward 0.

@ example x-galaxy | A galaxy’s line that is emitted at $500$ nm is received at $750$ nm.
@ check | Find the ratio $\lambda'/\lambda$ and its square.
@ check | Find $u/c$.

@ just
*Proof.* For $u$ much smaller than $c$ write $\beta=u/c$:

$$\frac{f'}{f}=(1-\beta)^{1/2}(1+\beta)^{-1/2}.$$

The binomial approximation $(1+x)^n\approx1+nx$ gives

$$\frac{f'}{f}\approx\left(1-\frac\beta2\right)\left(1-\frac\beta2\right).$$

Multiply and drop $\beta^2$:

$$\frac{f'}{f}\approx1-\beta.\qquad\blacksquare$$

At low speed the fractional shift equals the speed as a fraction of $c$. Example: $\beta=0.01$ gives $0.990$ (exact $0.99005$).
@ end

@ point method | **Answering “relativistic Doppler effect”.** (1) Define it and say that only the relative speed matters, since light has no medium. (2) Set up: $N$ waves, $\Delta t_0=N/f$. (3) Use $\Delta t'=\gamma\Delta t_0$ and $\lambda'=(c+u)\Delta t'/N$. (4) Get $f'$. (5) Write the approaching case and name red and blue shift.

@ example x-probe | A probe sends a radio signal of proper frequency $800$ MHz while it moves directly away from Earth at $0.6c$.
@ check | What frequency does Earth receive?
@ check | What would Earth receive if the probe approached at $0.6c$?

### Check answers: Why light needs a new formula

5. $\Delta t_0=600/200=3$ s.
6. $f'/f=\sqrt{0.4/1.6}=0.5$.

### Practice

1. A star emits a spectral line of wavelength $600$ nm in its own frame.\
   a) The star recedes at $0.28c$. Find the received wavelength and name the shift.\
   b) Find the received wavelength if it approaches at the same speed.\
   c) Explain why, unlike for sound, it makes no difference whether we say the star or the Earth is moving.

### Check answers: Red shift and blue shift

7. Receding (red shift).
8. A blue shift.
9. $1.5$; its square is $2.25$.
10. $(1+\beta)/(1-\beta)=2.25$ gives $\beta=1.25/3.25=0.385$.
11. $800\times0.5=400$ MHz.
12. $800\times2=1600$ MHz.
