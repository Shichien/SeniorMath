# 集合

## 集合的定义

`````{admonition} 定义 · 集合
:class: important

集合是就是若干个 **互不相同** 的元素的 **无序** 组合。

`````

集合的关键性质在于其 **元素** 具有：

- 互异性：即一个集合中的元素必须互不相同．

- 无序性：即集合中元素的排列顺序是无关紧要的．

- 确定性：即给定一个集合，那么在所研究的范围内，有哪些元素属于这个集合是确定的．

`````{admonition} 例题 1
:class: note

已知集合 $A=\left\{a-2,12,2 a^2+5 a\right\}$ ，且 $-3 \in A$ ，则 $a=$ $\underline{\qquad\qquad}$.

`````

`````{admonition} 例题 2
:class: note

若集合 $A=\{x, 2 x-1\}$ ，且集合 $A$ 中元素不重复，则 $x$ 的取值范围是 $\underline{\qquad\qquad}$.

`````

`````{admonition} 例题 3
:class: note

集合 $\left\{2, m, m^2-3\right\}$ 中元素个数为 3 ，则 $m$ 不能取的值是 $\underline{\qquad\qquad}$.

`````

## 集合表示法

`````{admonition} 定义 · 列举法
:class: important

对于有限的集合，我们总可以把所有的元素列举出来，从而表示这个集合。例如$\{1,2,3\}$。

`````

`````{admonition} 例题 4
:class: note

把集合的所有元素列举出来，并用花括号「$\{\}$」括起来，这种表示集合的方法叫做列举法。如

1. 「地球上的四大洋」组成的集合为 $\{\text{太平洋，大西洋，印度洋，北冰洋}\}$。

1. 小于 10 的所有自然数组成的集合为 $A=\{0,1,2,3,4,5,6,7,8,9\}$。

1. 方程 $x^2=x$ 的所有实数根组成的集合为 $B=\{0,1\}$。

`````

`````{admonition} 提示
:class: tip

由于元素完全相同的两个集合相等，而与列举的顺序无关，因此一个集合可以有不同的列举方法．如上例中集合 $A$还可以写成 $A=\{2,1,4,7,8,3,6,9,0,5\}$ 等．

`````

`````{admonition} 定义 · 描述法
:class: important

对于无限的集合，我们可以通过描述它的性质来表示这个集合。例如偶数集合：$\{x|x=2n,n\in\mathbb{Z}\}$。

`````

`````{admonition} 例题 5
:class: note

一般地，设 $A$ 是一个集合，我们把集合 $A$ 中所有具有共同特征 $P(x)$ 的元素 $x$ 所组成的集合表示为：

$$
\{x \in A \mid P(x)\}
$$

这种表示集合的方法称为 **描述法** 。例如：

1. 小于 10 的所有自然数组成的集合为 $A=\{x \in \mathbb{N} \mid x<10\}=\{0,1,2,3,4,5,6,7,8,9\}$ ．

1. 方程 $x^2=x$ 的所有实数根组成的集合为 $B=\left\{x \in \mathbb{R} \mid x^2=x\right\}=\{0,1\}$ ．

1. 平面直角坐标系中，中心为原点、半径为 2 的圆形闭区域内的整点组成的集合为 $C=$ $\left\{(x, y) \mid x^2+y^2 \leq 2, x, y \in \mathbb{Z}\right\}$ ．

`````

`````{admonition} 提示
:class: tip

总之，竖线左侧表示集合中的 **元素** （及其范围），坚线右侧表示各个变量所满足的 **条件** ．

上述的 1 与 2 我们称为数集，3 称为点集。

`````

`````{admonition} 注意
:class: warning

如果 $a$ 是集合 $A$ 的元素，则称 $a$ 属于 集合 $A$ ，记作 $a \in A$ ；反之，则称 $a$ 不属于 集合 $A$ ，记作 $a \notin A$ 。

根据集合的确定性，对于一个元素 $a$ ，其与给定的集合 $A$ 之间的关系只有属于或不属于两种可能性。

`````

`````{admonition} 例题 6
:class: note

已知集合 $S=\{s \mid s=3 n+2, n \in \mathrm{Z}\}, ~ T=\{t \mid t=6 n+2, n \in \mathrm{Z}\}$ ，则 $S \cap T=$ $\bigl(\qquad\bigr)$

**A.** $\varnothing$

**B.** $S$

**C.** $T$

**D.** Z

`````

### 常用的符号

`````{admonition} 定义 · 常用符号
:class: important

- $\emptyset$：空集，表示不包含任何元素的集合。

- $\mathbb{N}$：自然数集，通常表示为 $\{0, 1, 2, \ldots\}$。

- $\mathbb{Z}$：整数集，通常表示为 $\{\ldots, -2, -1, 0, 1, 2, \ldots\}$。

- $\mathbb{Q}$：有理数集，表示所有可以表示为分数的数。

- $\mathbb{R}$：实数集，包含所有有理数和无理数。

- $\mathbb{C}$：复数集，包含所有形如 $a + bi$ 的数，其中 $a, b \in \mathbb{R}$ 且 $i$ 是虚数单位。

`````

