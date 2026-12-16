# 第2讲  空间中的平行关系

## 夯基础

### 点、线确定平面

`````{admonition} 例题 27 · ★★☆☆☆
:class: note

下列四个条件中，能确定一个平面的条件是

**A.** 空间任意三点

**B.** 空间两条直线

**C.** 空间两条平行直线

**D.** 一条直线和一个点

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** C

**A.** 当这三个点共线时经过这三点的平面有无数个，故A错

**B.** 当这两条直线是异面直线时，则根据异面直线的定义可得这对异面直线不同在任何一个平面内，故B错

**C.** 根据确定平面的公理的推论可知两条平行直线可唯一确定一个平面，故C对

**D.** 此点在此直线上时有无数个平面经过这条直线和这个点，故D错

故选：C．

`````

`````{admonition} 例题 28 · ★★☆☆☆
:class: note

空间四点最多可确定平面的个数是

**A.** $1$

**B.** $2$

**C.** $3$

**D.** $4$

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** D

根据题意知，空间四点确定的直线的位置关系有三种

①当空间四点确定的两条直线平行或相交或有且只有三点共线时，则四个点确定 $1$ 个平面

②当空间四点确定的两条直线异面时，四点不共面，如三棱锥的顶点和底面上的顶点，则四个点确定 $4$ 个平面

③当空间四点在一条直线上时，可确定 $0$ 个平面

故空间四点最多可确定 $4$ 个平面

故选：D．

`````

### 直线与平面平行

`````{admonition} 例题 29 · ★☆☆☆☆
:class: note

直线 $l\parallel \alpha$，在 $\alpha$ 内与 $l$ 平行的直线

**A.** 有 $1$ 条

**B.** 有 $2$ 条

**C.** 有无数条

**D.** 不可能有无数条

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** C

直线 $l\parallel \alpha$

则平面 $\alpha$ 内必有一条直线 $m$ 与 $l$ 平行

平面 $\alpha$ 内有无数条直线与 $m$ 平行

则平面 $\alpha$ 内与 $l$ 平行的直线有无数条

故选：C．

`````

`````{admonition} 例题 30 · ★★☆☆☆
:class: note

在正方体 $ABCD-A_1B_1C_1D_1$ 中，$H$，$E$，$F$，$G$ 分别为 $DC$，$BB_1$，$AA_1$，$CC_1$ 的中点，则与平面 $HFE$ 平行的直线是

**A.** $B_1G$

**B.** $BD$

**C.** $A_1C_1$

**D.** $B_1C$

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** A

![第2讲  空间中的平行关系 · 图 282](images/fig-282.svg)
连接 $B_1G$，$CE$，$FD$

把平面 $HEF$ 延展成平面 $CDFE$

$\because E$，$G$ 分别是 $B_1B$，$C_1C$ 的中点

$$
\therefore B_1G\parallel CE
$$

又 $CE\subset$ 平面 $CDFE$，$B_1G\not\subset$ 平面 $CDFE$

$\therefore B_1G\parallel$ 平面 $CDFE$

故而 $B_1G\parallel$ 平面 $HFE$

故选：A．

`````

`````{admonition} 例题 31 · ★☆☆☆☆
:class: note

在正方体 $ABCD-A_1B_1C_1D_1$ 中，$E$ 为 $DD_1$ 的中点，则下列直线中与平面 $ACE$ 平行的是

**A.** $BA_1$

**B.** $BD_1$

**C.** $BC_1$

**D.** $BB_1$

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** B

![第2讲  空间中的平行关系 · 图 283](images/fig-283.svg)
如图，连接 $BD$，与 $AC$ 交于 $O$ 点，则 $O$ 是 $BD$ 中点，连接 $OE$，$BD_1$

又 $\because E$ 为 $DD_1$ 的中点

$$
\therefore OE\parallel BD_1
$$

$\because OE\subset$ 平面 $ACE$，$BD_1\not\subset$ 平面 $ACE$

$\therefore BD_1\parallel$ 平面 $ACE$

故选：B．

`````

