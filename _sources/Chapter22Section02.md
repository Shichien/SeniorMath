# 复杂式子的化简

## $\sin A = \sin(B+C)$

`````{admonition} 定理
:class: important

在 $\triangle ABC$ 中，由于 $A+B+C=\pi$，有：

$$
\sin A = \sin(B+C), \quad \sin B = \sin(C+A), \quad \sin C = \sin(A+B)
$$

````{admonition} 注意
:class: warning

这是在解三角形中最重要的小结论之一！

````

`````

## 边角互化

`````{admonition} 例题 7
:class: note

在 $\triangle ABC$ 中，角 $A,B,C$ 的对边分别为 $a,b,c$。已知 $b\cos C + c\cos B = 2b$。若 $a=2$，则 $b$ 的值为

**A.** $1$

**B.** $2$

**C.** $\sqrt{2}$

**D.** $\sqrt{3}$

`````

`````{admonition} 解答
:class: tip dropdown

由正弦定理，可将边化为角的关系：
设 $\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C} = k$。
则 $b=k\sin B, c=k\sin C$。代入已知等式：
$k\sin B \cos C + k\sin C \cos B = 2k\sin B$。
$\sin B \cos C + \cos B \sin C = 2\sin B$。

$$
\sin(B+C) = 2\sin B
$$

在 $\triangle ABC$ 中，$B+C = \pi - A$，所以 $\sin(B+C) = \sin(\pi - A) = \sin A$。
因此，$\sin A = 2\sin B$。
再由正弦定理的边角关系转化，$a = 2b$。
已知 $a=2$，所以 $b=1$。
故选 (A)。

`````

`````{admonition} 提示
:class: tip

这题其实还揭示了另外一个定理。

`````

## 射影定理

`````{admonition} 定理 · 射影定理
:class: important

在 $\triangle ABC$ 中，有 $a cosB + b cosA = c$。

简单记为：鹬蚌相争，渔翁得利。

`````

`````{admonition} 习题 1
:class: note

已知 $\triangle A B C$ 中，角 $A, B, C$ 所对的边分别为 $a, b, c, ~ \triangle A B C$ 的面积记为 $S$ ，若 $a=2, ~(2 b-c) \cos A=a \cos C$，则

**A.** $A=\frac{\pi}{3}$

**B.** $\triangle A B C$ 的外接圆周长为 $\frac{8 \sqrt{3}}{3} \pi$

**C.** $S$ 的最大值为 $\sqrt{3}$ （ **后两个选项可以先看后面的内容再回来做** ）

**D.** 若 $M$ 为线段 $A B$ 的中点，且 $C M=\frac{\sqrt{3}}{2}$ ，则 $S=\sqrt{3}$

`````

`````{admonition} 例题 8
:class: note

已知 $\triangle A B C$ 中，角 $A, B, C$ 所对的边分别为 $a, b, c$ ，已知 $a-c \cos 2 B=c+2 b \cos C \cos B$ ．

1. 求 $B$ 的大小；

1. 若 $a+c=6, ~ b=\sqrt{3} a$ ，求 $\triangle A B C$ 外接圆的半径；

`````

`````{admonition} 提示
:class: tip

二倍角公式与射影定理的运用

`````

## 余弦定理的替换

`````{admonition} 定理
:class: important

常见形式：

$$
\begin{cases} a^2 + b^2 - c^2 = 2ab \cos C \\ b^2 + c^2 - a^2 = 2bc \cos A \\ c^2 + a^2 - b^2 = 2ac \cos B \end{cases}
$$

`````

`````{admonition} 例题 9
:class: note

在 $\triangle A B C$ 中，角 $A, B, C$ 的对边分别是 $a, ~ b, ~ c$ ，且 $\sin ^2 A+\sin ^2 B+\sin A \sin B=\sin ^2 C$ ．

1. 求角 $C$ 的大小；

1. 若 $\triangle A B C$ 的面积为 $2 \sqrt{3}, ~ c=2 \sqrt{7}$ ，求 $a$、$b$ 的值．

`````

`````{admonition} 例题 10
:class: note

在 $\triangle A B C$ 中，角 $A, B, C$ 的对边分别为 $a, ~ b, ~ c$ ，则下列说法正确的是 $\bigl(\qquad\bigr)$

**A.** 若 $a=2 \sqrt{3}, ~ A=\frac{\pi}{3}$ ，则 $\triangle A B C$ 的外接圆的面积为 $16 \pi$

**B.** 已知 $(a+b+c)(a+b-c)=\left(2+\sqrt{3}\right) a b$ ，则 $C=\frac{\pi}{3}$

**C.** 若 $\sin ^2 A>\sin ^2 B+\sin ^2 C$ ，则 $\triangle A B C$ 为钝角三角形

**D.** 若 $\triangle A B C$ 为锐角三角形，则 $\sin A>\cos B$

`````

## 锐角三角形常用性质

`````{admonition} 定理
:class: important

在锐角三角形中，有 $\sin A > \cos B, \quad \sin A > \cos C$ 恒成立。

`````

`````{admonition} 证明
:class: tip dropdown

因为 $A + B = \pi - C > \frac{\pi}{2}$，则 $A > \frac{\pi}{2} - B$。

则 $\sin A > \sin \left(\frac{\pi}{2} - B\right)$ 使用诱导公式，即显然成立。

`````

`````{admonition} 推论
:class: note

在锐角三角形中 $\sin A+\sin B+\sin C>\cos A+\cos B+\cos C$.

`````

## 基于 $\tan$ 的角求解法

