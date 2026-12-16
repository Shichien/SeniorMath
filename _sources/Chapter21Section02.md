# 特殊角的三角函数

![特殊角的三角函数 · 图 438](images/fig-438.svg)

*特殊角三角函数值 (0°   360°)*

| **角度 $\boldsymbol{\alpha}$** | **弧度 $\boldsymbol{\theta}$** | $\boldsymbol{\sin\theta}$ | $\boldsymbol{\cos\theta}$ | $\boldsymbol{\tan\theta}$ |
| --- | --- | --- | --- | --- |
| 0° | $0$ | $0$ | $1$ | $0$ |
| 30° | $\frac{\pi}{6}$ | $\frac{1}{2}$ | $\frac{\sqrt{3}}{2}$ | $\frac{\sqrt{3}}{3}$ |
| 45° | $\frac{\pi}{4}$ | $\frac{\sqrt{2}}{2}$ | $\frac{\sqrt{2}}{2}$ | $1$ |
| 60° | $\frac{\pi}{3}$ | $\frac{\sqrt{3}}{2}$ | $\frac{1}{2}$ | $\sqrt{3}$ |
| 90° | $\frac{\pi}{2}$ | $1$ | $0$ | 不存在 |
| 120° | $\frac{2\pi}{3}$ | $\frac{\sqrt{3}}{2}$ | $-\frac{1}{2}$ | $-\sqrt{3}$ |

| **角度 $\boldsymbol{\alpha}$** | **弧度 $\boldsymbol{\theta}$** | $\boldsymbol{\sin\theta}$ | $\boldsymbol{\cos\theta}$ | $\boldsymbol{\tan\theta}$ |
| --- | --- | --- | --- | --- |
| 135° | $\frac{3\pi}{4}$ | $\frac{\sqrt{2}}{2}$ | $-\frac{\sqrt{2}}{2}$ | $-1$ |
| 150° | $\frac{5\pi}{6}$ | $\frac{1}{2}$ | $-\frac{\sqrt{3}}{2}$ | $-\frac{\sqrt{3}}{3}$ |
| 180° | $\pi$ | $0$ | $-1$ | $0$ |
| 210° | $\frac{7\pi}{6}$ | $-\frac{1}{2}$ | $-\frac{\sqrt{3}}{2}$ | $\frac{\sqrt{3}}{3}$ |
| 270° | $\frac{3\pi}{2}$ | $-1$ | $0$ | 不存在 |
| 360° | $2\pi$ | $0$ | $1$ | $0$ |

## 齐次化切问题

`````{admonition} 定理 · 同角三角函数基本关系
:class: important

- **平方关系:**  $\sin^2\alpha + \cos^2\alpha = 1$

- **商数关系:**  $\tan\alpha = \frac{\sin\alpha}{\cos\alpha}$

`````

`````{admonition} 例题 2
:class: note

已知 $\alpha$ 是第三象限角，且 $\cos\alpha = -\frac{12}{13}$，求 $\sin\alpha$ 和 $\tan\alpha$ 的值。

`````

`````{admonition} 解答
:class: tip dropdown

因为 $\alpha$ 是第三象限角，所以 $\sin\alpha < 0$ 且 $\tan\alpha > 0$。

根据平方关系 $\sin^2\alpha + \cos^2\alpha = 1$，有：
$\sin^2\alpha = 1 - \left(-\frac{12}{13}\right)^2 = 1 - \frac{144}{169} = \frac{25}{169}$。

因为 $\sin\alpha < 0$，所以 $\sin\alpha = -\frac{5}{13}$。

根据商数关系：
$\tan\alpha = \frac{\sin\alpha}{\cos\alpha} = \frac{-5/13}{-12/13} = \frac{5}{12}$。

`````

`````{admonition} 定理
:class: important

齐次化切通常在分式的上下同时除以 $cosx$ 的某次方，以将 $sinx$ 和 $cosx$ 的幂次化为相同的次数，从而将分式化为一个关于 $\tan x$ 的有理函数。

`````

