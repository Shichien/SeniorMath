# 复数的模长

`````{admonition} 定义 · 复数的模
:class: important

设复数 $z=a+bi(a,b\in \mathbb{R})$, 我们把向量 $\overrightarrow{OZ}$ 的模叫做$z$的模, 记作 $|z|$, 且 $|z|=\sqrt{a^{2}+b^{2}}$.

`````

`````{admonition} 例题 28
:class: note

设 $i$ 为虚数单位, 已知复数 $z=\frac{5}{a+i}$ 满足 $|z|=\sqrt{5}$, 其中 $a\in \mathbb{R}$ 且 $a>0$, 则 $z= \underline{\qquad\qquad}$.

`````

`````{admonition} 例题 29
:class: note

已知 $i$ 为虚数单位, 复数满足 $|z-2i|=|z|$, 则 $z$ 的虚部为 $\underline{\qquad\qquad}$.

`````

`````{admonition} 例题 30
:class: note

(2022 全国乙卷)
已知 $z=1-2i$, 且 $z+a\overline{z}+b=0$, 其中a,$b$为实数, 则$\bigl(\qquad\bigr)$

**A.** $a=1$, $b=-2$

**B.** $a=-1$, $b=2$

**C.** $a=1$, $b=2$

**D.** $a=-1$, $b=-2$

`````

## 复数的模有关的推论

### 共轭模长推论

`````{admonition} 定理 · 共轭模长推论
:class: important

- $|z|^{2}\ne z^{2}$. (设 $z=a+bi(a,b\in \mathbb{R},b\ne0)$, 则 $|z|^{2}=a^{2}+b^{2}$, $z^{2}=a^{2}-b^{2}+2abi$, 显然不等)

- $z\cdot\overline{z}=|z|^{2}=|\overline{z}|^{2}$ 是共轭复数的重要性质。

````{admonition} 提示
:class: tip

设 $z=a+bi$, 则 $\overline{z}=a-bi$, 所以 $|z|=|\overline{z}|=\sqrt{a^{2}+b^{2}}$, $z\cdot\overline{z}=(a+bi)(a-bi)=a^{2}-b^{2}i^{2}=a^{2}+b^{2}$

````

`````

`````{admonition} 例题 31
:class: note

已知$\overline{z}$是复数$z$的共轭复数, 则下列式子中与$z\cdot\overline{z}$不相等的是$\bigl(\qquad\bigr)$

**A.** $|\overline{z}^{2}|$

**B.** $|z|^{2}$

**C.** $|z^{2}|$

**D.** $\overline{z}^{2}$

`````

`````{admonition} 解答
:class: tip dropdown

动用上述结论可以干掉前两个选项，当然我们也可以严格设数来证明。

- 对于 A 选项，$|\overline{z}^{2}|=|\overline{z}\cdot\overline{z}|=|\overline{z}|\cdot|\overline{z}|=|\overline{z}|^{2}=a^{2}+b^{2}=z\cdot\overline{z}$;

- 对于 B 选项，因为 $|z|^{2}=a^{2}+b^{2}$, 结合（1）知 $z\cdot\overline{z}=|z|^{2}$;

- 对于 C 选项，$|z^{2}|=|z\cdot z|=|z|\cdot|z|=|z|^{2}=a^{2}+b^{2}$, 结合（1）知 $|z^{2}|=z\cdot\overline{z}$;

- 对于 D 选项，$\overline{z}^{2}=(a-bi)^{2}=a^{2}+b^{2}i^{2}-2abi=a^{2}-b^{2}-2abi\ne z\cdot\overline{z}$, 故选D.

`````

`````{admonition} 例题 32
:class: note

(2022 全国甲卷)
若 $z=-1+\sqrt{3}i$, 则 $\frac{z}{z\overline{z}-1}=($   $)$

**A.** $-1+\sqrt{3}i$

**B.** $-1-\sqrt{3}i$

**C.** $-\frac{1}{3}+\frac{\sqrt{3}}{3}i$

**D.** $-\frac{1}{3}-\frac{\sqrt{3}}{3}i$

`````

