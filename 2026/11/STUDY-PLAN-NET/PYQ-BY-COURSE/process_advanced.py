"""Curate, clean LaTeX, and sort mathematical-methods-advanced.json by topic."""
import json, os

HERE = "/home/ihjas/Documents/GitHub/SSC-FILES/2026/11/STUDY-PLAN-NET/PYQ-BY-COURSE"

# The 34 questions mapped with their clean LaTeX text, options, tag, and topic
QUESTIONS = [
    # =========================================================================
    # TOPIC 1: GREEN'S FUNCTIONS & DISTRIBUTIONS
    # =========================================================================
    {
        "topic": "Green's Functions & Distributions",
        "tag": "2013 December",
        "text": r"Fourier transform of the derivative of the Dirac $\delta$-function, namely $\delta'(x)$, is proportional to",
        "options": [
            "A. 0",
            "B. 1",
            "C. $\\sin k$",
            "D. $ik$"
        ]
    },
    {
        "topic": "Green's Functions & Distributions",
        "tag": "2020 November",
        "text": r"The Green's function for the differential equation $\frac{d^2x}{dt^2} + x = f(t)$, satisfying the initial conditions $x(0) = \frac{dx}{dt}(0) = 0$, is $$G(t, \tau) = \begin{cases} 0 & \text{for } 0 < t < \tau \\ \sin(t - \tau) & \text{for } t > \tau \end{cases}$$ The solution of the differential equation when the source $f(t) = \theta(t)$ (the Heaviside step function) is:",
        "options": [
            r"A. $\sin t$",
            r"B. $1 - \sin t$",
            r"C. $1 - \cos t$",
            r"D. $\cos^2 t - 1$"
        ]
    },

    # =========================================================================
    # TOPIC 2: PARTIAL DIFFERENTIAL EQUATIONS
    # =========================================================================
    {
        "topic": "Partial Differential Equations",
        "tag": "2013 June",
        "text": r"The solution of the partial differential equation $$\frac{\partial^2 u(x,t)}{\partial t^2} - \frac{\partial^2 u(x,t)}{\partial x^2} = 0$$ satisfying the boundary conditions $u(0, t) = 0 = u(L, t)$ and initial conditions $u(x, 0) = \sin(\pi x/L)$ and $\left.\frac{\partial u(x,t)}{\partial t}\right|_{t=0} = \sin(2\pi x/L)$ is:",
        "options": [
            r"A. $\sin(\pi x/L)\cos(\pi t/L) + \frac{L}{2\pi}\sin(2\pi x/L)\cos(2\pi t/L)$",
            r"B. $2\sin(\pi x/L)\cos(\pi t/L) - \sin(\pi x/L)\cos(2\pi t/L)$",
            r"C. $\sin(\pi x/L)\cos(2\pi t/L) + \frac{L}{\pi}\sin(2\pi x/L)\sin(\pi t/L)$",
            r"D. $\sin(\pi x/L)\cos(\pi t/L) + \frac{L}{2\pi}\sin(2\pi x/L)\sin(2\pi t/L)$"
        ]
    },
    {
        "topic": "Partial Differential Equations",
        "tag": "2015 June",
        "text": r"Let $f(x,t)$ be a solution of the wave equation $\frac{\partial^2f}{\partial t^2}=v^2\frac{\partial^2f}{\partial x^2}$ in one dimension. If at $t=0$, $f(x,0)=e^{-x^2}$ and $\frac{\partial f}{\partial t}(x,0)=0$ for all $x$, then $f(x,t)$ for all future times $t>0$ is described by",
        "options": [
            r"A. $e^{-(x^2-v^2t^2)}$",
            r"B. $e^{-(x-vt)^2}$",
            r"C. $\frac14e^{-(x-vt)^2}+\frac34e^{-(x+vt)^2}$",
            r"D. $\frac12\left[e^{-(x-vt)^2}+e^{-(x+vt)^2}\right]$"
        ]
    },
    {
        "topic": "Partial Differential Equations",
        "tag": "2014 June",
        "text": r"The function $\Phi(x, y, z, t) = \cos(z - vt) + \text{Re}(\sin(x + iy))$ satisfies the equation:",
        "options": [
            r"A. $\frac{1}{v^2}\frac{\partial^2\Phi}{\partial t^2} = \left(\frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} + \frac{\partial^2}{\partial z^2}\right)\Phi$",
            r"B. $\left(\frac{1}{v^2}\frac{\partial^2}{\partial t^2} + \frac{\partial^2}{\partial z^2}\right)\Phi = \left(\frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2}\right)\Phi$",
            r"C. $\left(\frac{1}{v^2}\frac{\partial^2}{\partial t^2} - \frac{\partial^2}{\partial z^2}\right)\Phi = \left(\frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2}\right)\Phi$",
            r"D. $\left(\frac{\partial^2}{\partial z^2} - \frac{1}{v^2}\frac{\partial^2}{\partial t^2}\right)\Phi = \left(\frac{\partial^2}{\partial x^2} - \frac{\partial^2}{\partial y^2}\right)\Phi$"
        ]
    },
    {
        "topic": "Partial Differential Equations",
        "tag": "2016 December",
        "text": r"Let $f(x,t)$ be a solution of the heat equation $\frac{\partial f}{\partial t}=D\frac{\partial^2 f}{\partial x^2}$ in one dimension. The initial condition at $t=0$ is $f(x,0)=e^{-x^2}$ for $-\infty<x<\infty$. Then, for all $t>0$, $f(x,t)$ is given by [useful integral $\int_{-\infty}^\infty dx\,e^{-\alpha x^2}=\sqrt{\pi/\alpha}$]",
        "options": [
            r"A. $\frac{1}{\sqrt{1+Dt}}e^{-\frac{x^2}{1+Dt}}$",
            r"B. $\frac{1}{\sqrt{1+2Dt}}e^{-\frac{x^2}{1+2Dt}}$",
            r"C. $\frac{1}{\sqrt{1+4Dt}}e^{-\frac{x^2}{1+4Dt}}$",
            r"D. $e^{-\frac{x^2}{1+Dt}}$"
        ]
    },
    {
        "topic": "Partial Differential Equations",
        "tag": "2022 February",
        "text": r"If we use the Fourier transform $\phi(x,y) = \int e^{ikx}\phi_k(y)\,dk$ to solve the partial differential equation: $$\frac{\partial^2\phi(x,y)}{\partial y^2} - \frac{1}{y^2}\frac{\partial^2\phi(x,y)}{\partial x^2} - \frac{m^2}{y^2}\phi(x,y) = 0$$ in the half-plane $\{(x,y) : -\infty < x < \infty,\ 0 < y < \infty\}$, the Fourier modes $\phi_k(y)$ depend on $y$ as $y^\alpha$ and $y^\beta$. The values of $\alpha$ and $\beta$ are:",
        "options": [
            r"A. $\frac{1}{2} + \sqrt{1 + 4(k^2 + m^2)}$ and $\frac{1}{2} - \sqrt{1 + 4(k^2 + m^2)}$",
            r"B. $1 + \sqrt{1 + 4(k^2 + m^2)}$ and $1 - \sqrt{1 + 4(k^2 + m^2)}$",
            r"C. $\frac{1}{2} + \frac{1}{2}\sqrt{1 + 4(k^2 + m^2)}$ and $\frac{1}{2} - \frac{1}{2}\sqrt{1 + 4(k^2 + m^2)}$",
            r"D. $1 + \frac{1}{2}\sqrt{1 + 4(k^2 + m^2)}$ and $1 - \frac{1}{2}\sqrt{1 + 4(k^2 + m^2)}$"
        ]
    },
    {
        "topic": "Partial Differential Equations",
        "tag": "2024 June",
        "text": r"An integral transform $\tilde{f}(x)$ of a function $f(x)$ can be regarded as a result of applying an operator $F$ to the function such that $$(Ff)(x) \equiv \tilde{f}(x) = \int_{-\infty}^\infty dy\, e^{-ixy} f(y)$$ If $I$ is the identity operator, then the operator $F^4$ is given by:",
        "options": [
            r"A. $(2\pi)^4 I$",
            r"B. $(2\pi) I$",
            r"C. $I$",
            r"D. $(2\pi)^2 I$"
        ]
    },

    # =========================================================================
    # TOPIC 3: TENSORS & COORDINATES
    # =========================================================================
    {
        "topic": "Tensors & Coordinates",
        "tag": "2013 December",
        "text": r"Let $\vec{A}$ and $\vec{B}$ be two vectors in three-dimensional Euclidean space. Under rotation, the tensor product $T_{ij} = A_i B_j$:",
        "options": [
            "A. reduces to a direct sum of three 3-dimensional representations",
            "B. is an irreducible 9-dimensional representation",
            "C. reduces to a direct sum of a 1-dimensional, a 3-dimensional and a 5-dimensional irreducible representation",
            "D. reduces to a direct sum of a 1-dimensional and an 8-dimensional irreducible representation"
        ]
    },
    {
        "topic": "Tensors & Coordinates",
        "tag": "2015 June",
        "text": r"The rank-2 tensor $x_ix_j$, where $x_i$ are the Cartesian coordinates of the position vector in three dimensions, has 6 independent elements. Under rotation, these 6 elements decompose into irreducible sets (that is, the elements of each set transform only into linear combinations of elements in that set) containing",
        "options": [
            "A. 4 and 2 elements",
            "B. 5 and 1 elements",
            "C. 3, 2 and 1 elements",
            "D. 4, 1 and 1 elements"
        ]
    },
    {
        "topic": "Tensors & Coordinates",
        "tag": "2023 June",
        "text": r"The figures (I), (II) and (III) represent an equilateral triangle, a rectangle and a regular hexagon, respectively. Which of these can be primitive unit cells of a Bravais lattice in two dimensions?",
        "options": [
            "A. Only (I) and (III) but not (II)",
            "B. Only (I) and (II) but not (III)",
            "C. Only (II) and (III) but not (I)",
            "D. All of them"
        ]
    },

    # =========================================================================
    # TOPIC 4: GROUP THEORY
    # =========================================================================
    {
        "topic": "Group Theory",
        "tag": "2024 June",
        "text": r"The following four matrices form a representation of a group: $$I = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix},\quad A = \begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix},\quad B = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix},\quad C = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix}$$ Which of the following represents the multiplication table for the same group?",
        "options": [
            r"A. $\begin{array}{c|cccc} & I & A & B & C \\ \hline I & I & A & B & C \\ A & I & C & B & A \\ B & B & C & A & I \\ C & C & B & I & A \end{array}$",
            r"B. $\begin{array}{c|cccc} & I & A & B & C \\ \hline I & I & A & B & C \\ A & A & B & C & I \\ B & B & C & I & A \\ C & C & I & A & B \end{array}$",
            r"C. $\begin{array}{c|cccc} & I & A & B & C \\ \hline I & I & A & B & C \\ A & A & C & I & B \\ B & B & I & C & A \\ C & C & B & A & I \end{array}$",
            r"D. $\begin{array}{c|cccc} & I & A & B & C \\ \hline I & I & A & B & C \\ A & A & I & C & B \\ B & B & C & I & A \\ C & C & B & A & I \end{array}$"
        ]
    },
    {
        "topic": "Group Theory",
        "tag": "2016 June",
        "text": r"A part of the group multiplication table for a six-element group $G=\{e,a,b,c,d,f\}$ is shown below ($e$ is the identity element of $G$): $$\begin{array}{c|cccccc} & e & a & b & c & d & f\\ \hline e & e & a & b & c & d & f\\ a & a & b & e & d & & \\ b & b & e & x & f & y & z\\ c & c & & & & & \\ d & d & & & & & \\ f & f & & & & & \end{array}$$ The entries $x$, $y$ and $z$ should be",
        "options": [
            r"A. $x=a,\ y=d$ and $z=c$",
            r"B. $x=c,\ y=a$ and $z=d$",
            r"C. $x=c,\ y=d$ and $z=a$",
            r"D. $x=a,\ y=c$ and $z=d$"
        ]
    },
    {
        "topic": "Group Theory",
        "tag": "2011 June",
        "text": r"The character table of $C_{3v}$, the group of symmetries of an equilateral triangle, is given below: $$\begin{array}{c|ccc} & \chi^{(0)} & \chi^{(1)} & \chi^{(2)} \\ \hline 1 C_1 & 1 & 1 & b \\ 3 C_2 & 1 & a & c \\ 2 C_3 & 1 & 1 & d \end{array}$$ In the above, $1 C_1, 3 C_2, 2 C_3$ denote the three classes of $C_{3v}$, containing 1, 3 and 2 elements respectively, and $\chi^{(0)}, \chi^{(1)}, \chi^{(2)}$ are the characters of the three irreducible representations $\Gamma^{(0)}, \Gamma^{(1)}, \Gamma^{(2)}$ of $C_{3v}$. The entries $a, b, c$ and $d$ in this table are, respectively:",
        "options": [
            "A. 2, 1, –1, 0",
            "B. –1, 2, 0, –1",
            "C. –1, 1, 0, –1",
            "D. –1, 1, 1, –1"
        ]
    },
    {
        "topic": "Group Theory",
        "tag": "2014 December",
        "text": r"Let $\alpha$ and $\beta$ be complex numbers. Which of the following sets of matrices forms a group under matrix multiplication?",
        "options": [
            r"A. $\begin{pmatrix} \alpha & \beta \\ 0 & 0 \end{pmatrix}$",
            r"B. $\begin{pmatrix} 1 & \alpha \\ \beta & 1 \end{pmatrix}$, where $\alpha\beta \neq 1$",
            r"C. $\begin{pmatrix} \alpha & \alpha^* \\ \beta & \beta^* \end{pmatrix}$, where $\alpha\beta^*$ is real",
            r"D. $\begin{pmatrix} \alpha & \beta \\ -\beta^* & \alpha^* \end{pmatrix}$, where $|\alpha|^2 + |\beta|^2 = 1$"
        ]
    },
    {
        "topic": "Group Theory",
        "tag": "2011 June",
        "text": r"Which of the following matrices is an element of the group $SU(2)$?",
        "options": [
            r"A. $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$",
            r"B. $\begin{pmatrix} \frac{1+i}{\sqrt{3}} & -\frac{1}{\sqrt{3}} \\ \frac{1}{\sqrt{3}} & \frac{1-i}{\sqrt{3}} \end{pmatrix}$",
            r"C. $\begin{pmatrix} 2+i & i \\ 3 & 1+i \end{pmatrix}$",
            r"D. $\begin{pmatrix} \frac{1}{2} & \frac{\sqrt{3}}{2} \\ \frac{\sqrt{3}}{2} & \frac{1}{2} \end{pmatrix}$"
        ]
    },
    {
        "topic": "Group Theory",
        "tag": "2016 December",
        "text": r"The $2\times2$ identity matrix $I$ and the Pauli matrices $\sigma^x,\sigma^y,\sigma^z$ do not form a group under matrix multiplication. The minimum number of $2\times2$ matrices, which includes these four matrices, and which form a group under matrix multiplication, is",
        "options": [
            "A. 20",
            "B. 8",
            "C. 12",
            "D. 16"
        ]
    },
    {
        "topic": "Group Theory",
        "tag": "2014 December",
        "text": r"Let $\vec{\sigma} = (\sigma_1, \sigma_2, \sigma_3)$, where $\sigma_1, \sigma_2, \sigma_3$ are the Pauli matrices. If $\vec{a}$ and $\vec{b}$ are two arbitrary constant vectors in three dimensions, the commutator $[\vec{a}\cdot\vec{\sigma}, \vec{b}\cdot\vec{\sigma}]$ is equal to (where $I$ is the identity matrix):",
        "options": [
            r"A. $(\vec{a}\cdot\vec{b})(\sigma_1 + \sigma_2 + \sigma_3)$",
            r"B. $2i(\vec{a}\times\vec{b})\cdot\vec{\sigma}$",
            r"C. $(\vec{a}\cdot\vec{b})I$",
            r"D. $|\vec{a}||\vec{b}|I$"
        ]
    },
    {
        "topic": "Group Theory",
        "tag": "2017 December",
        "text": r"Consider an element $U(\varphi)$ of the group $SU(2)$, where $\varphi$ is any one of the parameters of the group. Under an infinitesimal change $\varphi\to\varphi+\delta\varphi$, it changes as $U(\varphi)\to U(\varphi)+\delta U(\varphi)=(1+X(\delta\varphi))U(\varphi)$. To order $\delta\varphi$, the matrix $X(\delta\varphi)$ should always be",
        "options": [
            "A. positive definite",
            "B. real symmetric",
            "C. hermitian",
            "D. anti-hermitian"
        ]
    },
    {
        "topic": "Group Theory",
        "tag": "2023 December",
        "text": r"The matrix $R_{\hat{n}}(\theta)$ represents a rotation by an angle $\theta$ about the axis $\hat{n}$. The value of $\theta$ and $\hat{n}$ corresponding to the matrix $$\begin{pmatrix} -1 & 0 & 0 \\ 0 & -1/3 & 2\sqrt{2}/3 \\ 0 & 2\sqrt{2}/3 & 1/3 \end{pmatrix}$$ respectively, are:",
        "options": [
            r"A. $\frac{\pi}{2}$ and $\left(0, -\frac{\sqrt{2}}{\sqrt{3}}, \frac{1}{\sqrt{3}}\right)$",
            r"B. $\frac{\pi}{2}$ and $\left(0, \frac{1}{\sqrt{3}}, \frac{\sqrt{2}}{\sqrt{3}}\right)$",
            r"C. $\pi$ and $\left(0, -\frac{\sqrt{2}}{\sqrt{3}}, \frac{1}{\sqrt{3}}\right)$",
            r"D. $\pi$ and $\left(0, \frac{1}{\sqrt{3}}, \frac{\sqrt{2}}{\sqrt{3}}\right)$"
        ]
    },

    # =========================================================================
    # TOPIC 5: NUMERICAL & COMPUTATIONAL TECHNIQUES
    # =========================================================================
    {
        "topic": "Numerical & Computational Techniques",
        "tag": "2023 December",
        "text": r"The bisection method is used to find a zero $x_0$ of the polynomial $f(x) = x^3 - x^2 - 1$. While $f(2) = 3$, the values $a = 1$ and $b = 2$ are chosen as the boundaries of the interval in which $x_0$ lies. If the bisection method is iterated three times, the resulting value of $x_0$ is:",
        "options": [
            r"A. $\frac{15}{8}$",
            r"B. $\frac{13}{8}$",
            r"C. $\frac{11}{8}$",
            r"D. $\frac{9}{8}$"
        ]
    },
    {
        "topic": "Numerical & Computational Techniques",
        "tag": "2016 June",
        "text": r"In finding the roots of the polynomial $f(x)=3x^3-4x-5$ using the iterative Newton--Raphson method, the initial guess is taken to be $x=2$. In the next iteration its value is nearest to",
        "options": [
            "A. 1.671",
            "B. 1.656",
            "C. 1.559",
            "D. 1.551"
        ]
    },
    {
        "topic": "Numerical & Computational Techniques",
        "tag": "2019 December",
        "text": r"The positive zero of the polynomial $f(x) = x^2 - 4$ is determined using Newton-Raphson method, using an initial guess $x = 1$. Let the estimate, after two iterations, be $x^{(2)}$. The percentage error $\left|\frac{x^{(2)} - 2}{2}\right| \times 100\%$ is:",
        "options": [
            "A. 7.5 %",
            "B. 5.0 %",
            "C. 1.0 %",
            "D. 2.5 %"
        ]
    },
    {
        "topic": "Numerical & Computational Techniques",
        "tag": "2022 February",
        "text": r"The Newton-Raphson method is to be used to determine the reciprocal of the number $x = 4$. If we start with the initial guess $0.20$, then after the first iteration the reciprocal is:",
        "options": [
            "A. 0.23",
            "B. 0.24",
            "C. 0.25",
            "D. 0.26"
        ]
    },
    {
        "topic": "Numerical & Computational Techniques",
        "tag": "2022 September",
        "text": r"The Newton-Raphson method is to be used to determine the reciprocal of the number $x = 4$. If we start with the initial guess $0.20$, then after the first iteration the reciprocal is:",
        "options": [
            "A. 0.23",
            "B. 0.24",
            "C. 0.25",
            "D. 0.26"
        ]
    },
    {
        "topic": "Numerical & Computational Techniques",
        "tag": "2016 December",
        "text": r"A stable asymptotic solution of the equation $x_{n+1}=1+\frac{3}{1+x_n}$ is $x=2$. If we take $x_n=2+\epsilon_n$ and $x_{n+1}=2+\epsilon_{n+1}$, where $\epsilon_n$ and $\epsilon_{n+1}$ are both small, the ratio $\epsilon_{n+1}/\epsilon_n$ is approximately",
        "options": [
            r"A. $-\frac12$",
            r"B. $-\frac14$",
            r"C. $-\frac13$",
            r"D. $-\frac23$"
        ]
    },
    {
        "topic": "Numerical & Computational Techniques",
        "tag": "2016 December",
        "text": r"Given $\sin45^\circ=0.7071$, $\sin50^\circ=0.7660$, $\sin55^\circ=0.8192$ and $\sin60^\circ=0.8660$, the approximate value of $\sin52^\circ$, computed by Newton's forward difference method, is",
        "options": [
            "A. 0.804",
            "B. 0.776",
            "C. 0.788",
            "D. 0.798"
        ]
    },
    {
        "topic": "Numerical & Computational Techniques",
        "tag": "2020 November",
        "text": r"Using the following values of $x$ and $f(x)$: $$\begin{array}{c|cccc} x & 0 & 0.5 & 1.0 & 1.5 \\ \hline f(x) & 1 & a & 0 & -5/4 \end{array}$$ the integral $I = \int_0^{1.5} f(x)\,dx$, evaluated by the Trapezoidal rule is $5/16$. The value of $a$ is:",
        "options": [
            "A. 3/4",
            "B. 3/2",
            "C. 7/4",
            "D. 19/24"
        ]
    },
    {
        "topic": "Numerical & Computational Techniques",
        "tag": "2017 December",
        "text": r"The interval $[0,1]$ is divided into $n$ parts of equal length to calculate the integral $\int_0^1 e^{i2\pi x}\,dx$ using the trapezoidal rule. The minimum value of $n$ for which the result is exact, is",
        "options": [
            "A. 2",
            "B. 3",
            "C. 4",
            r"D. $\infty$"
        ]
    },
    {
        "topic": "Numerical & Computational Techniques",
        "tag": "2014 June",
        "text": r"The integral $\int_0^1 \sqrt{x}\,dx$ is to be evaluated up to 3 decimal places using Simpson's 3-point rule. If the interval $[0, 1]$ is divided into 4 equal parts, the correct result is:",
        "options": [
            "A. 0.683",
            "B. 0.667",
            "C. 0.657",
            "D. 0.638"
        ]
    },
    {
        "topic": "Numerical & Computational Techniques",
        "tag": "2015 December",
        "text": r"The value of the integral $\int_0^8\frac{dx}{x^2+5}$, evaluated using Simpson's $\frac13$ rule with $h=2$, is",
        "options": [
            "A. 0.565",
            "B. 0.620",
            "C. 0.698",
            "D. 0.736"
        ]
    },
    {
        "topic": "Numerical & Computational Techniques",
        "tag": "2024 June",
        "text": r"The integral $I = \int_0^1 \frac{2x}{1+x^2}\,dx$ is estimated using Simpson's 1/3rd rule with a grid value of $h = 0.5$. The difference $(I_{\text{estimated}} - I_{\text{exact}})$ is closest to:",
        "options": [
            "A. 0.007",
            "B. 0.001",
            "C. 0.0007",
            "D. –0.005"
        ]
    },
    {
        "topic": "Numerical & Computational Techniques",
        "tag": "2015 June",
        "text": r"Consider the differential equation $\frac{dy}{dx}=x^2-y$ with the initial condition $y=2$ at $x=0$. Let $y_{(1)}$ and $y_{(1/2)}$ be the solutions at $x=1$ obtained using Euler's forward algorithm with step sizes $1$ and $\frac12$, respectively. The value of $\frac{y_{(1)}-y_{(1/2)}}{y_{(1/2)}}$ is",
        "options": [
            r"A. $-\frac12$",
            r"B. $-1$",
            r"C. $\frac12$",
            r"D. 1"
        ]
    },
    {
        "topic": "Numerical & Computational Techniques",
        "tag": "2017 December",
        "text": r"The differential equation $\frac{dy(x)}{dx}=\alpha x^2$, with the initial condition $y(0)=0$, is solved using Euler's method. If $y_E(x)$ is the exact solution and $y_N(x)$ the numerical solution obtained using $n$ steps of equal length, then the relative error $\left|\frac{y_N(x)-y_E(x)}{y_E(x)}\right|$ is proportional to",
        "options": [
            r"A. $1/n^2$",
            r"B. $1/n^3$",
            r"C. $1/n^4$",
            r"D. $1/n$"
        ]
    }
]

assert len(QUESTIONS) == 34, f"Expected 34 questions, got {len(QUESTIONS)}"

# Check for any remaining PUA or weird symbols
for i, q in enumerate(QUESTIONS):
    s = q["text"] + " " + " ".join(q["options"])
    pua = [c for c in s if "\ue000" <= c <= "\uf8ff"]
    assert not pua, f"Q.{i+1} has PUA: {pua}"

out_json = os.path.join(HERE, "mathematical-methods-advanced.json")
with open(out_json, "w", encoding="utf-8") as f:
    json.dump(QUESTIONS, f, indent=2, ensure_ascii=False)

print(f"Successfully saved {len(QUESTIONS)} questions to {out_json}")
