# 对数函数

## 对数函数的定义

`````{admonition} 定义 · 对数函数
:class: important

形如$y=\log_ax$（其中$a\in (0,1)\cup (1,\infty)$）的函数称为对数函数。

`````

`````{admonition} 说明 · 对数
:class: note

在数学的应用中我们常常需要解决这样的问题：

$$
2^x=3
$$

也就是回答这样一个问题：$2$的多少次方是$3$。

这个问题的答案不是一个简单的有理数，而是一个无理数。为了方便表达，我们把这个数记作$\log_23$，读作以2为底3的对数。其中的$\log$是英语Logarithm的前三个字母。

我们常用的对数有

1. 以2为底的$\log_2x$

1. 以10为底的$\log_{10}x$，也写作$\lg x$

1. 以$e$为底的$\log_ex$，也写作$\ln x$，称为自然对数。其中$e\approx 2.71828$，称作自然对数的底数。和$\pi$一样是一个无理数。

`````

`````{admonition} 定义 · 自然对数的底数
:class: important

$e$和$\pi$类似，是数学中最重要的常数之一。

圆周率$\pi$的定义大家都知道，“周三径一”，也就是：

$$
\pi = \frac{\text{周长}}{\text{直径}}
$$

这里也给出一个$e$的定义：

$$
e = \frac{1}{0!}+\frac{1}{1!}+\frac{1}{2!}+\frac{1}{3!}+\frac{1}{4!}+\cdots
$$

其中$n!=n\times(n-1)\times(n-2)\times\cdots\times 2\times 1$称为阶乘。读者可以用计算器验证$e\approx 2.71828$。

`````

## 对数的性质

1. 吸收乘数：$\frac{n}{m} \log_ab = \log_{a^m} b^n$

1. 分裂：$\log_a(xy) = \log_ax+\log_ay$

1. 负数：$-\log_ax = \log_{1/a}x$

1. 换底公式：$\log_ab = \frac{\log_cb}{\log_ca}$

利用幂运算的性质可以比较容易地证明以上性质。

## 对数函数的图像

当$a>1$时，函数单调增；当$a<1$时，函数单调减：

![对数函数 · 图 431](images/fig-431.png)

*$a>1$，函数单调增*

![对数函数 · 图 432](images/fig-432.png)

*$a<1$，函数单调减*

*对数函数 $y=\log_a x$ 的图像*

`````{admonition} 定理 · 对数函数的极限
:class: important

$$
\begin{aligned} & \ln e=1 \\ & \ln 1=0 . \\ & \lim _{x \rightarrow+\infty} \ln x=+\infty \\ & \lim _{x \rightarrow 0} \ln x=-\infty . \end{aligned}
$$

`````

| **图像** | ![对数函数 · 图 433](images/fig-433.png) | ![对数函数 · 图 434](images/fig-434.png) |
| --- | --- | --- |
| **定义域** | $(0, +\infty)$ |  |
| **值域** | $\mathbb{R}$ |  |
| **性质** |

1. 过定点 $(1, 0)$，即 $x=1$ 时，$y=0$

1. 在 $(0, +\infty)$ 上是增函数

|

1. 过定点 $(1, 0)$，即 $x=1$ 时，$y=0$

1. 在 $(0, +\infty)$ 上是减函数

|

## 指数函数和对数函数

不难发现指数函数和对数函数是存在反函数对应关系的。

例如$y=e^x$和$y=\ln x$互为反函数，他们的图像关于直线$y=x$对称。

## 对数函数恒过定点

`````{admonition} 例题 9
:class: note

已知函数 $y=\log _a(x-15)+4(a>0, a \neq 1)$ 过定点 $P$ ，幂函数的图象经过点 $P$ ，则该幂函数的大致图象是$\bigl(\qquad\bigr)$

`````

![对数函数 · 图 222](images/fig-222.png)

## 特殊的奇函数

`````{admonition} 定理 · 特殊的奇函数
:class: important

有时奇函数无法通过 $f(-x)=-f(x)$ 来证明，但可以通过 $f(-x) + f(x) = 0$ 来证明。

`````

`````{admonition} 例题 10
:class: note

已知函数 $f(x)=\ln \frac{1}{\mathrm{e}^2\left(\sqrt{1+4 x^2}-2 x\right)}$ ，则：

- 函数 $f(x)$ 的单调递增区间为 $\underline{\qquad\qquad}$ ；

- 若 $f(a+2)+f(5 a+2)+4>0$ ，则实数 $a$ 的取值范围为 $\underline{\qquad\qquad}$.

`````

`````{admonition} 例题 11
:class: note

已知函数 $f(x)=\ln \left(\sqrt{1+x^2}-x\right)+3$ ，并且 $f(m)=2$ ，那么：

- $f(-m)$ 的值为 $\underline{\qquad\qquad}$；

- 不等式 $f(x)+f(x-2)<6$ 的解集是 $\underline{\qquad\qquad}$.

`````

`````{admonition} 例题 12
:class: note

已知 $f(x)=\ln \left(\sqrt{x^2+1}+x\right)+\frac{2^x-1}{2^x+1}$

- 若 $f(a)=2$ ，则$f(-a)=$ $\underline{\qquad\qquad}$；

- 若 $f\left(\log _{\frac{1}{3}} x^2-1\right) \geq 0$ ，则实数 $x$ 的取值范围是 $\underline{\qquad\qquad}$.

`````

## 对数函数的单调性

`````{admonition} 例题 13
:class: note

已知函数 $f(x)=\ln \frac{x+1}{1-x}$ ．

1. 判断并证明函数 $f(x)$ 的单调性；

1. 若 $f(x-3)+f\left(-\frac{1}{2}\right)<0$ ，求实数 $x$ 的取值范围．

`````

`````{admonition} 习题组
:class: note

- 解方程：$3^x+4^x+5^x = 6^x$

`````
