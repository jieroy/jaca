# 论文图表清单、图注与数据字典

## 主文图

### 图1：模型结构（figures/fig01_model_n4）

用途：在模型定义中解释方向、速率、输入与两个观测。画的是n=4实例；一般n由节点3之后延长双向尾部得到。

英文图注：

> Four-compartment member of the bypass-chain family. Bidirectional nearest-neighbor transfers are supplemented by the directed bypass 1→3. A known input enters compartment 1, while the calibrated amounts in compartments 1 and 2 are observed. All compartments are leak-free and the initial state is zero. The general family extends the bidirectional tail beyond compartment 3.

这是一张按模型邻接关系程序绘制的结构图，不是数据拟合结果。输出连接线表示测量，不表示流出或泄漏。

### 图2：相同输出与不同隐状态（figures/fig02_equal_outputs_hidden_states）

用途：展示表3两组正参数虽然不同，却无法从两个输出区分。上排为观测x1、x2；下排为未观测x3、x4。

数据：data/fig02_step_response.csv。u(t)=1，x(0)=0，t∈[0,1]，401个等距点；单位均为任意单位。通过NumPy特征分解对线性系统计算阶跃响应。完整传递函数相等另由有理符号计算核验。

英文图注：

> Unit-step responses for the two strictly positive parameter vectors in Table 3, with zero initial state. The observed states x1 and x2 coincide, whereas the unobserved states x3 and x4 differ. Curves are numerical illustrations in arbitrary units; exact equality of both transfer functions is established separately by symbolic identities and the coefficient-ideal certificate.

不要把机器精度数值差写成结构相等的证明。不得将图称为患者或真实药代数据。

### 图3：第二分支正性切片（figures/fig03_positive_branch_slice，可选）

用途：说明复数二义性与正参数二义性有区别。固定a=5,e=19,c=14,d=13,q=18，改变b、p，代入显式四房室变换。绿色表示变换后的四个速率均严格为正，灰色表示至少一项非正或变换未定义。虚线为c'=c，即两分支重合，不应计作不同解。

数据：data/fig03_positive_branch_slice.csv。b、p各157个等距点，均在[1,40]，共24,649点。这是确定性公式切片，不是新增随机样本、正解发生率或模型总体分布统计；未据此统计一般纤维次数。

英文图注：

> Positivity of the transformed four-compartment branch on a deterministic parameter slice. The fixed rates are a=5, e=19, c=14, d=13 and q=18. Green indicates strict positivity of all transformed rates; gray indicates a nonpositive or undefined transformed branch. The dotted line marks coincident branches, and the orange point is the exact example in Table 3. The plot illustrates the transformation and does not estimate a probability or classify exceptional observation fibers.

### 补充图S1：验证覆盖（figures/figS01_validation_coverage）

用途：避免读者误以为n≥5已经枚举所有参数解。

英文图注：

> Coverage of the exact computational checks. All twelve instances passed generating-branch reconstruction and the factorization identity. Complete candidate enumeration was performed for n=3 and n=4 only. Gray cells denote computations not performed, rather than failed tests.

## 主表与补充表

### 表1：模型与假设

| 项目 | 主文设定 |
|---|---|
| 图 | 1↔2↔…↔n，加1→3 |
| 未知转移率 | 2n−1个，全部非零；生物解释时取正 |
| 泄漏 | 无 |
| 输入 | 已知u，位于1 |
| 输出 | 校准的x1、x2 |
| 初始条件 | 已知零 |
| 主结论域 | S≠0且约分R分母次数为n−1的一般观测区域 |
| 数据来源 | 受控构造的精确参数实例，无患者数据 |

此表可直接从本节转为论文表格；不要沿用旧MODEL_SPEC中的单泄漏设定作为主文设定。

### 表2：精确验证（data/table02_exact_validation.csv，tables/table02_validation.tex）

| n | 实例数 | 真实分支精确恢复 | 因子恒等式 | 全部候选枚举 |
|---|---:|---:|---:|---|
| 3 | 2 | 2/2 | 2/2 | 已完成 |
| 4 | 2 | 2/2 | 2/2 | 已完成 |
| 5 | 2 | 2/2 | 2/2 | 未执行 |
| 6 | 2 | 2/2 | 2/2 | 未执行 |
| 7 | 2 | 2/2 | 2/2 | 未执行 |
| 8 | 2 | 2/2 | 2/2 | 未执行 |

英文表注：

> Exact checks on two deterministic seeded instances at each size. Recovery refers to the generating branch, not to complete enumeration when n≥5. The polynomial degree is an algebraic candidate bound and should not be interpreted as a measured fiber cardinality.

### 表3：两组正参数（data/table03_positive_parameter_pair.csv）

| 参数 | 原参数 | 等价参数 |
|---|---:|---:|
| a | 5 | 5 |
| b | 11 | 11 |
| e | 19 | 19 |
| c | 14 | 437/24 |
| d | 13 | 6433/456 |
| p | 16 | 1478609/122227 |
| q | 18 | 106704/6433 |

英文表注：

> Two distinct strictly positive parameter vectors with identical transfer functions for both observed compartments. Rates are given as exact rationals. Decimal columns in the accompanying CSV are for display only.

### 补充表S1：旧的44个单泄漏配置

来源data/tableS01_leaky_screening.csv与raw/screen.json。按规模汇总为n=3时12项（9局部正例、3不可辨识）；n=4时32项（28局部正例、4不可辨识）。这些配置与主文无泄漏模型不同，须明确区分。局部正例中许多可由已有保可辨识操作推出，不列作独立创新。

### 补充表S2：低维全部候选

来源data/tableS02_enumerated_candidates.csv，包含n=3、4、种子7和19各例。候选是否正与两个完整传递函数是否精确相等分别存储，不能只报告第二分支正的实例。

## CSV字段说明

| 文件/字段 | 含义 |
|---|---|
| case_id | n与种子组合，例如n4_seed7 |
| seed | reconstruct.py中预设种子7或19；实际随机初始化为seed+100n |
| exact_value、original_exact、alternative_exact | 精确整数或有理数字符串，作为原始值使用 |
| candidate_polynomial_degree | U次数；不是解集基数 |
| true_branch_recovered | 给定真实c后是否精确恢复所有尾部速率 |
| factor_identity_exact | U与独立闭合尾部特征多项式因子的恒等式是否成立 |
| complete_candidate_enumeration | 该实例是否执行全部候选根枚举 |
| enumerated_candidates、positive_candidates | 仅在执行枚举时有值；空白表示未执行，不能补0 |
| tail_json | 依次为(p3,q4),(p4,q5),…的精确值列表 |
| strictly_positive | 所有候选速率是否被精确判为正 |
| both_transfers_exact | 两个完整有理传递函数之差是否均为零 |
| rank_lower_bound、rank_upper_bound | 旧筛选数据的已证秩界，非浮点近似秩 |
| x*_original、x*_alternative | 任意单位阶跃响应的浮点采样值 |
| transformed_branch_positive | 图3切片上变换后速率的浮点正性标记，不是概率 |

## 格式与引用

正文优先PDF矢量图，编辑优先SVG，预览用PNG。图3网格栅格化嵌入矢量容器，文本和线条仍可缩放。LaTeX片段示例：

```latex
\begin{figure}[t]
  \centering
  \includegraphics[width=\linewidth]{figures/fig02_equal_outputs_hidden_states.pdf}
  \caption{Insert the caption supplied above.}
  \label{fig:equal-outputs}
\end{figure}
```

统一先在正文引用图表，再呈现图表；不要用同一张图同时声称精确证明和性能优势。
