# 二次函数

`````{admonition} 定义
:class: important

二次函数是指形如 $f(x) = ax^2 + bx + c$ 的函数，其中 $a, b, c$ 为常数，且 $a \neq 0$。二次函数的图像是一条抛物线。

`````

`````{admonition} 定理 · 顶点
:class: important

二次函数的顶点坐标为 $\left(-\frac{b}{2a}, f\left(-\frac{b}{2a}\right)\right)$，开口方向由 $a$ 的符号决定：$a > 0$ 时开口向上，$a < 0$ 时开口向下。

`````

## 求根公式与韦达定理

`````{admonition} 定理 · 求根公式
:class: important

二次方程 $ax^2 + bx + c = 0$ 的根为：

$$
x_{1,2} = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}
$$

`````

`````{admonition} 例题 30
:class: note

求方程 $2x^2 - 4x + 1 = 0$ 的根。

`````

`````{admonition} 定理 · 韦达定理
:class: important

对于二次方程 $ax^2 + bx + c = 0$，设其根为 $x_1, x_2$，则有：

$$
\begin{aligned} x_1 + x_2 & = -\frac{b}{a} \\ x_1 x_2 & = \frac{c}{a} \end{aligned}
$$

`````

`````{admonition} 注意
:class: warning

韦达定理使用的前提条件一定是方程具有两个根，即 $\triangle \geq 0$

`````

`````{admonition} 例题 31
:class: note

已知 $x_1$ 和 $x_2$ 为一元二次方程 $2 x^2-2 x+3 m-1=0$ 的两个实根，并 $x_1$ 和 $x_2$ 满足不等式 $\frac{x_1 x_2}{x_1+x_2-4}<1$ ，则实数 $m$ 取值范围是 $\underline{\qquad\qquad}$.

`````

`````{admonition} 例题 32
:class: note

已知关于 $x$ 的一元二次方程 $8 x^2+(m+1) x+m-7=0$ 有两个负数根，那么实数 $m$ 的取值范围是 $\underline{\qquad\qquad}$.

`````

`````{admonition} 定理 · 常用的韦达定理构造
:class: important

1. $x_1^2+x_2^2=\left(x_1+x_2\right)^2-2 x_1 x_2$

1. $\left(x_1-x_2\right)^2=\left(x_1+x_2\right)^2-4 x_1 x_2$

1. $\frac{1}{x_1}+\frac{1}{x_2}=\frac{x_1+x_2}{x_1 x_2}$

1. $\frac{x_2}{x_1}+\frac{x_1}{x_2}=\frac{x_1^2+x_2^2}{x_1 x_2}=\frac{\left(x_1+x_2\right)^2-2 x_1 x_2}{x_1 x_2}$

1. $\frac{1}{x_1^2}+\frac{1}{x_2^2}=\frac{x_1^2+x_2^2}{x_1^2 x_2^2}=\frac{\left(x_1+x_2\right)^2-2 x_1 x_2}{x_1^2 x_2^2}$

1. $x_1 x_2^2+x_1^2 x_2=x_1 x_2\left(x_1+x_2\right)$

1. $\left(x_1+m\right)\left(x_2+m\right)=x_1 x_2+m\left(x_1+x_2\right)+m^2$

1. $x_1-x_2= \pm \sqrt{\left(x_1-x_2\right)^2}= \pm \sqrt{\left(x_1+x_2\right)^2-4 x_1 x_2}$

1. $\left|x_1-x_2\right|=\sqrt{\left(x_1-x_2\right)^2}=\sqrt{\left(x_1+x_2\right)^2-4 x_1 x_2}$

1. $\left|x_1\right|+\left|x_2\right|=\sqrt{\left(\left|x_1\right|+\left|x_2\right|^2\right)}=\sqrt{x_1^2+x_2^2+2\left|x_1\right|\left|x_2\right|}=\sqrt{\left(x_1+x_2\right)^2-2 x_1 x_2+2\left|x_1\right|\left|x_2\right|}$

`````

`````{admonition} 例题 33
:class: note

如果 $a$、$b$ 都是质数，且 $a^2-13 a+m=0, b^2-13 b+m=0$ ，那么 $\frac{b}{a}+\frac{a}{b}$ 的值为 $\bigl(\qquad\bigr)$

**A.** $\frac{123}{22}$

**B.** $\frac{125}{22}$ 或 2

**C.** $\frac{125}{22}$

**D.** $\frac{123}{22}$ 或 2

`````

`````{admonition} 例题 34
:class: note

设 $x_1$、$x_2$ 是方程 $2 x^2-4 m x+2 m^2+3 m-2=0$ 的两个实数根，当 m 为何值时，$x_1{ }^2+x_2{ }^2$有最小值？并求出这个最小值.

`````

`````{admonition} 例题 35
:class: note

已知 $\alpha$、$\beta$ 是方程 $x^2-x-1=0$ 的两个根，则 $\alpha^4+3 \beta$ 的值为 $\underline{\qquad\qquad}$.

`````

`````{admonition} 解答
:class: tip dropdown

这里把 $\alpha$ 代入这个方程当中，可以得到 $\alpha^2=\alpha+1$，则 $\alpha^4$ 就出来了，再结合 $\alpha + \beta = 1$ 可以求出结果。

`````

`````{admonition} 例题 36
:class: note

方程 $x^2+p x+1997=0$ 恰有两个正整数根 $x_1$、$x_2$ ，则 $\frac{p}{\left(x_1+1\right)\left(x_2+1\right)}$ 的值是 $\bigl(\qquad\bigr)$

**A.** $1$

**B.** $-1$

**C.** $-\frac{1}{2}$

**D.** $\frac{1}{2}$

`````