`````{admonition} 例题 32 · ★☆☆☆☆
:class: note

在正方体 $ABCD-A_1B_1C_1D_1$ 中，$M$ 是棱 $CD$ 上的动点，则直线 $MC_1$ 与平面 $AA_1B_1B$ 的位置关系是
![第2讲  空间中的平行关系 · 图 284](images/fig-284.svg)

**A.** 相交

**B.** 平行

**C.** 异面

**D.** 相交或平行

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** B

$\because MC_1\subset$ 平面 $DD_1C_1C$，平面 $AA_1B_1B\parallel$ 平面 $DD_1C_1C$

$\therefore MC_1\parallel$ 平面 $AA_1B_1B$

故选：B．

`````

`````{admonition} 例题 33 · ★★☆☆☆
:class: note

如图，在四棱锥 $P-ABCD$ 中，平面 $PAD\perp$ 平面 $ABCD$，$AB=AD$，$\angle BAD=60^{\circ}$，$E$，$F$ 分别是 $AP$，$AD$ 的中点，求证：直线 $EF\parallel$ 平面 $PCD$；
![第2讲  空间中的平行关系 · 图 285](images/fig-285.svg)

`````

`````{admonition} 解答
:class: tip dropdown

在 $\triangle PAD$ 中，因为 $E$，$F$ 分别为 $AP$，$AD$ 的中点

所以 $EF\parallel PD$

又因为 $EF$ 不在平面 $PCD$ 中，$PD\subset$ 平面 $PCD$

所以直线 $EF\parallel$ 平面 $PCD$

`````

### 平面与平面平行

`````{admonition} 例题 34 · ★★☆☆☆
:class: note

在正方体 $EFGH-E_1F_1G_1H_1$ 中，平面 $E_1FG_1$ 与平面 $EGH_1$，平面 $FHG_1$ 与平面 $F_1H_1G$，平面 $F_1H_1H$ 与平面 $FHE_1$，平面 $E_1HG_1$ 与平面 $EH_1G$ 中互相平行的对数为

**A.** $0$

**B.** $1$

**C.** $2$

**D.** $3$

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** B

由图形易得 $E_1F\parallel H_1G$，$EG\parallel E_1G_1$，$E_1F\cap E_1G_1=E_1$，$H_1G\cap EG=G$，从而易得平面 $E_1FG_1\parallel$ 平面 $EGH_1$

在平面 $FHG_1$ 中，$F_1G$ 与 $FG_1$ 相交，则平面 $FHG_1$ 与平面 $F_1H_1G$ 相交

$HH_1\cap FH=H$，则平面 $F_1H_1H$ 与平面 $FHE_1$ 相交

在平面 $EH_1G$ 中，$EH_1$ 与 $E_1H$ 相交，平面 $E_1HG_1$ 与平面 $EH_1G$ 相交

故选：B．

`````

`````{admonition} 例题 35 · ★★☆☆☆
:class: note

如图所示，在直四棱柱 $ABCD-A_1B_1C_1D_1$ 中，$A_1A=2$，底面是边长为 $1$ 的正方形，$E$，$F$，$G$ 分别是棱 $BB_1$，$AA_1$，$AD$ 的中点，则平面 $A_1DE$ 与平面 $BGF$ 的位置关系是（填“平行”或“相交”）．
![第2讲  空间中的平行关系 · 图 286](images/fig-286.svg)

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** 平行

![第2讲  空间中的平行关系 · 图 287](images/fig-287.svg)
$\because$ 在直四棱柱 $ABCD-A_1B_1C_1D_1$ 中，$A_1A=2$，底面是边长为 $1$ 的正方形

$E$，$F$，$G$ 分别是棱 $BB_1$，$AA_1$，$AD$ 的中点

$\therefore FG\parallel A_1D$，$A_1F\parallel BE$

$\therefore$ 四边形 $FBEA_1$ 是平行四边形

$$
\therefore BF\parallel A_1E
$$

$\because BG\cap FG=G$，$A_1D\cap A_1E=A_1$

$BG$，$FG\subset$ 平面 $BGF$，$A_1D$，$A_1E\subset$ 平面 $A_1DE$

$\therefore$ 平面 $A_1DE\parallel$ 平面 $BGF$

故答案为：平行．

`````

