# 数列的递推关系

## 使用累加法求数列通项公式

`````{admonition} 定理 · $a_{n} - a_{n-1} = f(n)$ 形式
:class: important

若数列 $\{a_n\}$ 满足 $a_{n} - a_{n-1} = f(n)$ 的形式，则可以通过累加法求和得到通项公式。

`````

`````{admonition} 例题 88
:class: note

已知数列 $\left\{a_n\right\}$ 满足 $a_1=1, a_{n+1}=a_n+3 n$ ，则 $a_4=$ $\underline{\qquad\qquad}$ ，数列的通项公式 $a_n=$ $\underline{\qquad\qquad}$ ．

`````

`````{admonition} 例题 89
:class: note

已知数列 $\left\{a_n\right\}$ 满足 $a_1=1, a_{n+1}=a_n+2 n-1$ ，设 $b_n=\frac{2 a_n+4 n-4}{n}$ ，则数列 $\left\{b_n\right\}$ 的前 $n$ 项和为 $\bigl(\qquad\bigr)$

**A.** $n^2-\frac{n}{2}$

**B.** $n^2+\frac{n}{2}$

**C.** $n^2+n$

**D.** $n^2-n$

`````

`````{admonition} 例题 90
:class: note

已知数列 $\left\{a_n\right\}$ 满足：$a_1=1, a_2=2, S_{n+1}+S_{n-1}=2 S_n+\log _2\left(1+\frac{1}{n}\right)\left(n \geq 2, n \in \mathbf{N}^*\right)$ ，则 $a_8=$ $\bigl(\qquad\bigr)$

**A.** $2 \sqrt{2}$

**B.** $3$

**C.** $4$

**D.** $4 \sqrt{2}$

`````

`````{admonition} 提示
:class: tip

这题需要先使用 $S_n$ 和 $a_n$ 的关系作一下转化。

`````

## 使用累乘法求数列通项

`````{admonition} 例题 91
:class: note

在数列 $\left\{a_n\right\}$ 中，首项 $a_1=1, ~ n>1$ 时，$(n-1) a_n=(n+1) a_{n-1}$ ，则数列 $\left\{\frac{1}{a_n}\right\}$ 的前 100 项和为 $\underline{\qquad\qquad}$．

`````

`````{admonition} 例题 92
:class: note

已知数列 $\left\{a_n\right\}$ 的前 $n$ 项和为 $S_n, ~ 2 S_n=(n+1) a_n$ ，且 $a_1=1$ ．

1. 求数列 $\left\{a_n\right\}$ 的通项公式；

1. 若数列 $b_n=\frac{S_{2 n}}{2 n}$ ，

1. （i）求数列 $\left\{\frac{1}{b_n b_{n+1}}\right\}$ 的前 $n$ 项和 $T_n$ ；

1. （ii）若 $b_1, b_{3 n+1}, b_{c_n}$ 成等比数列，求数列 $\left\{\frac{n}{c_n+119}\right\}$ 中的最大项及此时 $n$ 的值．

`````

`````{admonition} 例题 93
:class: note

（2022·全国 I 卷·17）记 $S_n$ 为数列 $\left\{a_n\right\}$ 的前 $n$ 项和，已知 $a_1=1,\left\{\frac{S_n}{a_n}\right\}$ 是公差为 $\frac{1}{3}$ 的等差数列．

1. 求 $\left\{a_n\right\}$ 的通项公式；

1. 证明：$\frac{1}{a_1}+\frac{1}{a_2}+\cdots+\frac{1}{a_n}<2$ ．

`````

## 待定系数法构造求数列通项

`````{admonition} 定理 · 待定系数构造等比数列
:class: important

一般是 $a_n = Xa_{n-1} + Y$ 的形式，例如 $a_n = 3 a_{n-1} + 4$.

使用 $a_n - p = 3(a_{n-1} - p)$ 即可构造出一个等比数列 $\{{a_n} - p\}$.

`````

`````{admonition} 例题 94
:class: note

已知数列 $\left\{a_n\right\}$ 满足 $a_1=1, a_n=3 a_{n-1}+4(n \geq 2)$ ．

1. 证明：数列 $\left\{a_n+2\right\}$ 是等比数列；

1. 求数列 $\left\{a_n\right\}$ 的前 $n$ 项和 $S_n$ ．

`````

`````{admonition} 例题 95
:class: note

记数列 $\left\{a_n\right\}$ 的前 $n$ 项和为 $S_n$ ，已知 $S_n=2 a_n-n, ~ b_n=a_n+1$ ．

1. 证明：数列 $\left\{b_n\right\}$ 为等比数列，并求数列 $\left\{a_n\right\}$ 的通项公式；

1. 设 $c_n=b_n \cdot \log _2 b_{2 n+1}$ ，求数列 $\left\{c_n\right\}$ 的前 $n$ 项和 $T_n$ ．

`````

`````{admonition} 例题 96
:class: note

（2014 新课标 II，理 17）已知数列 $\left\{a_n\right\}$ 满足 $a_1=1, a_{n+1}=3 a_n+1$ ．

（I）证明 $\left\{a_n+\frac{1}{2}\right\}$ 是等比数列，并求 $\left\{a_n\right\}$ 的通项公式；

`````

## 整体法构造求数列通项

`````{admonition} 例题 97
:class: note

已知 $\left\{a_n\right\}$ 满足 $a_1=1$ ，且 $n a_{n+1}-(n+1) a_n=3 n^2+3 n$ ．

1. 求 $a_2, a_3$ ；

1. 证明：数列 $\left\{\frac{a_n}{n}\right\}$ 是等差数列，并求 $\left\{a_n\right\}$ 的通项公式．

`````