## 集合间的关系

`````{admonition} 定义 · 包含（子集）
:class: important

$$
\forall x \in A ,\quad x \in B \iff A\subset B
$$

`````

`````{admonition} 定义 · 真包含（真子集）
:class: important

$$
A\subset B, B \not\subset A \iff A \subsetneqq B
$$

`````

`````{admonition} 定义 · 相等
:class: important

$$
A\subset B, B\subset A \iff A=B
$$

`````

`````{admonition} 练习 1 · 子集个数
:class: note

有$n$个元素的集合，恰有$2^n$个子集。

`````

`````{admonition} 解答
:class: tip dropdown

不妨考虑集合$A=\{1,2,3,\cdots,n\}$，设其的子集个数为$f(n)$。

那么$A$的所有子集中不含有元素$n$的子集刚好就是$\{1,2,3,\cdots,n-1\}$的所有子集；
并且$A$的所有子集中含有元素$n$的子集刚好对应$\{1,2,3,\cdots,n-1\}$的所有子集添加一个额外元素$n$。

所以有递推关系：

$$
f(n)=f(n-1)+f(n-1)
$$

考虑$n=0$的情况，也即是$A=\emptyset$。显然它的子集只有空集一个，也即是$f(0)=1$。根据上述递推关系可知$f(1)=2$，$f(2)=4$。依此类推即可得到$f(n)=2^n$。

`````

## 集合的运算

`````{admonition} 定义 · 交
:class: important

$$
A\cap B = \{x|x \in A, x \in B\}
$$

`````

`````{admonition} 定义 · 并
:class: important

$$
A\cup B = \{x|x \in A \quad or \quad x \in B\}
$$

`````

`````{admonition} 定义 · 补
:class: important

$$
\complement_B A=\{x|x\in B, x\notin A\}
$$

`````

`````{admonition} 定义 · 差
:class: important

$$
A-B = \{x|x\in A, x\notin B\}
$$

`````

`````{admonition} 例题 7
:class: note

（2022·I 卷·1）集合 $M=\{x \mid \sqrt{x}<4\}, \quad N=\{x \mid 3 x \geq 1\}$ ，则 $M \cap N=$ $\bigl(\qquad\bigr)$

**A.** $\{x \mid 0 \leq x<2\}$

**B.** $\left\{x \left\lvert\, \frac{1}{3} \leq x<2\right.\right\}$

**C.** $\{x \mid 3 \leq x<16\}$

**D.** $\left\{x \left\lvert\, \frac{1}{3} \leq x<16\right.\right\}$

`````

`````{admonition} 例题 8
:class: note

（2020·II 卷文·1）已知集合 $A=\{x| | x \mid<3, x \in Z\}, B=\{x| | x \mid>1, x \in Z\}$ ，则 $A \cap B=$ $\bigl(\qquad\bigr)$

**A.** $\varnothing$

**B.** $\{-3,-2,2,3)$

**C.** $\{-2,0,2\}$

**D.** $\{-2,2\}$

`````

`````{admonition} 例题 9
:class: note

（2017·江苏文理·1）已知集合 $A=\{1,2\}, B=\left\{a, a^2+3\right\}$ ，若 $A \cap B=\{1\}$ ，则实数 $a$ 的值为 $\underline{\qquad\qquad}$.

`````

`````{admonition} 例题 10
:class: note

（2015·I卷文·1）已知集合 $A=\{x \mid x=3 n+2, n \in \mathbf{N}\}, B=\{6,8,10,12,14\}$ ，则 $A \cap B$ 的元素个数为 $\bigl(\qquad\bigr)$

**A.** $5$

**B.** $4$

**C.** $3$

**D.** $2$

`````

`````{admonition} 定理 · De Morgan 定理（德·摩根定理）
:class: important

集合版：

$$
\overline{A\cap B} = \overline{A}\cup \overline{B}
$$

命题版：

$$
\neg (p \land q) \iff \neg p \lor \neg q
$$

![集合 · 图 411](images/fig-411.png)

*定理韦恩图可视化*

`````

`````{admonition} 例题 11
:class: note

已知全集 $U=\{1,2,3,4,5,6,7\} \quad A=\{2,4,5,7\} \quad B=\{3,4,5\}$
求 $(C_\cup A) \cup(C_\cup B)$ ．

`````

`````{admonition} 解答
:class: tip dropdown

解：法一（常规法）：

$$
C_{\cup} A=\{1,3,6\} \quad C_{\cup} B=\{1,2,6,7\}
$$

则：$(C_{\cup} A) \cup(C_{\cup} B)=\{1,2,3,6,7\}$

法二：根据德摩根定理可知：
$\left(C_{\cup A}\right) \cup\left(C_{\cup B}\right)=C_{\cup}(A \cap B)$ ．

$$
A \cap B=\{4,5\} \quad C_v(A \cap B)=\{1,2,3,6,7\}
$$

`````

