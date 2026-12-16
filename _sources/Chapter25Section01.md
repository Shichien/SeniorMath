# 数列的基本概念

`````{admonition} 定理
:class: important

按照一定次序排列的一列数称为数列 (Sequence).

数列中的每一个数都叫做这个数列的项 (Term)．记作 $\{a_n\}$，其中 $a_n$ 称为数列的通项。

`````

## 数列的通项公式

`````{admonition} 定义
:class: important

数列 $\{a_n\}$ 的通项公式是一个函数 $f(n)$，使得对于每个正整数 $n$，都有 $a_n = f(n)$。

数列实际上就是一个函数中，只取了正整数的部分，这些离散的点组合起来，称为数列。

![数列的基本概念 · 图 480](images/fig-480.png)

`````

`````{admonition} 例题 1
:class: note

数列 $1, \frac{1}{2}, \frac{1}{3}, \frac{1}{4}, \dots$ 的通项公式可以表示为 $a_n = \frac{1}{n}$。

`````

`````{admonition} 习题 1
:class: note

数列 $1,4,9,16,25,...$ 的通项公式如何表示？

`````

### 数列的正整数性

`````{admonition} 定理
:class: important

数列中的 $a_n$ 一定是满足 $n \in \mathbf{N}^*$ 的条件，即 $n$ 是正整数。

`````

`````{admonition} 例题 2
:class: note

求数列 $a_n = n + \frac{5}{n}$ 的最小项是第几项？

`````

## 数列的前 $n$ 项和

`````{admonition} 定义
:class: important

数列 $\{a_n\}$ 的前 $n$ 项和记作 $S_n = a_1 + a_2 + \cdots + a_n$，其中 $n$ 是正整数。

`````

`````{admonition} 定理
:class: important

数列 $\{a_n\}$ 的前 $n$ 项和 $S_n$ 的通项公式可以使用 Sum 符号表示。为：$S_n = \sum_{k=1}^{n} a_k$。

`````

`````{admonition} 习题 2
:class: note

数列 $1,4,9,16,25,...$ 的前 $n$ 项和是多少？

`````

`````{admonition} 定理 · 平方和公式和立方和公式
:class: important

$$
1^2 + 2^2 + 3^2 + \dots + n^2
$$

其求和公式为：

$$
\sum_{i=1}^{n} i^2 = \frac{n(n+1)(2n+1)}{6}
$$

$$
1^3 + 2^3 + 3^3 + \dots + n^3
$$

其求和公式为：

$$
\sum_{i=1}^{n} i^3 = \left[ \frac{n(n+1)}{2} \right]^2
$$

`````

`````{admonition} 证明
:class: tip dropdown

我们使用草垛法证明。对于不同的 $n \times n$ 的正方形，可以取：

![数列的基本概念 · 图 481](images/fig-481.png)

我们把它复制成三份，则有 $3(1^2+2^2+3^2+\cdots+n^2)$.

![数列示意图](images/sequence-diagram-01.png)
复制成三份

![数列示意图](images/sequence-diagram-03.png)
补全成立体形状

再把顶层的一半补全到剩下的位置，就会有高为 $n+\frac{1}{2}$.
乘起来除以 $3$ 即可得到正确结果。

`````

`````{admonition} 提示
:class: tip

此处，感谢 [https://www.bilibili.com/video/BV1wR4y1a7yh](https://www.bilibili.com/video/BV1wR4y1a7yh) 的视频讲解。

`````

## $S_n$ 与 $a_n$ 的关系

`````{admonition} 定理
:class: important

对于任意数列 $\{a_n\}$，其前 $n$ 项和为 $S_n = a_1 + a_2 + \dots + a_n$。
其通项 $a_n$ 与前 $n$ 项和 $S_n$ 存在如下关系：

$$
a_n = \begin{cases} S_1 & n=1 \\ S_n - S_{n-1} & n \geq 2 \end{cases}
$$

此关系对任意数列都成立，是求通项公式的重要方法。使用后务必检验 $n=1$ 是否符合 $n \geq 2$ 的表达式。

`````

`````{admonition} 例题 3
:class: note

已知数列 $\{a_n\}$ 的前 $n$ 项和 $S_n = 2n^2 - n$，则其通项公式 $a_n$ 为 $\underline{\qquad\qquad}$

`````

`````{admonition} 例题 4
:class: note

设数列 $\{a_n\}$ 的前 $n$ 项和为 $S_n = n^2 + 3n + 1$。求数列的通项公式 $a_n$。

`````

