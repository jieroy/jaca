# 模型、实现逻辑与证明组织

## 1. 唯一主模型

图为1↔2↔…↔n加1→3。无泄漏，单输入位于1，观测y1=x1、y2=x2。状态为校准物质量，x(0)=0，输入已知且足够丰富。所有转移率为正；代数纤维分析在非零复参数域进行，正解另行筛选。

记a=1→2，b=2→1，e=1→3，c=2→3，d=3→2；i≥3时p_i=i→i+1、q_(i+1)=i+1→i。共有5+2(n−3)=2n−1个参数。代码使用源优先下标k_src_dst，矩阵则A[dst,src]=k_src_dst，不能与文献的目标优先下标混淆。

系统为

\[
\dot x=A(\theta)x+e_1u,\qquad y=(x_1,x_2)^T.
\]

n=4时记p=p3、q=q4，有

\[
A=\begin{pmatrix}
-(a+e)&b&0&0\\
a&-(b+c)&d&0\\
e&c&-(d+p)&q\\
0&0&p&-q
\end{pmatrix}.
\]

列和为零，因而\(\sum_i x_i(t)=\int_0^t u(\tau)d\tau\)。图2使用u=1，因此总量应为t，作为数值示意的额外一致性检查。任意单位只用于受控数学例子，未作生理校准。

## 2. 明确辨识对象

传递函数为\(G_j=e_j^T(sI-A)^{-1}e_1\)。纤维指产生相同(G1,G2)的参数组集合。泛型有限纤维支持局部可辨识；泛型单点支持全局唯一；有限多点不等于唯一。

精确次数计复参数不同解，不计重数。正参数解数可能随实参数区域变化。研究已知零初值的传递函数实验；不能不加论证地声称结论适用于已知任意非零初值、未知增益或未知输入。

## 3. 从观测到一元候选方程

设S=a+e，m=n−2。入口平衡为

\[
(s+S)G_1-bG_2=1.
\]

因此

\[
S=\lim_{s\to\infty}(G_1^{-1}-s),\quad
a=\lim_{s\to\infty}s^2G_2,\quad
b=\frac{(s+S)G_1-1}{G_2},\quad e=S-a.
\]

尾部节点3,…,n的入口预解式记W=N/D，D、N分别首一且次数为m、m−1。D保留节点3流向2的损失d。消元得到

\[
R=G_2/G_1=P/Q,\quad P=aD+deN,\quad Q=(s+b+c)D-dcN.
\]

P、Q必须从约分后的R中规范化，令Q首一。在一般区域degQ=m+1、degP=m、P首项a。不能默认未约分的特征多项式系数都是观测唯一决定的信息。

闭合尾部移除损失d，得到

\[
D-dN=sK,\qquad
U(s)=\frac{SQ-(s+b)P}{s}=[es+eb+Sc]K(s).
\]

U为m次多项式。因此真实c必须来自其根z：

\[
c=-\frac{e(z+b)}{S}.
\]

## 4. 每个候选的恢复与验证

给定c，有

\[
D=\frac{eQ+cP}{es+eb+Sc},\quad J=P-aD=deN.
\]

检查整除、D首一与次数、degJ=m−1；以J的最高次系数除e得到d，再恢复N。对D/N执行经典三对角连分式反演，得到对角损失alpha_i和相邻乘积beta_i=p_i q_(i+1)。从d开始逐个拆分：

\[
p_3=\alpha_3-d,\quad q_4=\beta_3/p_3,\quad
p_4=\alpha_4-q_4,\ldots
\]

末端检查alpha_n=q_n，所有图边速率须非零；若关注正参数，增加严格正性检查。最终比较完整G1、G2，而非仅比较R。

## 5. 适合写进论文的伪代码

```text
Input: exact G1,G2; number n; known topology and calibrated zero-state setup
Output: all nonzero parameter candidates in the maximal-degree observation region
1  Recover S,a,b,e; check that b is constant and a,e,S are nonzero.
2  Reduce R=G2/G1 and normalize P/Q with Q monic.
3  If degrees are not (n-2,n-1), report outside the theorem's region.
4  Form U=[S Q-(s+b)P]/s and verify exact divisibility by s.
5  For each distinct algebraic root z of U:
6      Set c=-e(z+b)/S; recover D,J,d,N with exact polynomial division.
7      Reject invalid degrees, leading coefficients or zero required rates.
8      Recover alpha,beta by polynomial Euclidean recursion.
9      Split beta into directed rates using d and the path boundary condition.
10     Verify closure, topology and equality of both complete transfers.
11     Return the candidate; optionally flag strict positivity separately.
```

这是一般算法描述。当前代码对n≥5只检查已知真实c的恢复，没有实现所有代数扩域根的通用枚举，必须在实现章节说明该差异。

## 6. 正式证明的引理链

1. 入口唯一恢复引理。
2. 不可约三对角尾部的连续子式递推、D与N互素引理。
3. P、Q无约分的非空开集引理：固定其余正参数并改变b，避开P的有限根即可。
4. 守恒因子与U因子分解引理。
5. 同观测下所有其他非零参数组也有相同P、Q：否则约分后分母次数降低，与最大次数观测矛盾。
6. 每个c的唯一尾部恢复引理。
7. 主定理：至多m个c，每个至多一个参数组，故整个非零参数域纤维至多m。

完整修订在../PROOF_AUDIT.md。不要用“样本均通过”替代第3、5项。

## 7. 四房室命题

\[
c'=\frac{e(p+q-b)}S,\quad d'=d+\frac a e(c'-c),\quad
q'=\frac{dq}{d'},\quad p'=b+\frac{cS}e-q'.
\]

a、b、e不变。证明顺序：验证P'=P、Q'=Q；证明两因子交换且变换为对合；用一个非退化实例说明它并非恒等；结合上界2得到一般次数2。

若原参数全正且变换分母非零，第二分支严格为正当且仅当

\[
p+q-b>0,\quad d'>0,\quad (b+cS/e)d'>dq.
\]

这是对显式公式的直接正性整理，尚未单独查新；图3仅说明该条件在固定参数切片上的分布。另须c'≠c才构成不同参数组。异常约分、重合、零分母及边界不应与一般次数混用。

## 8. 代码如何对应数学

| 文件/函数 | 数学任务 | 证据输出 |
|---|---|---|
| screen.py / model、inspect | 系数映射、最小性、精确Jacobian子式 | screen.json |
| coverage_check.py | 五个无泄漏种子及已知提升链 | theorem_coverage.json |
| reconstruct.py / recover_entrance | 入口恢复 | reconstruction.json |
| reconstruct.py / ratio_data | 规范化R与U | 同上 |
| reconstruct.py / recover_tail | 固定c的尾部重建 | 同上 |
| symbolic_four.py | 四房室一般符号恒等式 | symbolic_four.json |
| audit_proof.py | 完整矩阵系数理想的特化消元 | proof_audit.json |
| build_paper_materials.py | 数据导出、说明图和来源校验值 | 本材料包 |

## 9. 成本与终止

有限根和有限多项式除法保证终止。根已给定时，朴素每分支重建O(m²)代数域运算，至多m分支时O(m³)；该估计不含有理函数规范化、代数根求取、扩域与位长度成本。没有总位复杂度、速度优势、内存优势或大规模完整求解能力的实验结论。