## 容斥原理

`````{admonition} 定义 · 容斥原理
:class: important

对于两个集合 $A$ 和 $B$，它们的并集的元素个数可以通过以下公式计算：

用记号：$\mathrm{card}(A)$来表示$A$中的元素个数（在此，我们简化为使用 $|A|$表示$A$中的元素个数），那么有：

$$
|A\cup B| = |A|+|B|-|A\cap B|
$$

`````

`````{admonition} 证明
:class: tip dropdown

要证明上式，首先要说明：

$$
A\cap B=\emptyset \implies |A\cup B| = |A|+|B|
$$

和

$$
B\subset A \implies |A-B| = |A|-|B|
$$

对于有限集合，这两个式子是显然成立的，无限集合我们不做考虑。

其次，要理解：

$$
A\cup B = (A-A\cap B) + (B-A\cap B) + A\cap B
$$

并且上式出现的三个集合$A-A\cap B$，$B-A\cap B$，$A\cap B$是互不相交的。

最后就可以得到：

$$
\begin{aligned} & |A\cup B| \\ = & |(A-A\cap B| + (B-A\cap B) + A\cap B) \\ = & |A-A\cap B| + |B-A\cap B| + |A\cap B| \\ = & |A|-|A\cap B| + |B|-|A\cap B| + |A\cap B| \\ = & |A|+|B|-|A\cap B| \end{aligned}
$$

`````

`````{admonition} 例题 12
:class: note

某学校的一个年级共有100名学生，他们可以选择学习数学、物理、化学三门选修课。已知：

- 选修数学的学生有 50 人。选修物理的学生有 55 人。选修化学的学生有 60 人。

- 至少选修数学或物理一门的有 80 人。至少选修物理或化学一门的有 90 人。至少选修数学或化学一门的有 85 人。

- 每位学生至少选修了三门中的一门。

根据以上信息，求解以下问题：

1. 有多少学生同时选修了数学和物理？

1. 有多少学生同时选修了数学、物理和化学三门课程？

`````

`````{admonition} 解答
:class: tip dropdown

我们设集合 $A$ 为选修数学的学生集合，集合 $B$ 物理，集合 $C$ 为化学。
根据题意，我们有：

- $|A| = 50$, $|B| = 55$, $|C| = 60$

- $|A \cup B| = 80$, $|B \cup C| = 90$, $|A \cup C| = 85$

- $|A \cup B \cup C| = 100$

**1. 求同时选修数学和物理的学生人数**

这相当于求解集合 $A$ 和 $B$ 的交集大小，即 $|A \cap B|$。
根据集合的容斥原理公式：

$$
|A \cap B| = |A| + |B| - |A \cup B|
$$

代入数据得：
$|A \cap B| = 50 + 55 - 80 = 25$，所以，有 25 名学生同时选修了数学和物理。

**2. 求同时选修三门课程的学生人数**

这相当于求解集合 $A, B, C$ 的交集大小，即 $|A \cap B \cap C|$。
而两两相交的集合大小已经在第一问解决：

$$
|A \cap B| = 25
$$

$$
|B \cap C| = |B| + |C| - |B \cup C| = 55 + 60 - 90 = 25
$$

$$
|A \cap C| = |A| + |C| - |A \cup C| = 50 + 60 - 85 = 25
$$

根据三集合的容斥原理公式：

$$
|A \cup B \cup C| = |A| + |B| + |C| - (|A \cap B| + |B \cap C| + |A \cap C|) + |A \cap B \cap C|
$$

代入数据得：

$$
100 = 50 + 55 + 60 - (25 + 25 + 25) + |A \cap B \cap C|
$$

$$
|A \cap B \cap C| = 10
$$

`````

`````{admonition} 例题 13
:class: note

某中学的学生积极参加体育锻炼，其中有 $96 \%$ 的学生喜欢足球或游泳， $60 \%$ 的学生喜欢足球， $82 \%$ 的学生喜欢游泳，则该中学既喜欢足球又喜欢游泳的学生数占该校学生总数的比例是 $\bigl(\qquad\bigr)$

**A.** $62 \%$

**B.** $56 \%$

**C.** $46 \%$

**D.** $42 \%$

`````

`````{admonition} 例题 14
:class: note

已知集合 $\mathrm{U}=\mathrm{A} \cup \mathrm{B}$ 中有 $m$ 个元素， $\left(\mathrm{C}_{\mathrm{U}} \mathrm{A}\right) \cup\left(\mathrm{C}_{\mathrm{U}} \mathrm{B}\right)$ 中有 $n$ 个元素。若 $\mathrm{A} \cap \mathrm{B}$ 非空，则 $A \cap B$ 的元素个数为 $\bigl(\qquad\bigr)$

**A.** $m n$

**B.** $m+n$

**C.** $n-m$

**D.** $m-n$

`````

`````{admonition} 解答
:class: tip dropdown

此处应该选 D 项，根据容斥原理易得。

`````