`````{admonition} 例题 36 · ★★☆☆☆
:class: note

如图，已知四棱锥 $P-ABCD$ 的底面是平行四边形，点 $M$，$N$，$Q$ 分别在 $PA$，$BD$，$PD$ 上，且 $PM:MA=BN:ND=PQ:QD$，求证：平面 $MNQ\parallel$ 平面 $PBC$．
![第2讲  空间中的平行关系 · 图 288](images/fig-288.svg)

`````

`````{admonition} 解答
:class: tip dropdown

$\because$ 在 $\triangle PBD$ 中，$BN:ND=PQ:QD$

$$
\therefore QN\parallel PB
$$

又 $QN\not\subset$ 平面 $PBC$，$PB\subset$ 平面 $PBC$

$\therefore QN\parallel$ 平面 $PBC$

$\because$ 在 $\triangle PAD$ 中，$PM:MA=PQ:QD$

$$
\therefore MQ\parallel AD
$$

又 $AD\parallel BC$

$$
\therefore MQ\parallel BC
$$

又 $MQ\not\subset$ 平面 $PBC$，$BC\subset$ 平面 $PBC$

$\therefore MQ\parallel$ 平面 $PBC$

又 $MQ\cap NQ=Q$，$MQ\subset$ 平面 $MNQ$，$NQ\subset$ 平面 $MNQ$

$\therefore$ 平面 $MNQ\parallel$ 平面 $PBC$

`````

## 刷中档

### 直线与平面平行

`````{admonition} 例题 37 · ★★☆☆☆
:class: note

下列四个正方体图形中，$A$，$B$ 为正方体的两个顶点，$M$，$N$，$P$ 分别为其所在棱的中点，能得出直线 $AB\parallel$ 平面 $MNP$ 的图形的序号是
![第2讲  空间中的平行关系 · 图 289](images/fig-289.svg)

**A.** ①③

**B.** ①④

**C.** ②③

**D.** ②④

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** B

对图①，构造 $AB$ 所在的对角面，可以证明这个对角面与平面 $MNP$ 平行，由线面平行的定义可得 $AB\parallel$ 平面 $MNP$．

对图④，通过证明直线 $AB\parallel PN$ 得到直线 $AB\parallel$ 平面 $MNP$

对于②、③无论用定义还是判定定理都无法证明线面平行

故选：B．

`````

`````{admonition} 例题 38 · ★★☆☆☆
:class: note

如图，在下列四个正方体中，$A$，$B$ 为正方体的两个顶点，$M$，$N$，$Q$ 为所在棱的中点，则在四个正方体中，直线 $AB$ 与平面 $MNQ$ 不平行的是

**A.** ![第2讲  空间中的平行关系 · 图 290](images/fig-290.svg)

**B.** ![第2讲  空间中的平行关系 · 图 291](images/fig-291.svg)

**C.** ![第2讲  空间中的平行关系 · 图 292](images/fig-292.svg)

**D.** ![第2讲  空间中的平行关系 · 图 293](images/fig-293.svg)

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** A

**A.** 因为直线 $AB$ 与平面 $MNQ$ 相交，所以直线 $AB$ 与平面 $MNQ$ 不平行

**B.** 因为 $AB\parallel MQ$，且直线 $AB\not\subset$ 平面 $MNQ$，直线 $MQ\subset$ 平面 $MNQ$，所以直线 $AB\parallel$ 平面 $MNQ$

**C.** 因为 $AB\parallel MQ$，且直线 $AB\not\subset$ 平面 $MNQ$，直线 $MQ\subset$ 平面 $MNQ$，所以直线 $AB\parallel$ 平面 $MNQ$

**D.** 因为 $AB\parallel NQ$，且直线 $AB\not\subset$ 平面 $MNQ$，直线 $NQ\subset$ 平面 $MNQ$，所以直线 $AB\parallel$ 平面 $MNQ$

故选：A．

`````

