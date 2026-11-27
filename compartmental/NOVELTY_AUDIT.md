# 多输出反演与辨识次数：覆盖核查

检索与核查日期：2026-10-27。对象：无泄漏双向链加单向1→3，输入1，输出{1,2}，已知零初值与校准输出。目标是判断特定构造是否被已知结论直接覆盖，不以标题相同与否判断创新。

## 本轮判断

**尚未找到直接给出该双输出旁路链的至多n−2纤维上界及四房室具体对合的已核查定理，但不能宣布创新性已经确认。** 基础方法与若干子结论是已知内容。1979年经典论文尚未取得全文，2011年三对角论文仅核对了出版摘要；这两处不能标为已排除覆盖。

最适合继续核查的贡献是：指定模型族的显式候选方程与完整纤维上界、四房室准确复数次数及非平凡有理对合。12例精确计算是验证材料，不是该贡献本身。

## 逐项证据

| 来源 | 实际阅读层级与定位 | 覆盖判断 |
|---|---|---|
| [Gross–Meshkat–Shiu, The singular locus](https://arxiv.org/html/1709.10013)，§6、Proposition 6.2、Theorem 6.3 | 正文相关结论与证明 | 辨识次数概念及纯链、星、单向环的次数已有研究。其图族不等于本旁路链，未直接给本上界；“无图自同构却有参数二义性”也不是新的普遍现象，文中已指出环模型可有此情况。 |
| [Ahmed等, Directed-Cycle and Catenary models](https://epubs.siam.org/eprint/IXIEMIECP3TISXXACWXU/full)，§5、Theorem 5.1 | 正文定义及链式主定理 | 链式部分给纯双向路径的系数公式；单向环部分有多输入输出结果。旁路破坏纯路径结构，整个图也不是单向环。没有依据直接套用来获得本次数。 |
| [Bortner–Meshkat, Identifiable Paths and Cycles](https://arxiv.org/html/2010.07203)，Theorem 3.19、3.22、Corollary 4.3 | 正文逐假设检查 | 有多输出内容，不能当成只研究SISO。减泄漏结论要求剩余泄漏集包含输入输出并集；这里为空集，故不直接匹配。相关充分图条件见THEOREM_COVERAGE.md。 |
| [Gerberding–Obatake–Shiu, Moving Inputs, Outputs, and Leaks](https://arxiv.org/html/1910.13549)，Theorem 3.14、3.19 | 正文图定义与定理 | Fin/Wing及单向环加特定边的局部结果不是任意加边定理。其根节点输入输出和新增边结构不匹配本双输出族；也不提供本纤维次数。 |
| [Clemens等, Mammillary models](https://arxiv.org/html/2506.21889)，Definition 2.2、Lemma 2.27 | 正文定义与引理 | 单输入单输出星图的参数分类不覆盖本图。一般“输入直达输出的边全局可辨识”已知，因此本构造中a的恢复不应列作主要创新。作者版本编号可能随版本改变，以所链正文为准。 |
| [Huneke–Keen, On the Identifiability of Linear Compartmental Model Parameters](https://artsci.tamu.edu/mathematics/_files/_docs/reu/results/2025/huneke-keen-report.pdf)，2025-07-17，§5、Proposition 5.9与Remark 5.5 | 作者研究报告相关正文 | 多输入输出单向环次数有直接先例，但图族不同。特别注意Remark 5.5承认部分所谓次数只是上界、锐性未证；引用时不能把它们全部写为已证准确次数。此报告不是本轮确认的期刊正式论文。 |
| [Gogishvili数据库论文](https://arxiv.org/html/2406.16132)及[公开results目录](https://github.com/Natali124/LinearCompartmentModels/tree/main/results) | 正文§3及目录文件名 | 论文允许按模型查询，但本次可见公开结果文件均为o1，n≤4、输入数量0至2。不能推断双输出模型已收录；没有完成本配置数据库查询，也不能把数据库当作已核验的外部结果。数据库覆盖范围与具体条目命中是两件事。 |
| [Cantó–Coll–Sánchez, Tridiagonal matrices](https://www.aimsciences.org/article/doi/10.3934/proc.2011.2011.250)，2011 | 仅出版摘要，未取得全文定理 | 摘要对象为对称三对角系统，本完整矩阵带旁路且不对称，不能直接把其全局唯一结论套用。尾部经对角相似可联系Jacobi反演，但完整构造是否为其扩展或推论尚未排除。 |
| [Cobelli–Lepschy–Romanin Jacur, Constrained compartmental systems](https://research.unipd.it/handle/11577/2509174)，1979，DOI 10.1016/0025-5564(79)90036-1 | 作者机构库摘要；页面无全文文件 | 已研究闭合/近闭合链、星、径向及树型模型并计数解，也涉及附接结构。缺全文，无法排除经过变量变换后的覆盖；这是明确的查新缺口。 |
| [Borgqvist等, Parameter symmetries](https://arxiv.org/html/2410.03757) | 正文结构及方法定位 | 用保持输出的参数变换讨论全局辨识属于已有框架。特定有理对合可能是模型结果，但“寻找参数对称性”本身不是新思想。 |

辅助背景：[Meshkat–Shiu近期进展综述](https://arxiv.org/html/2507.04496)，Tables 2–5及Questions 5.2–5.3，用于定位上述原始研究，不能作为“本问题一定开放”的证据。该综述仍提出多输入输出图分类与次数预测问题，但宽泛开放问题并不保证特例未被解决。

## 贡献拆分

| 拟写内容 | 本轮定位 |
|---|---|
| 传递函数、系数映射、满秩检验、有限根给局部辨识 | 标准基础与工具，必须引用 |
| 输入直达输出的速率a恢复 | 已有一般结论；可作为本证明的入口步骤 |
| 连分式恢复三对角尾部 | 经典反演步骤，不宣称新算法 |
| 参数二义性不来自图自同构 | 本模型已核验，但这种现象本身已知 |
| U=[SQ−(s+b)P]/s及其线性因子选择 | 潜在模型专属构造，未找到直接匹配，仍待经典全文排查 |
| 整个非零参数域内的纤维上界n−2 | 潜在主命题；内部论证修订见PROOF_AUDIT.md |
| 四房室一般复数次数2与具体对合 | 潜在配套命题，已有符号及特化消元核验，仍不能宣称首次 |
| 一般n准确次数等于n−2 | 当前没有证明，不得写进结果或摘要 |
| 正解数总为n−2或总为2 | 当前没有此结论；正域与复域须分开 |

## 检索记录及边界

组合检索使用linear compartmental / multiple outputs / multi-output / identifiability degree / tridiagonal / inverse / continued fraction / bypass / shortcut / chord，并从近期综述追踪原始论文；旁路关键词检索大量返回临床bypass噪声，未命中不是创新证据。

本轮完成的是针对近邻原始文献的覆盖审核，不是所有数据库、书籍、学位论文与未发表稿的穷尽检索。1979与2011全文是剩余的具体文献缺口。一般全局辨识软件交叉验证仍未完成；audit_proof.py为另一种计算路径，并非另一套成熟软件的结论。

## 投稿决策

允许开始写研究稿，贡献表述以可证明的具体公式与命题为核心。暂不建议标注“首个”“首次”“已确认全新算法”，也不能仅凭本轮未发现覆盖而宣布满足JACA创新门槛。优先补齐两篇经典全文的对照及一次外部数学审核；无需为了查新继续堆随机大规模实验。
