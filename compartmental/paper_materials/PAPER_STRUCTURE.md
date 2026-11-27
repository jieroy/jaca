# 论文结构与论证材料

以下是数学与计算验证论文的组织建议，不是目标期刊强制格式。建议正文约6,000–8,000英文词，按最终定理与篇幅调整；不要用字数替代论证。

## 题目、摘要与关键词

工作题目见README。避免把标题写成一般房室模型的完整分类。

可修改英文摘要草案（只有证明与最终查新完成后才用于投稿）：

> We study parameter reconstruction for leak-free linear compartmental models whose graph is a bidirected path with an additional directed edge from compartment 1 to compartment 3. A known input is applied to compartment 1, and the amounts in compartments 1 and 2 are observed from a known zero initial state. We reduce reconstruction to a univariate candidate equation of degree n−2 followed by tridiagonal tail inversion. On a nonempty maximal-degree observation region, the parameter fiber within the nonzero complex parameter domain has cardinality at most n−2. For four compartments, an explicit rational involution yields two generic parameter branches, and both branches can be strictly positive. Exact rational checks on twelve instances with three to eight compartments verify the reconstruction identities and recovery of the generating branch. A separate full-matrix coefficient-ideal calculation confirms the two-solution fiber of a four-compartment example. These results distinguish finite algebraic ambiguity from unique recovery; the exact generic degree for larger models remains unresolved.

该摘要不宣称首次、性能提升、一般n上界必达或临床有效。内部证明仍待外部审核，摘要中的理论句应在定稿时再次核实。

建议关键词：linear compartmental model; structural identifiability; parameter reconstruction; identifiability degree; rational involution; inverse problem。

## 第1节 引言（约800–1,000词）

1. 从测量不足造成参数不唯一的问题进入，解释为什么结构可辨识性先于拟合。
2. 指出局部满秩只能给有限性，不能告诉研究者有几个等价参数组。
3. 说明研究特定旁路链和两个相邻输出的理由：结构简单，却同时有守恒、尾部反演与有限二义性。
4. 三项贡献限定为：显式一元约束与纤维上界；四房室对合及准确次数；可复现精确证书。
5. 说明文章范围及章节安排。

不要宣称模型代表某个具体疾病。没有必要把此前布尔网络研究写入引言。

## 第2节 相关工作（约700–1,000词）

按“图结构局部判定→全局辨识与次数→三对角反演→本文差异”组织，不按作者流水罗列。

引用重点：2019保可辨识操作、2022路径/环框架、2023树模型、近期链/环与星形参数分类、经典1979研究及2011三对角工作。对未读全文的两篇经典文献，只能陈述元数据和摘要确认的范围；投稿前补全文。

本文差异应写成具体假设和公式差异。不能说“过去仅研究单输出”，因为已有多输出工作。不能说“过去只研究局部辨识”，因为次数和全局研究早已存在。

## 第3节 模型与问题定义（约700词）

放图1，定义A、输入、两个输出、参数域、零初值、R与纤维；明确复域计数与正参数筛选。给n=4矩阵作为例子。解释物质量/浓度的区别及输出校准假设。

## 第4节 一元约束与有限重建（约1,200–1,600词）

按MODEL_METHOD_AND_PROOF.md第6部分的引理链展开。先恢复入口，再尾部消元和守恒因子，最后计数整个参数域内的纤维。主定理后给n=3推论。

重要逻辑：P、Q无约分开集非空，是一般结论的入口；其他等价参数不能在计数时被无理由删除。详细递推放附录时，正文仍须说明为什么每个c只有一个尾部。

## 第5节 四房室二义性（约700–1,000词）

给出有理对合与次数2推论；放表3和图2。用符号恒等式支持一般命题，用完整矩阵Gröbner基支持所选实例。说明两个正分支不意味着每组正参数都有两解。

图3正性切片可放此节或补充材料。它是公式的确定性说明，不是正解发生概率统计。

## 第6节 实现与精确计算验证（约700–1,000词）

给伪代码、精确运算域、固定种子和软件版本，放表2。说明12例验证真实分支；n≤4枚举全部候选；n≥5未进行一般代数扩域枚举。补充图S1直观标明覆盖范围。

同一SymPy中的另一种Gröbner计算路径不等于外部成熟软件交叉验证。当前不放运行时间对比图，因为没有与同任务完整解集基线进行公平实验。

可用结果段落：

> All twelve generating parameter vectors were recovered exactly, and the factorization identity was verified over the rationals in every instance. Complete candidate enumeration was performed only for the three- and four-compartment cases. The larger cases therefore validate the generating branch and the identity, rather than the full algebraic fiber.

## 第7节 讨论与限制（约500–800词）

讨论有限歧义的来源、为什么增加一个输出仍可能不唯一，以及经典尾部反演在构造中的角色。明确限制：固定拓扑、无泄漏、指定输出、零初值、精确数据；一般n准确次数未知；无噪声估计研究；查新与外部审核未完。

正性筛选可能减少复数候选，实际数值估计还需要噪声、采样、条件数等研究，但这些不属于本文已经完成的贡献。

## 第8节 结论（约150–250词）

只重述已证明的具体模型结果与已验证范围。未来工作可提一般次数、其他输出位置、泄漏、噪声，但不要把它们写成已完成扩展。

## 附录与补充材料

- 附录A：连续子式递推、互素性、开集非空和尾部唯一性证明。
- 附录B：四房室变换恒等式与特化Gröbner基。
- 附录C：全部12例参数、低维候选与复现环境。
- 可选附录D：44个带泄漏配置与已有定理提升关系；若冲淡主线，可不纳入稿件。

## 主张—证据核对

| 句子 | 必须引用的内部证据 | 不能替代它的材料 |
|---|---|---|
| 至多n−2个候选 | 修订证明的完整引理链 | 候选多项式次数图、有限随机样本 |
| 四房室一般次数2 | 符号对合、非空开集及上界2 | 单一数值点两解 |
| 所给参数对严格正且等价 | 精确分数、完整传递恒等式、特化消元 | 仅曲线肉眼重合 |
| 实现恢复所有12个生成参数 | reconstruction.json逐例记录 | 论文中的一句笼统陈述 |
| 新颖性得到确认 | 近邻定理和经典全文对照 | 关键词未命中或更换模型名称 |