`````{admonition} 例题 39 · ★★★☆☆
:class: note

如图，在三棱柱 $ABC-A_1B_1C_1$ 中，$AM=2MA_1$，$BN=2NB_1$，过 $MN$ 作一平面交底面三角形 $ABC$ 的边 $BC$，$AC$ 于点 $E$，$F$（$E$、$F$ 与端点不重合），则
![第2讲  空间中的平行关系 · 图 294](images/fig-294.svg)

**A.** $MF\parallel NE$

**B.** 四边形 $MNEF$ 为梯形

**C.** 四边形 $MNEF$ 为平行四边形

**D.** $A_1B_1\parallel NE$

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** B

$\because$ 在平行四边形 $AA_1B_1B$ 中，$AM=2MA_1$，$BN=2NB_1$

$$
\therefore AM\overset{\parallel }{=}BN
$$

$$
\therefore MN\overset{\parallel }{=}AB
$$

又 $MN\not\subset$ 平面 $ABC$，$AB\subset$ 平面 $ABC$

$\therefore MN\parallel$ 平面 $ABC$

又 $MN\subset$ 平面 $MNEF$，平面 $MNEF\cap$ 平面 $ABC=EF$

$$
\therefore MN\parallel EF
$$

$\therefore EF\parallel AB$，显然在 $\triangle ABC$ 中，$EF\neq AB$

$$
\therefore EF\neq MN
$$

所以四边形 $MNEF$ 为梯形

故选：B．

`````

`````{admonition} 例题 40 · ★★☆☆☆
:class: note

如图，四棱锥 $P-ABCD$ 中，$M$，$N$ 分别为 $AC$，$PC$ 上的点，且 $MN\parallel$ 平面 $PAD$，则
![第2讲  空间中的平行关系 · 图 295](images/fig-295.svg)

**A.** $MN\parallel PD$

**B.** $MN\parallel PA$

**C.** $MN\parallel AD$

**D.** 以上均有可能

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** B

$\because MN\parallel$ 平面 $PAD$，$MN\subset$ 平面 $PAC$，平面 $PAC\cap$ 平面 $PAD=PA$，

$\therefore MN\parallel PA$．

故选：B．

`````

`````{admonition} 例题 41 · ★★★☆☆
:class: note

在如图所示的正四棱柱 $ABCD-A_1B_1C_1D_1$ 中，$E$，$F$ 分别是棱 $B_1B$，$AD$ 的中点，直线 $BF$ 与平面 $AD_1E$ 的位置关系是
![第2讲  空间中的平行关系 · 图 296](images/fig-296.svg)

**A.** 平行

**B.** 相交但不垂直

**C.** 垂直

**D.** 无法确定

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** A

取 $AD_1$ 的中点 $O$，连接 $OE$，$OF$，则易得 $OF$ 平行且等于 $BE$
![第2讲  空间中的平行关系 · 图 297](images/fig-297.svg)
$\therefore$ 四边形 $BFOE$ 是平行四边形

$$
\therefore BF\parallel OE
$$

$\because BF\not\subset$ 平面 $AD_1E$，$OE\subset$ 平面 $AD_1E$

$\therefore BF\parallel$ 平面 $AD_1E$

故选：A．

`````

`````{admonition} 例题 42 · ★★★☆☆
:class: note

如图，在四棱锥 $P-ABCD$ 中，底面 $ABCD$ 是边长为 $a$ 的正方形，侧面 $PAD\perp$ 底面 $ABCD$，且 $PA=PD=\dfrac{\sqrt{2}}{2}AD$，设 $E$，$F$ 分别为 $PC$，$BD$ 的中点．求证：$EF\parallel$ 平面 $PAD$．
![第2讲  空间中的平行关系 · 图 298](images/fig-298.svg)

`````

