# 选题与查新：房室模型可辨识性

2026-10-27。用户选择方案二后启动的新分支；此前布尔网络结果保留，不将其负结果挪作新课题证据。

| 最接近来源 | 本次阅读层级 | 已知覆盖与本项目关系 |
|---|---|---|
| [Identifiability of linear compartmental tree models](https://arxiv.org/html/2106.08487)，Theorem 5.2 | 作者正文相关定理与结尾部分 | 单输入单输出、双向树、泄漏配置已有分类；不能把普通链或星形的已知局部分类当新题 |
| [Identifiability of directed-cycle and catenary linear compartmental models](https://arxiv.org/html/2412.05283v2) | 作者正文与摘要定位相关类别 | 环与链的输入输出/泄漏问题已有较新进展；旧论文结尾提到的开放问题可能已解决，不照搬其空白 |
| [Identifiable Paths and Cycles in Linear Compartmental Models](https://pmc.ncbi.nlm.nih.gov/articles/PMC8934029/) | 本次检索定位摘要与正文片段，未完成整篇核查 | 涉及多输出、路径/环组合及图构造；当前旁路模型可能被更一般结果包含，是必须优先排查的先例 |
| [Linear Compartmental Models: Input-Output Equations and Operations That Preserve Identifiability](https://arxiv.org/abs/1808.00335) | 已定位作者摘要，正文待精读 | 添加输入、输出、边或泄漏的保可辨识操作可能覆盖候选机制 |
| [Identifiability of linear compartmental models: The singular locus](https://www.sciencedirect.com/science/article/pii/S0196885821001068) | 出版摘要 | 特殊参数集合与系数映射的代数几何已有研究，不将“研究奇异集合”本身视为新贡献 |

窄化候选问题：双向链加单向旁路1→3、单泄漏、输入与基础输出在1，增加一个输出后，局部/全局可辨识性与新增输出位置有何关系？

本轮n=3、4，任意泄漏位置、全部包含输出1的观测配置均已检查。所有只观测1的配置不可辨识，增加任意一个不同房室输出后均泛型局部可辨识，已有逐配置非零Jacobian子式证书。

**这只是已验证的小规模规律，不是一般n定理，也不是已确认的创新。** 下一步必须将该族逐项代入上述一般图构造定理，先判断局部结论是否已由既有结果推出；若已覆盖，则改查全局辨识次数、具体参数组合或例外集合，不能直接把“链加旁路”名称当作空白。

初步关键词包括linear compartmental model / catenary / directed cycle / multiple outputs / shortcut / bypass / chord。未搜索到相同标题不能作为未发表的依据。当前没有系统引用网络遍历或成熟软件交叉判定，因此不宣称全面查新完成。

后续更新：已从作者arXiv正文补齐相关定理假设核查，见THEOREM_COVERAGE.md。上述表格是启动时证据级别；当前2019加泄漏/加输出定理与2010.07203的相关定理均已读正文。已补5个无泄漏双输出种子，并确认此前37个局部正例可经已知提升得到。仍未完成任意n核心命题的新颖性确认。
