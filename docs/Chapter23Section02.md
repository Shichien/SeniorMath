# 向量的运算

## 加减法和数乘

 **加法：平行四边形定则**
![向量的运算 · 图 454](images/fig-454.svg)

 **减法：三角形定则**
![向量的运算 · 图 455](images/fig-455.svg)

 **数乘**
![向量的运算 · 图 456](images/fig-456.svg)

### 向量的加法

`````{admonition} 定理 · 向量加法
:class: important

首尾相连，连连看！$\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$

`````

`````{admonition} 例题 1
:class: note

点 $O$ 是平行四边形 $A B C D$ 的两条对角线的交点，则 $\overrightarrow{A O}+\overrightarrow{O C}+\overrightarrow{C B}$ 等于 $\bigl(\qquad\bigr)$

**A.** $\overrightarrow{A B}$

**B.** $\overrightarrow{B C}$

**C.** $\overrightarrow{C D}$

**D.** $0$

`````

`````{admonition} 例题 2
:class: note

如图，在正六边形 $A B C D E F$ 中， $\overrightarrow{B A}+\overrightarrow{C D}+\overrightarrow{F B}$ 等于 $\bigl(\qquad\bigr)$

**A.** $\overrightarrow{0}$

**B.** $\overrightarrow{B E}$

**C.** $\overrightarrow{A D}$

**D.** $\overrightarrow{C F}$

`````

![向量的运算 · 图 457](images/fig-457.svg)

`````{admonition} 例题 3
:class: note

化简下列各式：

1. $\overrightarrow{A B}+\overrightarrow{B C}+\overrightarrow{C A}$ ；

1. $\overrightarrow{A B} + \overrightarrow{M B} + \overrightarrow{B O} + \overrightarrow{O M}$ ；

1. $\overrightarrow{O A}+\overrightarrow{O C}+\overrightarrow{B O}+\overrightarrow{C O}$ ；

1. $\overrightarrow{A B}+\overrightarrow{C A}+\overrightarrow{B D}+\overrightarrow{D C}$.

其中结果为 $\overrightarrow{0}$ 的个数是$\bigl(\qquad\bigr)$

**A.** $1$

**B.** $2$

**C.** $3$

**D.** $4$

`````

`````{admonition} 例题 4
:class: note

化简下列各式：

- $\overrightarrow{A B}+\overrightarrow{B C}+\overrightarrow{C D}+\overrightarrow{D A}$ ；

- $\overrightarrow{A B}+\overrightarrow{D F}+\overrightarrow{C D}+\overrightarrow{B C}+\overrightarrow{F A}$ ；

- $(\overrightarrow{A B}+\overrightarrow{M B})+(\overrightarrow{B O}+\overrightarrow{B C})+\overrightarrow{O M}$.

`````

`````{admonition} 例题 5
:class: note

如图，已知点 $D$、$E$、$F$ 分别是 $\triangle A B C$ 三边 $A B$、$B C$、$C A$ 的中点，求证： $\overrightarrow{E A}+\overrightarrow{F B}+\overrightarrow{D C}=\overrightarrow{0}$.

`````

![向量的运算 · 图 458](images/fig-458.svg)

`````{admonition} 定理 · 运算律
:class: important

不难验证，这样定义的向量运算满足：

1. 加法交换律：$\overrightarrow{a}+\overrightarrow{b} = \overrightarrow{b}+\overrightarrow{a}$

1. 加法结合律：$\overrightarrow{a}+(\overrightarrow{b}+\overrightarrow{c}) = (\overrightarrow{a}+\overrightarrow{b})+\overrightarrow{c}$

1. 加法有零元：$\overrightarrow{a}+\overrightarrow{0} = \overrightarrow{a}$

1. 数乘向量分配律：$\lambda(\overrightarrow{a}+\overrightarrow{b}) = \lambda\overrightarrow{a}+\lambda\overrightarrow{b}$

1. 数乘标量分配律：$(\lambda_1+\lambda_2)\overrightarrow{a} = \lambda_1\overrightarrow{a}+\lambda_2\overrightarrow{a}$

1. 数乘结合律：$\lambda_1 (\lambda_2\overrightarrow{a}) = (\lambda_1\lambda_2)\overrightarrow{a}$

1. 数乘有单位元：$1 \overrightarrow{a} = \overrightarrow{a}$

`````