`````{admonition} 解答
:class: tip dropdown

![第2讲  空间中的平行关系 · 图 299](images/fig-299.svg)
因为 $ABCD$ 为正方形，连接 $AC$ 交 $BD$ 于点 $F$

又因为在 $\triangle CPA$ 中，$F$ 为 $AC$ 中点，$E$ 为 $PC$ 中点

所以 $EF\parallel PA$，且 $PA\subset$ 平面 $PAD$，$EF\not\subset$ 平面 $PAD$

`````

### 平面与平面平行

`````{admonition} 例题 43 · ★★★☆☆
:class: note

已知直四棱柱 $ABCD-A_1B_1C_1D_1$，$AD=DD_1=2$，$BC=DC=1$，$DC\perp BC$，$AD\parallel BC$，$E$，$F$ 分别为 $CC_1$，$DD_1$ 的中点．求证：面 $BEF\parallel$ 面 $AD_1C_1$．
![第2讲  空间中的平行关系 · 图 300](images/fig-300.svg)

`````

`````{admonition} 解答
:class: tip dropdown

取 $AD$ 的中点 $G$，连接 $FG$，$BG$，如图所示
![第2讲  空间中的平行关系 · 图 301](images/fig-301.svg)
$\because G$ 为 $AD$ 的中点，$AD=2$

$$
\therefore DG=1
$$

又 $AD\parallel BC$，$BC=1$

$\therefore DG\parallel BC$，$DG=BC$

$\therefore$ 四边形 $BCDG$ 为平行四边形

$\therefore BG\parallel CD$，$BG=CD$

又 $E$，$F$ 分别为 $CC_1$，$DD_1$ 的中点

$\therefore EF\parallel CD$，$EF=CD$

$\therefore BG\parallel EF$，$BG=EF$

$\therefore$ 四边形 $BEFG$ 为平行四边形

$$
\therefore GF\parallel BE
$$

又在 $\triangle ADD_1$ 中，$GF$ 为其中位线

$$
\therefore GF\parallel AD_1
$$

$$
\therefore AD_1\parallel BE
$$

又 $AD_1\not\subset$ 平面 $BEF$，$BE\subset$ 平面 $BEF$

$\therefore AD_1\parallel$ 平面 $BEF$

由 $E$，$F$ 分别为 $CC_1$，$DD_1$ 的中点，显然有 $C_1D_1\parallel EF$

又 $C_1D_1\not\subset$ 平面 $BEF$，$EF\subset$ 平面 $BEF$

$\therefore C_1D_1\parallel$ 平面 $BEF$

$$
\because AD_1\cap C_1D_1=D_1
$$

$\therefore$ 面 $BEF\parallel$ 面 $AD_1C_1$

`````

`````{admonition} 例题 44 · ★★★☆☆
:class: note

已知平面 $\alpha\parallel$ 平面 $\beta$，$P$ 是 $\alpha$，$\beta$ 外一点，过 $P$ 点的两条直线 $PAC$，$PBD$ 分别交 $\alpha$ 于 $A$，$B$，交 $\beta$ 于 $C$，$D$，且 $PA=6$，$AC=9$，$AB=8$，则 $CD$ 的长为

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** $20$ 或 $4$

如图所示，
![第2讲  空间中的平行关系 · 图 302](images/fig-302.svg)
因为平面 $\alpha\parallel$ 平面 $\beta$

所以 $AB\parallel CD$

$$
\therefore \triangle PAB\backsim\triangle PCD
$$

$$
\therefore \dfrac{PA}{PC}=\dfrac{AB}{CD}
$$

$$
\therefore CD=\dfrac{8\times 15}{6}=20
$$

当 $P$ 在平面 $\alpha$ 与平面 $\beta$ 之间时

$$
\therefore \dfrac{PA}{PC}=\dfrac{AB}{CD}
$$

$$
\therefore CD=\dfrac{8\times 3}{6}=4
$$

故答案为：$20$ 或 $4$．

`````