`````{admonition} 例题 33
:class: note

(多选)
设 $z_{1}$, $z_{2}$, $z_{3}$ 为复数, $z_{1}\ne0$, 下列命题中正确的是$\bigl(\qquad\bigr)$

**A.** 若 $|z_{2}|=|z_{3}|$, 则 $z_{2}=\pm z_{3}$

**B.** 若 $z_{1}z_{2}=z_{1}z_{3}$, 则 $z_{2}=z_{3}$

**C.** 若 $\overline{z}_{2}=z_{3}$, 则 $|z_{1}z_{2}|=|z_{1}z_{3}|$

**D.** 若 $z_{1}z_{2}=|z_{1}|^{2}$, 则 $z_{1}=z_{2}$

````{admonition} 解答
:class: tip dropdown

**对于 C 选项，也可以通过纯代数的形式求解。**

- 对于 A，$|z_{2}|=|z_{3}|$ 可看成复平面内 $|\overline{OZ_{2}}|=|\overline{OZ_{3}}|$, 但方向未定, 故 $z_2 = \pm z_3$ 不一定成立。举个反例, 取 $z_{2}=\sqrt{3}+i$, $z_{3}=1+\sqrt{3}i$, 则 $|z_{2}|=|z_{3}|=2$, 但 $z_{2}\ne\pm z_{3}$, 故A项错误;

- 对于 B，由 $z_{1}z_{2}=z_{1}z_{3}$ 两端同除以非零复数 $z_1$ 可得 $z_{2}=z_{3}$, 故B项正确;

- 对于 C，看到共轭, 想到模的性质。因为 $\overline{z}_{2}=z_{3}$, 所以 $|\overline{z}_{2}|=|z_{3}|$, 又 $|\overline{z}_{2}|=|z_{2}|$, 所以 $|z_{2}|=|z_{3}|$, 从而 $|z_{1}z_{2}|-|z_{1}z_{3}|=|z_{1}|\cdot|z_{2}|-|z_{1}|\cdot|z_{3}|=|z_{1}|(|z_{2}|-|z_{3}|)=0$, 故 $|z_{1}z_{2}|=|z_{1}z_{3}|$, 故C项正确;

- 对于 D，我们知道, $z_{1}\cdot\overline{z}_{1}=|z_{1}|^{2}$, 故要使 $z_1z_2 = |z_1|^2$, 只需 $z_2=\overline{z}_1$, 而不是 $z_{2}=z_{1}$。下面举个反例, 取 $z_{1}=1+i$, $z_{2}=1-i$, 满足 $z_{1}z_{2}=(1+i)(1-i)=1-i^{2}=2=|z_{1}|^{2}$, 但 $z_{1}\ne z_{2}$, 故D项错误。

```{admonition} 提示
:class: tip

对于C，设 $z_{1}=a+bi$, $z_{2}=c+di$, 其中 $a,b,c,d\in \mathbb{R}$, 因为 $\overline{z}_{2}=z_{3}$, 所以 $z_{3}=c-di$。

$$
\begin{aligned} |z_{1}z_{2}|=|(a+bi)(c+di)|=|(ac-bd)+(ad+bc)i|=\sqrt{(ac-bd)^{2}+(ad+bc)^{2}} \\ =\sqrt{a^{2}c^{2}-2acbd+b^{2}d^{2}+a^{2}d^{2}+2adbc+b^{2}c^{2}} \end{aligned}
$$

$$
\begin{aligned} |z_{1}z_{3}|=|(a+bi)(c-di)|=|(ac+bd)+(bc-ad)i|=\sqrt{(ac+bd)^{2}+(bc-ad)^{2}} \\ =\sqrt{a^{2}c^{2}+2acbd+b^{2}d^{2}+b^{2}c^{2}-2bcad+a^{2}d^{2}} \end{aligned}
$$

```

````

`````

`````{admonition} 例题 34
:class: note

(2023 浙江温州三模)(多选)
已知复数 $z_1, z_2$, 下列命题正确的是$\bigl(\qquad\bigr)$

**A.** $|z_{1}z_{2}|=|z_{1}|\cdot|z_{2}|$

**B.** 若 $|z_{1}|=|z_{2}|$, 则 $z_{1}=\pm z_{2}$

**C.** $z_{1}\overline{z_{1}}=|z_{1}|^{2}$

**D.** 若 $z_{1}^{2}=\overline{z}_{1}^{2}$, 则 $z_1$ 为实数

`````

### 乘除模长推论

`````{admonition} 定理 · 乘除模长推论
:class: important

已知 $z_1=a+b \mathrm{i}(a, b \in \mathrm{R}), z_2=c+d \mathrm{i}(c, d \in \mathrm{R})$ 且 $\left(c^2+d^2 \neq 0\right)$。则：

$$
\left|\frac{z_1}{z_2}\right|=\frac{\left|z_1\right|}{\left|z_2\right|}=\frac{\sqrt{a^2+b^2}}{\sqrt{c^2+d^2}}\left(c^2+d^2 \neq 0\right),\left|z_1 \cdot z_2\right|=\left|z_1\right| \cdot\left|z_2\right|=\sqrt{a^2+b^2} \cdot \sqrt{c^2+d^2}
$$

根据上式可以推出：

$$
|z|^n=|z^n|=|z| \cdot|z| \cdots|z|=|z|^n(n \in \mathrm{N}^*)
$$

`````

`````{admonition} 例题 35
:class: note

若复数 $z=(1-i)(1+2 i)$ ，则复数 $z$ 的虚部为 $\underline{\qquad\qquad}$; $\left|\frac{(1-i)(1+2 i)}{1+\sqrt{3} i}\right|=$ $\underline{\qquad\qquad}$.

`````

`````{admonition} 例题 36
:class: note

(15年高二下徐汇期中)
若 $z=\frac{(1+i)^4\left(-1-\sqrt{3} i\right)^7}{(1-i)^{12}}$, 则 $|z|=$ $\underline{\qquad\qquad}$.

`````