`````{admonition} 例题 11
:class: note

设 $\triangle A B C$ 的内角 $A, B, C$ 所对的边分别为 $a, b, c$ ，已知

$$
2 \cos (\pi+A)+\sin \left(\frac{\pi}{2}+2 A\right)+\frac{3}{2}=0
$$

1. 求角 $A$ 的大小；

1. 若 $c-b=\frac{\sqrt{3}}{3} a$ ，求证：$\triangle A B C$ 是直角三角形（提示：可以先根据式子猜测哪个角是直角）．

`````

`````{admonition} 提示
:class: tip

第二问若代入余弦定理，得 $b^2 + c^2 = \frac{5a^2}{3}$，但题目是 $RT \triangle$，说明此时的直角不是 $A$.

考虑正弦定理边角互化：$sinC-sinB=\frac{\sqrt{3}}{3}sinA$。之后有 $sin\left(\frac{2\pi}{3}-B\right) - sinB = \frac{\sqrt{3}}{3} \times \frac{\sqrt{3}}{2}$，解这个方程即可。

`````

## 解三角形的性质辨析与解的个数讨论

`````{admonition} 定理 · SSA 条件下三角形解的个数
:class: important

已知两边和其中一个边的对角（SSA），即已知 $a, b, A$，则：

- 若 $a < b \sin A$，则无解

- 若 $a = b \sin A$，则有唯一解，且 $B = 90°$

- 若 $b \sin A < a < b$，则有两个解

- 若 $a \geq b$，则有唯一解

![复杂式子的化简 · 图 448](images/fig-448.png)

![复杂式子的化简 · 图 449](images/fig-449.png)

`````

`````{admonition} 例题 12
:class: note

在 $\triangle A B C$ 中，内角 $A, B, C$ 所对的边分别为 $a, b, c$ ．下列各组条件中使得 $\triangle A B C$ 恰有一个解的是

**A.** $a=12, b=24, A=\frac{\pi}{6}$

**B.** $a=18, b=20, A=\frac{\pi}{3}$

**C.** $a=4, b=2, A=\frac{\pi}{2}$

**D.** $a=30, b=25, A=\frac{5 \pi}{6}$

`````

`````{admonition} 例题 13
:class: note

已知 $\triangle A B C$ 的内角 $A, B, C$ 的对边分别为 $a, b, c, A=\frac{\pi}{4}, b=4$ ，若 $\triangle A B C$ 有两解，则 $a$ 的取值范围是 $\bigl(\qquad\bigr)$

**A.** $\left(2,2 \sqrt{2}\right)$

**B.** $\left(2 \sqrt{2}, 4\right)$

**C.** $\left(2 \sqrt{2}, 2 \sqrt{3}\right)$

**D.** $\left(2 \sqrt{3}, 4\right)$

`````

`````{admonition} 例题 14
:class: note

在 $\triangle A B C$ 中，$b=2 \sqrt{2}, a = 2$，该三角形有解，求 $A$ 的取值范围 $\underline{\qquad\qquad}$.

`````

## 正余弦定理与三角恒等变换的综合

`````{admonition} 例题 15
:class: note

已知 $\triangle A B C$ 的内角 $A, B, C$ 所对的边分别是 $a, b, c$ ，若 $c=2 b \cos A, a \sin A-b \sin B=c(\sin C-\sin B)$ ，则角 $B$ 为

`````

`````{admonition} 例题 16
:class: note

记 $\triangle A B C$ 的内角 $A, B, C$ 所对的边分别为 $a, b, c$ ，已知 $\frac{a}{\sin A+\cos A}=\frac{b}{2 \sin B}, \sqrt{2} \sin C=\cos A$ ．

1. 求 $C$ ；

1. 若 $b^2+c^2-a^2=2\left(\sqrt{3}+1\right)$ ，求 $a, b, c$ 的值．

`````

`````{admonition} 例题 17
:class: note

记 $\triangle A B C$ 的内角 $A, B, C$ 所对的边分别为 $a, b, c$ ，且 $\frac{b \cos C-2 a \cos A}{\cos B}=-c$ ．

1. 求 $A$ ；

1. 若 $b c=2$ ，求 $\triangle A B C$ 外接圆面积的最小值．

`````

`````{admonition} 例题 18
:class: note

在 $\triangle A B C$ 中，内角 $A, B, C$ 的对边分别为 $a, ~ b, ~ c, ~ c=2 b, ~ \sqrt{2} \sin A=3 \sin B$ ．

1. 求 $\sin C$ 的值；

1. 求 $\cos \left(2 C+\frac{\pi}{6}\right)$ 的值；

1. 若 $\triangle A B C$ 的面积为 $\frac{3 \sqrt{7}}{2}$ ，求 $c$ 的值．

`````

## 三角正切恒等式

`````{admonition} 定理 · 正切相加恒等式
:class: important

在锐角三角形 $\triangle ABC$ 中，内角 $A, B, C$ 的对边分别为 $a, b, c$ ，且满足

$$
\tan A + \tan B = \frac{sinC}{cosAcosB}
$$

`````

`````{admonition} 例题 19
:class: note

在锐角 $\triangle A B C$ 中，内角 $A, B, C$ 的对边分别为 $a, b, c$ ，且

$$
\tan A+\tan B=\frac{2 \sqrt{3} c^2}{a^2+c^2-b^2}
$$

1. 求角 $A$ 的大小；

1. 若 $B C=\sqrt{3}$ ，点 $D$ 是线段 $B C$ 的中点，求线段 $A D$ 长的取值范围．

`````