### 点共线、线共点问题

`````{admonition} 例题 45 · ★★★☆☆
:class: note

如图，三棱锥 $P-ABC$ 中，$M$，$N$ 分别是 $AP$，$AB$ 的中点，$E$，$F$ 分别是 $PC$，$BC$ 上的点且 $\dfrac{PE}{EC}=\dfrac{BF}{FC}=2$，下列命题正确的是
![第2讲  空间中的平行关系 · 图 303](images/fig-303.svg)

**A.** $MN=EF$

**B.** $ME$ 与 $NF$ 是异面直线

**C.** $AC\parallel$ 平面 $MNFE$

**D.** 直线 $ME$，$NF$，$AC$ 相交于同一点

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** D

依题意，$M$，$N$ 分别是 $AP$，$AB$ 的中点，$E$，$F$ 分别是 $PC$，$BC$ 上的点且 $\dfrac{PE}{EC}=\dfrac{BF}{FC}=2$

所以 $MN\parallel PB$，$MN=\dfrac{1}{2}PB$，$EF\parallel PB$，$EF=\dfrac{1}{3}PB$

故A选项错误，B选项错误

易知 $M$，$E\in$ 平面 $APC$，$N$，$F\in$ 平面 $ABC$，平面 $APC\cap$ 平面 $ABC=AC$

设 $ME\cap NF=G$

则由公理 $3$ 知 $G\in AC$

即直线 $ME$，$NF$，$AC$ 相交于同一点 $G$

故D选项正确，C选项错误

故选：D．

`````

### 点、线共面

`````{admonition} 例题 46 · ★★☆☆☆
:class: note

下列四个图形中，正方体棱上的四个中点共面的图形是
![第2讲  空间中的平行关系 · 图 304](images/fig-304.svg)

**A.** 甲与乙

**B.** 乙与丙

**C.** 丙与丁

**D.** 丁与甲

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** A

分别连接各中点，如图所示
![第2讲  空间中的平行关系 · 图 305](images/fig-305.svg)
观察四个图形，则可发现正方体棱上的四个中点共面的图形是甲与乙

故选：A．

`````

## 提能力

### 点、线确定平面问题

`````{admonition} 例题 47 · ★★★☆☆
:class: note

在正方体 $ABCD-A_1B_1C_1D_1$ 中，$E$，$F$ 分别为棱 $AA_1$，$CC_1$ 的中点，则在空间中与三条直线 $A_1D_1$，$EF$，$CD$ 都相交的直线

**A.** 不存在

**B.** 有且只有两条

**C.** 有且只有三条

**D.** 有无数条

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** D

![第2讲  空间中的平行关系 · 图 306](images/fig-306.svg)
在 $EF$ 上任意取一点 $M$

直线 $A_1D_1$ 与 $M$ 确定一个平面

这个平面与 $CD$ 有且仅有 $1$ 个交点 $N$，当 $M$ 取不同的位置就确定不同的平面

从而与 $CD$ 有不同的交点 $N$

而直线 $MN$ 与这 $3$ 条异面直线都有交点．如图

故选：D．

`````

`````{admonition} 例题 48 · ★★★☆☆
:class: note

在棱长为 $10$ 的正方体 $ABCD-A_1B_1C_1D_1$ 中，$P$ 为左侧面 $ADD_1A_1$ 上一点，已知点 $P$ 到 $A_1D_1$ 的距离为 $3$，$P$ 到 $AA_1$ 的距离为 $2$，则过点 $P$ 且与 $A_1C$ 平行的直线交正方体于 $P$，$Q$ 两点，则 $Q$ 点所在的平面是
![第2讲  空间中的平行关系 · 图 307](images/fig-307.svg)

**A.** $ABCD$

**B.** $BB_1C_1C$

**C.** $CC_1D_1D$

**D.** $AA_1B_1B$

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** A

如图，设直线 $A_1P$ 与线段 $AD$ 交于点 $E$，连接 $CE$
![第2讲  空间中的平行关系 · 图 308](images/fig-308.svg)
可知过点 $P$ 且与 $A_1C$ 平行的直线在平面 $A_1EC$ 内，可知平面 $A_1EC$ 与平面 $ABCD$ 相交于直线 $CE$，点 $Q$ 在直线 $CE$ 上，也在平面 $ABCD$ 内

故选：A．

`````