`````{admonition} 例题 3
:class: note

$$
\text{已知：}\frac{\sin (2 \pi+\theta) \tan (\pi+\theta) \tan (3 \pi-\theta)}{\sin (\pi-\theta) \tan (-\pi-\theta)}=1 \text{，则} \sin ^2 \theta+3 \sin \theta \cos \theta+2 \cos ^2 \theta \text{的值是}\bigl(\qquad\bigr)
$$

`````

`````{admonition} 例题 4
:class: note

已知 $\tan (\pi+\alpha)=-2$

1. 求 $\sin\alpha$ 和 $\cos\alpha$ 的值；

1. 求 $\sin^2\alpha + 3\sin\alpha\cos\alpha + 2\cos^2\alpha$ 的值。

`````

`````{admonition} 例题 5
:class: note

已知 $\sin \theta=3 \cos \theta$ ，则 $\sin ^2 \theta-2 \sin \theta \cos \theta=$ $\bigl(\qquad\bigr)$

**A.** $-\frac{3}{10}$

**B.** $\frac{3}{10}$

**C.** $-\frac{1}{13}$

**D.** $\frac{1}{13}$

`````

`````{admonition} 定理 · 诱导公式
:class: important

奇变偶不变，符号看象限

`````

`````{admonition} 例题 6
:class: note

计算 $\sin(-600^\circ) + \cos\left(\frac{11\pi}{6}\right)$ 的值。

`````

`````{admonition} 解答
:class: tip dropdown

$\sqrt{3}$。

`````

`````{admonition} 习题 2
:class: note

$$
\text{已知：}f(\beta)=\frac{\sin (\pi-\beta) \cos (2 \pi-\beta) \tan (\beta+\pi)}{\tan (-\beta-\pi) \sin (-\pi-\beta)}
$$

- （1）若角 $\beta$ 是第三象限角，且 $\sin (\beta-\pi)=\frac{1}{5}$ ，求 $f(\beta)$ 的值；

- （2）若 $\beta=\frac{37 \pi}{3}$ ，求 $f(\beta)$ 的值．

`````

`````{admonition} 习题 3
:class: note

化简:

$$
\frac{\tan (\pi+\alpha) \cos (2 \pi+\alpha) \sin \left(\alpha-\frac{3 \pi}{2}\right)}{\cos (-\alpha-3 \pi) \sin (-3 \pi-\alpha)}
$$

`````

`````{admonition} 例题 7
:class: note

$\tan \left(\frac{\pi}{2}+\alpha\right)+\frac{\cos (\pi+\alpha)-\sin \left(\frac{\pi}{2}-\alpha\right)}{\cos \left(\frac{3 \pi}{2}-\alpha\right)}=$ $\underline{\qquad\qquad}$.

`````

## 凑角问题

`````{admonition} 定理 · 两角和与差的三角函数
:class: important

$$
\sin(\alpha \pm \beta) = \sin\alpha\cos\beta \pm \cos\alpha\sin\beta, \quad \cos(\alpha \pm \beta) = \cos\alpha\cos\beta \mp \sin\alpha\sin\beta
$$

$$
\tan(\alpha \pm \beta) = \frac{\tan\alpha \pm \tan\beta}{1 \mp \tan\alpha\tan\beta}
$$

`````

`````{admonition} 例题 8
:class: note

已知 $\cos\alpha = \frac{1}{7}$, $\cos(\alpha+\beta)=-\frac{11}{14}$，且 $\alpha, \beta$ 均为锐角，求 $\cos\beta$ 的值。

`````