`````{admonition} 注意
:class: warning

数列中一旦一个式子里同时出现了 $a_n$ 和 $S_n$，都是要把 $S_n$ 消掉的！这样才能完整地得到 $a_n$ 的关系！

方法是令 $n = n-1$

`````

`````{admonition} 例题 5
:class: note

（2023·甲卷·理 17）设 $S_n$ 为数列 $\left\{a_n\right\}$ 的前 $n$ 项和，已知 $a_2=1,2 S_n=n a_n$ ．

1. 求 $\left\{a_n\right\}$ 的通项公式；

`````

`````{admonition} 例题 6
:class: note

（2021·浙江·20）已知数列 $\left\{a_n\right\}$ 的前 $n$ 项和为 $S_n, a_1=-\frac{9}{4}$ ，且 $4 S_{n+1}=3 S_n-91$ ．

1. （1）求数列 $\left\{a_n\right\}$ 的通项；

`````

## 数列的单调性

`````{admonition} 定理
:class: important

严格增数列和严格减数列应该分别满足：

- 严格增数列：对于任意的正整数 $n$，都有 $a_n < a_{n+1}$。

- 严格减数列：对于任意的正整数 $n$，都有 $a_n > a_{n+1}$。

`````

`````{admonition} 例题 7
:class: note

已知数列 $\left\{a_n\right\}$ 的通项公式为 $a_n=\frac{k-n}{3^n}$ ，若 $\left\{a_n\right\}$ 是递增数列，则 $k$ 的取值范围为 $\bigl(\qquad\bigr)$

**A.** $(-\infty, 1)$

**B.** $(1,+\infty)$

**C.** $\left(-\infty, \frac{1}{2}\right)$

**D.** $\left(\frac{1}{2},+\infty\right)$

`````

`````{admonition} 例题 8
:class: note

已知数列 $\left\{a_n\right\}$ 是严格增数列且 $a_n=n^2+k n+2$（ $n$ 为正整数），则实数 $k$ 的取值范围为 $\underline{\qquad\qquad}$.

`````

`````{admonition} 解答
:class: tip dropdown

因为数列 $\left\{a_n\right\}$ 是严格增数列，则对任意的 $n \in \mathbf{N}^*, a_{n+1}>a_n$

即 $(n+1)^2+k(n+1)+2>n^2+k n+2$ ，可得 $k>-2 n-1$

显然数列 $\{-2 n-1\}$ 为递减数列，故 $k>(-2 n-1)_{\max }=-3$

因此，实数 $k$ 的取值范围是 $(-3,+\infty)$.

`````

`````{admonition} 例题 9
:class: note

已知数列 $\left\{a_n\right\}$ 的通项公式为 $a_n=\frac{3^n-1}{3^n}$ ，前 $n$ 项和为 $S_n$ ，则下列结论正确的是 $\bigl(\qquad\bigr)$（ **D 留到之后做** ）

**A.** $a_1=\frac{2}{3}$

**B.** $\left\{a_n\right\}$ 是递减数列

**C.** $a_n \geq \frac{2}{3}$

**D.** $S_n>n-\frac{1}{2}$

`````

`````{admonition} 例题 10
:class: note

已知数列 $\left\{a_n\right\}$ 的前 $n$ 项和 $S_n=9 n-n^2$ ，则下列说法正确的是 $\bigl(\qquad\bigr)$

**A.** $S_n$ 的最大值为 20

**B.** $a_1, a_7, a_4$ 成等比数列

**C.** 数列 $\left\{\frac{S_n}{n}\right\}$ 是递减数列

**D.** 数列 $\left\{\frac{a_n}{n}\right\}$ 是递增数列

`````

`````{admonition} 例题 11
:class: note

已知数列 $\left\{a_n\right\}$ 不是递增数列，且 $a_n=\left\{\begin{array}{l}3, n=1 \\ 2 k n-k+1, n \geq 2\end{array}\right.$ ，则 $k$ 的取值范围为  $\underline{\qquad\qquad}$.

`````

`````{admonition} 提示
:class: tip

请分为 $k > 0$ 和 $k < 0$ 两种情况来做。

`````