### 直线与平面平行

`````{admonition} 例题 49 · ★★★☆☆
:class: note

如图，在各棱长均为 $a$ 的正三棱柱 $ABC-A_1B_1C_1$ 中，$M$，$N$ 分别为线段 $A_1B$，$B_1C$ 上的动点，且 $MN\parallel$ 平面 $ACC_1A_1$，则这样的 $MN$ 有
![第2讲  空间中的平行关系 · 图 309](images/fig-309.svg)

**A.** $1$ 条

**B.** $2$ 条

**C.** $3$ 条

**D.** 无数条

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** D

由题意得 $A_1B=CB_1=\sqrt{2}a$，在 $BA_1$，$CB_1$ 上分别取 $M$，$N$ 使 $BM=CN$，过 $M$，$N$ 分别作 $MM_1\perp AB$，$NN_1\perp BC$，垂足分别为 $M_1$，$N_1$
![第2讲  空间中的平行关系 · 图 310](images/fig-310.svg)
则 $MM_1\parallel AA_1$，$NN_1\parallel BB_1$

故 $MM_1\parallel NN_1$，$\dfrac{BM}{BA_1}=\dfrac{MM_1}{AA_1}$，$\dfrac{CN}{B_1C}=\dfrac{NN_1}{BB_1}$

$$
\because \dfrac{BM}{BA_1}=\dfrac{CN}{B_1C}
$$

$$
\therefore \dfrac{MM_1}{AA_1}=\dfrac{NN_1}{BB_1}
$$

又 $\because AA_1=BB_1$

$\therefore MM_1=NN_1$，$MM_1\parallel NN_1$

$\therefore$ 四边形 $MNN_1M_1$ 是平行四边形

$$
\therefore MN\parallel M_1N_1
$$

可得 $M_1N_1\parallel$ 平面 $ACC_1A_1$

又 $\because MM_1\parallel$ 平面 $ACC_1A_1$，$M_1N_1\cap MM_1=M_1$

$\therefore$ 平面 $MM_1N_1N\parallel$ 平面 $ACC_1A_1$，由于 $MN\subset$ 平面 $MM_1N_1N$

所以 $MN\parallel$ 平面 $ACC_1A_1$，点 $M$，$N$ 是符合 $BM=CN$ 的动点，从而满足条件的 $MN$ 有无数条

故选：D．

`````

### 平面与平面平行

`````{admonition} 例题 50 · ★★★☆☆
:class: note

如图是正方体的平面展开图，在这个正方体中．
![第2讲  空间中的平行关系 · 图 311](images/fig-311.svg)

①  $BM\parallel$ 平面 $DE$

②  $CN\parallel$ 平面 $AF$

③  平面 $BDM\parallel$ 平面 $AFN$

④  平面 $BDE\parallel$ 平面 $NCF$

其中正确命题的序号是

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** ①②③④

把正方体的平面展开图还原成正方体 $ABCD-EFMN$
![第2讲  空间中的平行关系 · 图 312](images/fig-312.svg)
①$\because BM\parallel AN$，$BM\not\subset$ 平面 $DE$，$AN\subset$ 平面 $DE$

$\therefore BM\parallel$ 平面 $DE$，故正确

②$\because CN\parallel BE$，$CN\not\subset$ 平面 $AF$，$BE\subset$ 平面 $AF$

$\therefore CN\parallel$ 平面 $AF$，故正确

③$\because BD\parallel FN$，$BM\parallel AN$，$BD\cap BM=B$，$BD$，$BM\subset$ 平面 $BDM$

$FN\cap AN=N$，$FN$，$AN\subset$ 平面 $AFN$

$\therefore$ 平面 $BDM\parallel$ 平面 $AFN$，故正确

④$\because BD\parallel FN$，$BE\parallel CN$，$BD\cap BE=B$，$BD$，$BE\subset$ 平面 $BDE$

$FN\cap CN=N$，$FN$，$CN\subset$ 平面 $NCF$

$\therefore$ 平面 $BDE\parallel$ 平面 $NCF$，故正确

故答案为：①②③④．

`````