`````{admonition} 例题 98
:class: note

已知数列 $\left\{a_n\right\}$ 满足 $a_1=1, a_n-a_{n+1}=a_n a_{n+1}\left(n \in \mathbf{N}^*\right)$ 则 $a_{2024}=$ $\bigl(\qquad\bigr)$

**A.** $2024$

**B.** $2025$

**C.** $\frac{1}{2024}$

**D.** $\frac{1}{2025}$

`````

`````{admonition} 例题 99
:class: note

已知数列 $\left\{a_n\right\}$ 满足 $a_1=1, a_n-a_{n+1}=2 a_n a_{n+1}$ ，则数列 $\left\{a_n a_{n+1}\right\}$ 的前 8 项和为 $\bigl(\qquad\bigr)$

**A.** $\frac{8}{17}$

**B.** $\frac{12}{25}$

**C.** $\frac{7}{8}$

**D.** $\frac{8}{9}$

`````

`````{admonition} 例题 100
:class: note

已知数列 $\left\{a_n\right\}$ 满足 $a_1=\frac{3}{5},\left(4 a_n+1\right) a_{n+1}=3 a_n, S_n$ 为数列 $\left\{\frac{1}{a_n}\right\}$ 的前 $n$ 项和．

1. 求证：数列 $\left\{\frac{1}{a_n}-2\right\}$ 是等比数列；

1. 求数列 $\left\{a_n\right\}$ 的通项公式；

1. 求数列 $\left\{\frac{1}{a_n}\right\}$ 的前 $n$ 项和 $S_n$ ．

`````

`````{admonition} 例题 101
:class: note

已知数列 $\left\{a_n\right\}$ 的前 $n$ 项和为 $S_n, S_{n+1} S_n+a_{n+1}=0, a_1=1$ ，则 $a_{10}=$ $\underline{\qquad\qquad}$.

`````

## 特征方程法求通项公式

`````{admonition} 例题 102
:class: note

已知数列 $\left\{a_n\right\}$ 满足 $a_{n+1}=5 a_n-4 a_{n-1}(n \geq 2), ~ a_1=1, ~ a_2=13$ ，则 $\bigl(\qquad\bigr)$

- $a_{16}$ 的个位数为 3

- $a_{25}$ 的个位数为 1

- 对任意实数 $\lambda$ ，数列 $\left\{a_n+\lambda\right\}$ 都不是等比数列

- $\left\{a_n\right\}$ 的前 100 项和大于数列 $\left\{2^n\right\}$ 的前 200 项

`````

## 相似相减法求通项公式

`````{admonition} 例题 103
:class: note

设数列 $\left\{a_n\right\}$ 满足 $\frac{1}{2} a_1+\frac{1}{2^2} a_2+\frac{1}{2^3} a_3+\cdots+\frac{1}{2^n} a_n=n^2+3 n\left(n \in \mathbf{N}^*\right)$ ．

1. 求数列 $\left\{a_n\right\}$ 的通项公式；

1. 求数列 $\left\{a_n\right\}$ 的前 $n$ 项和 $S_n$ ．

`````

`````{admonition} 例题 104
:class: note

数列 $\left\{a_n\right\}$ 中，已知对任意自然数 $n, ~ a_1+a_2+a_3+\ldots+a_n=2^n-1$ ，则 $a_1^2+a_2^2+a_3^2+\cdots+a_n^2$ 等于 $\bigl(\qquad\bigr)$

**A.** $2^n-1$

**B.** $\left(2^n-1\right)^2$

**C.** $\frac{4^n-1}{3}$

**D.** $\frac{4^{n-1}+2}{3}$

`````

`````{admonition} 例题 105
:class: note

已知数列 $\left\{a_n\right\}$ 的前 $n$ 项和为 $S_n$ ，且 $\left\{a_n\right\},\left\{b_n\right\}$ 分别满足：$a_1+2 a_2+3 a_3+\cdots \cdots+n a_n=(n-1)\left(S_n+1\right)+1$，$b_n=2 \log _2 a_n+1$ ．

1. 求通项公式 $a_n, b_n$ ；

1. 求数列 $\left\{a_n b_n\right\}$ 的前 $n$ 项和．

`````

## 取倒数法求通项公式

`````{admonition} 例题 106
:class: note

已知数列 $\left\{a_n\right\}$ 中，$a_1=3, a_{n+1}=\frac{3 a_n}{a_n+2}$

1. 证明：数列 $\left\{1-\frac{1}{a_n}\right\}$ 为等比数列；

1. 求 $\left\{a_n\right\}$ 的通项公式；

1. 令 $b_n=\frac{a_{n+1}}{a_n}$ ，证明：$b_n<b_{n+1}<1$ ．

`````

## 不动点法求通项公式

`````{admonition} 例题 107
:class: note

已知数列 $\left\{a_n\right\}$ 满足 $a_1=\frac{1}{2}, a_{n+1} a_n=2 a_{n+1}-1$ ，令 $b_n=a_n-1$ ．

1. 求证：数列 $\left\{\frac{1}{b_n}\right\}$ 为等差数列；

1. 设 $c_n=\frac{a_{n+1}}{a_n}$ ，求证：数列 $\left\{c_n\right\}$ 的前 $n$ 项和 $T_n<n+\frac{3}{4}$ ．

`````