`````{admonition} 例题 6
:class: note

已知 $\overrightarrow{a}$、$\overrightarrow{b}$ 是不平行的向量，若 $\overrightarrow{A B}=\overrightarrow{a}+2 \overrightarrow{b}, \overrightarrow{B C}=-4 \overrightarrow{a}-\overrightarrow{b}, \overrightarrow{C D}=-5 \overrightarrow{a}-3 \overrightarrow{b}$ ，则下列关系中正确的是 $\bigl(\qquad\bigr)$

**A.** $\overrightarrow{A D}=\overrightarrow{C B}$

**B.** $\overrightarrow{A D}=\overrightarrow{B C}$

**C.** $\overrightarrow{A D}=2 \overrightarrow{B C}$

**D.** $\overrightarrow{A D}=-2 \overrightarrow{B C}$

`````

## 向量的减法

`````{admonition} 定义 · 向量的减法
:class: important

减法可以转化为加法：

$$
\overrightarrow{a}-\overrightarrow{b} = \overrightarrow{a}+(-\overrightarrow{b})
$$

，当然也可以采用三角形定则，移项即可得到：

$$
\overrightarrow{AB} - \overrightarrow{AC} = \overrightarrow{CB}
$$

````{admonition} 提示
:class: tip

我们采用贱笑法来记忆这个向量公式。

````

`````

## 内积

内积也叫数量积。

`````{admonition} 定义 · 内积
:class: important

$$
\overrightarrow{a}\cdot \overrightarrow{b} = |\overrightarrow{a}||\overrightarrow{b}|\cos \langle \overrightarrow{a},\overrightarrow{b} \rangle
$$

其中$\langle \overrightarrow{a},\overrightarrow{b} \rangle \in [0,\pi]$是两向量的夹角，$|\overrightarrow{a}|$是向量的模长。此外，规定任何向量和零向量的内积都是0。

`````

`````{admonition} 定理 · 内积的运算律
:class: important

不难验证内积满足下列运算律：

1. 交换律：$\overrightarrow{a}\cdot \overrightarrow{b} = \overrightarrow{b} \cdot \overrightarrow{a}$

1. 分配律：$\overrightarrow{a}\cdot (\overrightarrow{b}+\overrightarrow{c}) = \overrightarrow{a} \cdot \overrightarrow{b} + \overrightarrow{a} \cdot \overrightarrow{c}$

1. 数乘结合律：$(\lambda \overrightarrow{a})\cdot \overrightarrow{b} = \lambda (\overrightarrow{a} \cdot \overrightarrow{b})$

`````

`````{admonition} 例题 7
:class: note

已知 $|\overrightarrow{a}|=|\overrightarrow{b}|=1$ ，且 $\overrightarrow{a}$ 与 $\overrightarrow{b}$ 的夹角为 $\frac{\pi}{3}$ ，则 $\overrightarrow{b}$ 与 $\overrightarrow{a}+\overrightarrow{b}$ 的夹角为 $\bigl(\qquad\bigr)$

**A.** $\frac{\pi}{12}$

**B.** $\frac{\pi}{6}$

**C.** $\frac{7 \pi}{12}$

**D.** $\frac{5 \pi}{6}$

`````

`````{admonition} 例题 8
:class: note

已知两个单位向量 $\overrightarrow{a}, \overrightarrow{b}$ 满足 $|\overrightarrow{a}+3 \overrightarrow{b}|=3$ ，则 $\overrightarrow{a}, \overrightarrow{b}$ 夹角的余弦值为 $\bigl(\qquad\bigr)$

**A.** $-\frac{1}{6}$

**B.** $-\frac{1}{3}$

**C.** $\frac{1}{6}$

**D.** $\frac{1}{3}$

`````

`````{admonition} 例题 9
:class: note

已知向量 $\overrightarrow{a}$ ，$\overrightarrow{b}$ 满足 $|\overrightarrow{a}+\overrightarrow{b}|=2|\overrightarrow{a}-\overrightarrow{b}|$ ，则 $\sin \langle\overrightarrow{a}, \overrightarrow{b}\rangle$ 的最大值为 $\bigl(\qquad\bigr)$

**A.** $\frac{\sqrt{3}}{3}$

**B.** $\frac{3}{5}$

**C.** $\frac{\sqrt{2}}{2}$

**D.** $\frac{4}{5}$

`````

## 投影

`````{admonition} 定义 · 投影
:class: important

定义$\overrightarrow{a}$在$\overrightarrow{b}$上的投影为：

$$
\overrightarrow{p} = \frac{|b|\cos \langle a,b \rangle}{|a|} \overrightarrow{a}
$$

`````