`````{admonition} 例题 51 · ★★★☆☆
:class: note

已知 $E$，$F$，$H$，$G$ 分别是四面体 $ABCD$ 棱 $AB$，$BC$，$CD$，$DA$ 上的点，且 $AE=EB$，$BF=FC$，$CH=2HD$，$AG=2GD$，则下列说法错误的是

**A.** $AC\parallel$ 平面 $EFH$

**B.** $BD\parallel$ 平面 $EFG$

**C.** 直线 $EG$，$FH$，$BD$ 相交于同一点

**D.** $FE\parallel GH$

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** B

**A.** $EA=EB$，$BF=FC$，$CH=2HD$，$AG=2GD$，可得到 $GH\parallel AC$，$EF\parallel AC$，故得到 $AC\parallel$ 平面 $EFH$，选项正确

**B.** 因为 $BD$ 和 $FH$ 不平行，而且两条直线在同一平面内，故得到两直线延长后相交，又 $BD\not\subset$ 平面 $EFG$，可得到 $BD$ 与平面 $EFG$ 是相交关系，选项不正确

**C.** 由A选项，结合平行线的传递性得到 $GH\parallel EF$，则 $EFGH$ 四点共面，且为等腰梯形，延长 $EH$ 和 $FH$ 相交于点 $M$ 则点 $M$ 在 $FH$ 的延长线上，故在平面 $BDC$ 内，同理 $M$ 点也在平面 $ABD$ 内，故 $M$ 应该在两个平面的交线上，即直线 $BD$ 的延长线上，故得证，选项正确

**D.** $EA=EB$，$BF=FC$，$CH=2HD$，$AG=2GD$，可得到 $GH\parallel AC$，$EF\parallel AC$，由平行线的传递性得到 $FE\parallel GH$，选项正确

故选：B．

`````

`````{admonition} 例题 52 · ★★★☆☆
:class: note

如图，在正方体 $ABCD-A_1B_1C_1D_1$ 中，$O$ 为底面 $ABCD$ 的中心，$P$ 是 $DD_1$ 的中点，设 $Q$ 是 $CC_1$ 上的点，当点 $Q$ 在$\bigl(\qquad\bigr)$位置时，平面 $D_1BQ\parallel$ 平面 $PAO$．
![第2讲  空间中的平行关系 · 图 313](images/fig-313.svg)

**A.** $Q$ 与 $C$ 重合

**B.** $Q$ 与 $C_1$ 重合

**C.** $Q$ 为 $CC_1$ 的三等分点

**D.** $Q$ 为 $CC_1$ 的中点

`````

`````{admonition} 解答
:class: tip dropdown

**答案：** D

在正方体 $ABCD-A_1B_1C_1D_1$

$\because O$ 为底面 $ABCD$ 的中心，$P$ 是 $DD_1$ 的中点

$$
\therefore PO\parallel BD_1
$$

设 $Q$ 是 $CC_1$ 上的点，当点 $Q$ 在 $CC_1$ 的中点位置时

$$
PQ\parallel AB
$$

$\therefore$ 四边形 $ABQP$ 是平行四边形

$$
\therefore AP\parallel BQ
$$

$\because AP\cap PO=P$，$BQ\cap BD_1=B$，$AP$，$PO\subset$ 平面 $APO$，$BQ$，$BD_1\subset$ 平面 $BQD_1$

$\therefore$ 平面 $D_1BQ\parallel$ 平面 $PAO$

故选：D．

`````
