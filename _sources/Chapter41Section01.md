# 函数的基本性质

`````{admonition} 定理 · 常见的奇偶函数
:class: important

- 常见奇函数：$x^{2 n+1}, \sin x, \tan x, \arcsin x, \arctan x, \ln \frac{1-x}{1+x}, \ln \left(x+\sqrt{1+x^2}\right) \ldots$

- 常见偶函数：$C, x^{2 n},|x|, \cos x, \mathrm{e}^x+\mathrm{e}^{-x} \cdot \cdots$

`````

## 反双曲正弦函数

`````{admonition} 定理 · 反双曲正弦函数
:class: important

$$
\ln \left(x+\sqrt{1+x^2}\right)
$$

$$
\begin{aligned} & \left\{\begin{array}{l} \text{ (1) 奇 } \\ \text{ (2) } \ln \left(x+\sqrt{1+x^2}\right) \sim x, x \rightarrow 0 \\ \text{ (3) }\left[\ln \left(x+\sqrt{1+x^2}\right)\right]^{\prime}=\frac{1}{\sqrt{1+x^2}} \end{array}\right. \end{aligned}
$$

`````

`````{admonition} 定理
:class: important

事实上，任何一个定义域关于原点对称的函数都可以看成奇函数和偶函数之和。$y=f(x)$ 的定义域关于原点对称，则：

- $F(x)=\frac{f(x)+f(-x)}{2}$ 为偶函数；

- $G(x)=\frac{f(x)-f(-x)}{2}$ 为奇函数；

- 且 $f(x)=F(x)+G(x)$ ．

`````

`````{admonition} 定理 · 复合函数的奇偶性
:class: important

内偶则偶，内奇同外。例如 $\ln \left(\sin x+\sqrt{1+\sin ^2 x}\right)$ 是奇函数。

`````

`````{admonition} 定理 · 求导的奇偶性
:class: important

$f(x)$ 若是奇函数，求导后一定会变成偶函数。反之亦然。

`````

## 周期函数的性质

`````{admonition} 定理 · 周期函数的性质
:class: important

1. $\sin x, \cos x$ 以 $2 \pi$ 为周期；

1. $\tan x, \cot x,|\tan x|,|\cot x|,|\sin x|,|\cos x|$ 以 $\pi$ 为周期；

1. 若 $f(x)$ 以 $T$ 为周期，则 $f(a x+b)$ 以 $\frac{T}{|a|}$ 为周期 $(a \neq 0)$ ；

1. 若 $f(x), g(x)$ 分别以 $T_1, T_2$ 为周期，且 $T_1 / T_2$ 为有理数，则 $f(x) \pm g(x)$ 和 $f(x) g(x)$也是周期函数，其一个周期为 $T_1, T_2$ 的最小公倍数；

`````

`````{admonition} 例题 1
:class: note

$\begin{gathered} \sin \left(-3 x+\frac{\pi}{3}\right) \cos 2 x \end{gathered}$ 这个函数是以 $2\pi$ 为周期的。因为第一个周期是 $\frac{2\pi}{3}$，最小公倍周期为 $2\pi$.

`````
