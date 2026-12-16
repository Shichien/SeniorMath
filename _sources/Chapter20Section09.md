# 复数的高次方运算

`````{admonition} 定理 · 复数的高次方运算
:class: important

- 设 $k\in \mathbb{N}$, 则 $i^{4k}=1$, $i^{4k+1}=i$, $i^{4k+2}=-1$, $i^{4k+3}=-i$;

`````

`````{admonition} 例题 37
:class: note

(2023·全国乙卷)
设 $z=\frac{2+i}{1+i^{2}+i^{5}}$, 则 $\overline{z}=($   $)$

**A.** $1-2i$

**B.** $1+2i$

**C.** $2-i$

**D.** $2+i$

`````

`````{admonition} 例题 38
:class: note

(2023 湖北十一校联考)
复数 $z=\frac{i^{2023}}{1-2i}$ 在复平面内所对应的点位于$\bigl(\qquad\bigr)$

**A.** 第一象限

**B.** 第二象限

**C.** 第三象限

**D.** 第四象限

`````

`````{admonition} 例题 39
:class: note

$\left(\frac{1-i}{1+i}\right)^{2026}=$ $\underline{\qquad\qquad}$.

`````

## 复数的高次方的周期性

`````{admonition} 例题 40
:class: note

已知复数$z$满足 $z\cdot\overline{z}=4$, 且 $z+\overline{z}+|z|=0$, 则 $z^{2022}=($   $)$

**A.** $1$

**B.** $2^{2022}$

**C.** $-1$

**D.** $-2^{2022}$

`````

`````{admonition} 解答
:class: tip dropdown

$a+bi+a-bi+\sqrt{a^{2}+b^{2}}=0$, 所以 $2a+\sqrt{a^{2}+b^{2}}=0$.

化简得：$2a+2=0 \Rightarrow a=-1$, 代回可求得 $b=\pm\sqrt{3}$, 所以 $z=-1\pm\sqrt{3}i$。

- 当 $z=-1+\sqrt{3}i$ 时：

- $z=-1+\sqrt{3}i$

- $z^{2}=\left(-1+\sqrt{3}i\right)^{2}=(-1)^2+2(-1)\left(\sqrt{3}i\right)+\left(\sqrt{3}i\right)^2=1-2\sqrt{3}i+3i^{2}=1-2\sqrt{3}i+3(-1)=-2-2\sqrt{3}i$

- $z^{3}=z\cdot z^{2}=\left(-1+\sqrt{3}i\right)\left(-2-2\sqrt{3}i\right)=8$

- 故 $z^{2022}=(z^{3})^{674}=8^{674}=(2^{3})^{674}=2^{2022}$

- 当 $z=-1-\sqrt{3}i$ 时：

- $z=-1-\sqrt{3}i$

- $z^{2}=\left(-1-\sqrt{3}i\right)^2=(-1)^2+2(-1)\left(-\sqrt{3}i\right)+\left(-\sqrt{3}i\right)^2=1+2\sqrt{3}i+3i^2=1+2\sqrt{3}i+3(-1)=-2+2\sqrt{3}i$

- $z^{3}=z\cdot z^{2}=\left(-1-\sqrt{3}i\right)\left(-2+2\sqrt{3}i\right)=8$

- 故 $z^{2022}=(z^{3})^{674}=8^{674}=(2^{3})^{674}=2^{2022}$

综上所述, $z^{2022}=2^{2022}$.

`````

`````{admonition} 提示
:class: tip

**【反思】** 涉及复数的高次方计算, 往往先计算低次方, 寻找规律。

`````

`````{admonition} 例题 41
:class: note

已知复数 $z$ 满足 $\frac{1}{z}=\frac{1}{2}+\frac{\sqrt{3}}{2} \mathrm{i}$ ，则 $z^1, z^2, z^3, \cdots z^{2025}$ 不同的数有 $\bigl(\qquad\bigr)$

**A.** 6 个

**B.** 4 个

**C.** 2024 个

**D.** 以上答案都不正确

`````

`````{admonition} 例题 42
:class: note

已知复数 $\omega=-\frac{1}{2}-\frac{\sqrt{3}}{2} \mathrm{i}$ ， $\bar{\omega}$ 为 $\omega$ 的共轭复数，则 $\bigl(\qquad\bigr)$

**A.** $\omega \cdot \bar{\omega}=1$

**B.** $1+\omega+\omega^2=0$

**C.** $\omega+\omega^2+\omega^3+\cdots+\omega^{2024}=-1$

**D.** $\omega+\omega^2+\omega^3+\cdots+\omega^{2025}=1$

`````