`````{admonition} 解答
:class: tip dropdown

因为 $\alpha, \beta$ 均为锐角，所以 $\sin\alpha > 0$ 且 $\sin\beta > 0$。

由 $\cos\alpha = \frac{1}{7}$，得 $\sin\alpha = \sqrt{1 - \left(\frac{1}{7}\right)^2} = \frac{4\sqrt{3}}{7}$。

又因为 $\alpha+\beta \in (0, \pi)$，且 $\cos(\alpha+\beta)=-\frac{11}{14} < 0$，所以 $\alpha+\beta$ 是钝角。

$\sin(\alpha+\beta) = \sqrt{1 - \left(-\frac{11}{14}\right)^2} = \sqrt{\frac{75}{196}} = \frac{5\sqrt{3}}{14}$。

$$
\cos\beta = \cos((\alpha+\beta)-\alpha) = \cos(\alpha+\beta)\cos\alpha + \sin(\alpha+\beta)\sin\alpha
$$

$= \left(-\frac{11}{14}\right)\left(\frac{1}{7}\right) + \left(\frac{5\sqrt{3}}{14}\right)\left(\frac{4\sqrt{3}}{7}\right) = -\frac{11}{98} + \frac{60}{98} = \frac{49}{98} = \frac{1}{2}$。

`````

`````{admonition} 定理 · 二倍角公式与降幂公式
:class: important

$$
\sin(2\alpha) = 2\sin\alpha\cos\alpha \quad \text{（交叉项降幂）}
$$

$$
\cos(2\alpha) = \cos^2\alpha - \sin^2\alpha = 2\cos^2\alpha - 1 = 1 - 2\sin^2\alpha
$$

$$
\sin^2\alpha = \frac{1-\cos(2\alpha)}{2}, \quad \cos^2\alpha = \frac{1+\cos(2\alpha)}{2} \quad \text{（平方降幂）}
$$

`````

`````{admonition} 例题 9
:class: note

已知锐角 $\theta$ 满足方程 $2 \sin (\pi-\theta)+\cos (\pi+\theta)=1$ ，则 $\cos 2 \theta$ 的值为 $\underline{\qquad\qquad}$.

`````

`````{admonition} 例题 10
:class: note

已知函数 $f(x)=\sin x+\sin ^2 \frac{x}{2}-\cos ^2 \frac{x}{2}$.求函数 $f(x)$ 的单调递增区间；

`````

`````{admonition} 定理 · 辅助角公式
:class: important

用于将 $a\sin x + b\cos x$ 的形式化为单一函数：

$$
a\sin x + b\cos x = \pm \sqrt{a^2+b^2} \sin(x + \varphi)
$$

其中 $\tan\varphi = \frac{\text{cos系数}}{\text{sin系数}}$。

注意要点：

1. 整个式子的符号和 $sin$ 的正负一致。

1. $\varphi$ 的取值范围是 $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$。

`````

`````{admonition} 例题 11
:class: note

求函数 $f(x) = \sin x - \sqrt{3}\cos x$ 在区间 $[0, \pi]$ 上的最大值和最小值。

`````

`````{admonition} 例题 12
:class: note

已知 $\overrightarrow{m}=\left(\sin 2 x, \sin ^2 x\right), \overrightarrow{n}=(1,2), f(x)=\overrightarrow{m} \cdot \overrightarrow{n}$ ．

1. 求 $f(x)$ 的最小正周期；

`````

`````{admonition} 例题 13
:class: note

求下列函数的值域．

1. $f(x)=\cos x\left(\sin x+\sqrt{3} \cos x\right)-\frac{\sqrt{3}}{2} \quad\left(x \in\left[0, \frac{\pi}{2}\right]\right)$ ；

1. $y=\cos ^2 x+\sin x-1$ ；

1. $f(x)=\sin x \cos x+\sqrt{2} \sin \left(x-\frac{\pi}{4}\right)$.

`````

![特殊角的三角函数 · 图 439](images/fig-439.svg)

## 正余弦函数的图像

![特殊角的三角函数 · 图 440](images/fig-440.svg)
