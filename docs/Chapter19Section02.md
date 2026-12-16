# 指数函数

## 指数函数的定义

`````{admonition} 定义 · 指数函数
:class: important

形如$f(x)=a^x$（其中$a>0$为常数）的函数称为指数函数。

`````

## 指数函数的图像

指数函数的图像较为简单，不考虑$a=1$这种非平凡情况。

当$a>1$时，函数单调增：

![指数函数 · 图 429](images/fig-429.svg)

*$a>1$，函数单调增*

![指数函数 · 图 430](images/fig-430.svg)

*$a<1$，函数单调减*

*指数函数 $y=a^x$ 的图像*

`````{admonition} 定理 · 指数函数运算性质
:class: important

$$
(a>0, b>0, r, s \in \mathbf{R})
$$

1. $a^r a^s=a^{r+s}, \frac{a^r}{a^s}=a^{r-s}$ ；

1. $\left(a^s\right)^r=a^{r s}=\left(a^r\right)^s(a>0)$ ；

1. $(a b)^r=a^r b^r$ ；

1. $a^{\frac{m}{n}}=(\sqrt[n]{a})^m=\sqrt[n]{a^m}(a>0, n, m \in \mathbf{N_+})$

1. 当 $n$ 为奇数时，$\sqrt[n]{a^n}=a$ ；当 $n$ 为偶数时，$\sqrt[n]{a^n}=|a|$ ．

`````

`````{admonition} 定理 · 指数函数的极限
:class: important

$$
\begin{aligned} & \lim _{x \rightarrow+\infty} e^x=+\infty \\ & \lim _{x \rightarrow-\infty} e^x=0 \end{aligned}
$$

$$
\begin{aligned} & \lim _{x \rightarrow 0^{+}} e^{\left(\frac{1}{x}\right)}=+\infty \\ & \lim _{x \rightarrow 0^{-}} e^{\left(\frac{1}{x}\right)}=0 . \end{aligned}
$$

`````

`````{admonition} 定理 · 指数函数恒过定点
:class: important

指数函数$y=a^x$（其中$a>0$ 且 $a \neq 1$）恒过点$(0,1)$。

`````

`````{admonition} 例题 4
:class: note

已知函数 $f(x)=2+a^{2 x-4}(a>0$ 且 $a \neq 1)$ 的图象恒过定点 $P$ ，则 $P$ 点的坐标为 $\bigl(\qquad\bigr)$

**A.** $(0,2)$

**B.** $(2,3)$

**C.** $(2,4)$

**D.** $(4,0)$

`````

`````{admonition} 例题 5
:class: note

若函数 $f(x)=a^{x^2-x+b}+m(a>0$ 且 $a \neq 1)$ 的图象恒过点 $(3,5)$ ，则 $b=$ $\underline{\qquad\qquad}$，$m=$ $\underline{\qquad\qquad}$；此时该图象所过的另外一个定点是 $\underline{\qquad\qquad}$.

`````

`````{admonition} 例题 6
:class: note

幂函数 $f(x)=\left(m^2-m-1\right) x^m$ 在 $(0,+\infty)$ 上单调递增，则 $g(x)=a^{r-m}+1(a>0, a \neq 1)$ 的图象过定点 $\underline{\qquad\qquad}$.

`````

## 指数函数的单调性

`````{admonition} 例题 7
:class: note

已知幂函数 $f(x)$ 的图象过点 $\left(\frac{1}{2}, 4\right)$ ，函数 $g(x)=\left\{\begin{array}{c}a \cdot 4^x+5, x<2 \\ f(x), x \geq 2\end{array}\right.$ ，则＂$\forall x_1 \neq x_2, \frac{g\left(x_1\right)-g\left(x_2\right)}{x_1-x_2}<0$＂的一个必要不充分条件为 $\bigl(\qquad\bigr)$

**A.** $a \in\left(-\frac{1}{9}, 0\right)$

**B.** $a \in\left[-\frac{19}{65}, 0\right)$

**C.** $a \in\left(-\frac{1}{2}, 0\right)$

**D.** $a \in\left(0, \frac{21}{64}\right]$

`````

`````{admonition} 例题 8
:class: note

已知函数 $f(x)=\mathrm{e}^x-\frac{m}{\mathrm{e}^x}-2 x$ 是定义在 $\mathbf{R}$ 上的奇函数（其中 e 是自然对数的底数），如果对任意 $x \in \mathbf{R}$ ，不等式 $f\left(2 a+\cos ^2 x\right)+f\left(4 \sin x-\sqrt{2 a-1}-7\right)<0$ 恒成立，则实数 $a$ 的取值范围是 $\bigl(\qquad\bigr)$

**A.** $\left[\frac{1}{2}, \frac{3}{2}\right]$

**B.** $\left[\frac{1}{2}, \frac{3}{2}\right)$

**C.** $\left[\frac{1}{2}, \frac{5}{2}\right)$

**D.** $\left[\frac{1}{2}, \frac{5}{2}\right]$

`````