`````{admonition} 例题 12
:class: note

已知数列 $\left\{a_n\right\}$ 满足 $a_n=\left\{\begin{array}{l}(1-3 a) n+15 a, n \leq 4 \\ 4 a^{n-3}+4, n \geq 5\end{array}\right.$ ，若 $\forall n \in \mathbf{N}^*, a_{n+1}<a_n$ 恒成立，则实数 $a$ 的取值范围是 $\bigl(\qquad\bigr)$

**A.** $\left(0, \frac{3}{4}\right)$

**B.** $\left(\frac{1}{3},+\infty\right)$

**C.** $\left(\frac{1}{3}, \frac{3}{4}\right)$

**D.** $\left(\frac{1}{3}, \frac{3}{4}\right]$

`````

`````{admonition} 提示
:class: tip

回顾必修一单调性的知识即可。

`````

`````{admonition} 例题 13
:class: note

已知函数 $f(x)=\left\{\begin{array}{c}x^2+a x+5, x \leq 1 \\ -\frac{a}{x}, x>1\end{array}\right.$ 是 $\mathbf{R}$ 上的减函数，则实数 $a$ 的取值范围是 $\bigl(\qquad\bigr)$

**A.** $-3 \leq a \leq-2$

**B.** $-3 \leq a \leq 0$

**C.** $a \leq-2$

**D.** $a<0$

`````

`````{admonition} 例题 14
:class: note

已知函数 $f(x)=\left\{\begin{array}{l}-x^2-a x-5, x \leq 1 \\ \frac{a}{x}, x>1\end{array}\right.$ 是 R 上的增函数，则 $a$ 的取值范围是 $\bigl(\qquad\bigr)$

**A.** $-3 \leq a \leq-2$

**B.** $a \leq-2$

**C.** $-3 \leq a \leq 0$

**D.** $a \leq 0$

`````

## 周期数列

`````{admonition} 定理
:class: important

如果数列 $\{a_n\}$ 存在正整数 $p$ 使得对于任意的正整数 $n$，都有 $a_{n+p} = a_n$，则称 $\{a_n\}$ 为周期数列，$p$ 称为周期。

`````

`````{admonition} 提示
:class: tip

并不是所有的数列都能简单地看出周期是多少。

在处理周期数列时，可以通过观察数列的前几项来猜测周期。

`````

`````{admonition} 例题 15
:class: note

数列 $\left\{a_n\right\}$ 满足 $a_{n+1}=\left\{\begin{array}{l}2 a_n, 0 \leq a_n \leq 1 \\ a_n-1,\left(a_n>1\right)\end{array}\right.$ ，且 $a_1=\frac{6}{7}$ ，则 $a_{2017}=$ $\underline{\qquad\qquad}$.

`````

`````{admonition} 例题 16
:class: note

在数列 $\left\{a_n\right\}$ 中，已知 $a_1=6, ~ a_2=3, ~ a_{n+1}=a_{n+2}+a_n$ ，则 $a_{2025}=$ $\bigl(\qquad\bigr)$

**A.** $3$

**B.** $-3$

**C.** $6$

**D.** $-6$

`````

`````{admonition} 解答
:class: tip dropdown

数列 $\left\{a_n\right\}$ 中，由 $a_{n+1}=a_{n+2}+a_n$ ，得

$~ a_{n+2}=a_{n+3}+a_{n+1}$ ，所以 $a_{n+3}=-a_n$ ，所以 $a_{n+6}=-a_{n+3}=a_n$

因此数列 $\left\{a_n\right\}$ 是周期数列，周期为 6 ，所以 $a_{2025}=a_{337 \times 6+3}=a_3=-3$

`````

`````{admonition} 例题 17
:class: note

已知数列 $\left\{a_n\right\}$ 满足 $a_1=1, a_{n+1}=2-\frac{4}{a_n}$ ，则 $\left\{a_n\right\}$ 的前 2025 项和为 $\bigl(\qquad\bigr)$

**A.** $2024$

**B.** $2025$

**C.** $2026$

**D.** $2027$

`````

## 数列求和

`````{admonition} 例题 18
:class: note

（2020·浙江·11）已知数列 $\left\{a_n\right\}$ 满足 $a_n=\frac{n(n+1)}{2}$ ，则 $S_3=$ $\underline{\qquad\qquad}$ ．

`````

`````{admonition} 例题 19
:class: note

（2019·上海·8）已知数列 $\left\{a_n\right\}$ 前 $n$ 项和为 $S_n$ ，且满足 $S_n+a_n=2$ ，则 $S_5=$ $\underline{\qquad\qquad}$ ．

`````
