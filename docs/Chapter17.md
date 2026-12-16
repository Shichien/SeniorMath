# 命题逻辑

## 命题的逆和否

`````{admonition} 定义 · 否命题
:class: important

命题$p$的否为$\neg p$；命题$p\implies q$的否为$\neg p \implies \neg q$。

`````

`````{admonition} 定义 · 逆命题
:class: important

命题$p\implies q$的逆为$q \implies p$。

`````

同时进行逆和否的操作得到的即为 **逆否命题** 。

`````{admonition} 定义 · 逆否命题
:class: important

命题$p\implies q$的逆否为$\neg q \implies \neg p$。-

`````

`````{admonition} 练习 1 · 逆否命题的真假
:class: note

逆否命题和原命题为等价命题，也即他们同时为真或者同时为假。

`````

`````{admonition} 解答
:class: tip dropdown

命题$p\implies q$和$\neg q \implies \neg p$互为逆否命题。

假设$p\implies q$为真，如果$q$是假命题，那么$p$一定也是假命题，否则通过$p \implies q$可以推出$q$是真命题从而矛盾。所以$\neg q \implies \neg p$。

`````

## 充分条件和必要条件

充分条件和必要条件是逻辑蕴涵关系中对命题的叫法。

`````{admonition} 定义 · 充分条件和必要条件
:class: important

在逻辑蕴含关系$p\implies q$中，$p$是$q$的充分条件，$q$是$p$的必要条件。

`````

`````{admonition} 定义 · 充要条件
:class: important

如果$p$既是$q$的充分条件，又是必要条件，那么称为充分必要条件，记作

$$
p\iff q
$$

也称这两个命题等价。

`````

## 逻辑量词

`````{admonition} 定义 · 存在和任意
:class: important

存在量词“存在”的意思是有一个满足条件即可，符号为$\exists$，全称量词“任意”的意思是对于所有考虑的对象都满足条件，符号为$\forall$。他们都是对命题的修饰，是逻辑量词的一种。

`````

`````{admonition} 练习 2 · 逻辑量词的否定
:class: note

$$
\forall x \in \mathbb{R}, \exists y \in \mathbb{R} \quad x+y=0
$$

写出这一命题的否定形式。

`````

`````{admonition} 解答
:class: tip dropdown

$$
\exists x \in \mathbb{R}, \forall y \in \mathbb{R} \quad x+y=0
$$

做否命题的时候，存在量词要改为全称量词，全称量词要改为存在量词。

`````

## 否命题和命题的否定

`````{admonition} 定义 · 命题的否定
:class: important

原命题：$\forall x \leq 0, ~ x \leq 1$

1. 否定：$\exists x \leq 0, x>1$

1. 否命题：$\forall x>0, x>1$

`````

`````{admonition} 例题 1
:class: note

设命题 $p: \forall m \in Z, m^2>2 m-3$ ，则 $\neg p$ 为 $\bigl(\qquad\bigr)$

**A.** $\forall m \in \mathrm{Z}, m^2 \leq 2 m-3$

**B.** $\exists m \in \mathrm{Z}, m^2 \leq 2 m-3$

**C.** $\exists m_0 \notin Z, m_0^2>2 m_0-3$

**D.** $\forall m \notin \mathrm{Z}, m^2 \leq 2 m-3$

`````

`````{admonition} 例题 2
:class: note

命题＂$\forall x \in \mathrm{R}, \exists n \in \mathrm{~N}^*$ ，使得 $n \geq x^2$＂的否定形式是 $\bigl(\qquad\bigr)$

**A.** $\forall x \in \mathrm{R}, \exists n \in \mathrm{~N}^*$ ，使得 $n<x^2$

**B.** $\forall x \in \mathrm{R}, \forall n \in \mathrm{~N}^*$ ，使得 $n<x^2$

**C.** $\exists x \in \mathrm{R}, \exists n \in \mathrm{~N}^*$ ，使得 $n<x^2$

**D.** $\exists x_0 \in \mathrm{R}, \forall n \in \mathrm{~N}^*$ ，使得 $n<x_0^2$

`````
