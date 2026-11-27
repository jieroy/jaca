# 复现、数据说明和投稿前必须补齐的内容

## 复现顺序

从包含compartmental目录的项目根目录运行。此机器的WindowsApps/python别名不可用，已使用下列实际Python路径：

```powershell
$researchPython = 'C:/Users/DLL/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $researchPython -m pip install --target .deps -r compartmental/requirements-paper.txt
& $researchPython compartmental/screen.py
& $researchPython compartmental/coverage_check.py
& $researchPython compartmental/reconstruct.py
& $researchPython compartmental/symbolic_four.py
& $researchPython compartmental/audit_proof.py
& $researchPython compartmental/build_paper_materials.py
```

其他机器可用实际python命令替换。发布压缩包含compartmental下的源文件与结果，不包含庞大的.deps目录；依赖需重新安装。requirements-paper.txt中版本由本次实际环境锁定，environment.json记录Python、系统与库版本。要素路径不依赖上述机器的绝对工作目录。

## 预期输出与判断

- screen.py：44个单泄漏配置、37个局部正例、7个系数数目障碍；四个控制例。
- coverage_check.py：5个无泄漏双输出种子及已知提升链。
- reconstruct.py：12个实例全通过，固定真实分支重建和因子恒等式；n≤4枚举全部候选。
- symbolic_four.py：符号对合、传递函数保持及正参数实例。
- audit_proof.py：四房室特化系数理想为零维，消去多项式(C−14)(24C−437)，两组正解；不是一般次数的单独证明。
- build_paper_materials.py：重新导出CSV、图与环境记录；图2观测曲线误差应小于1e−10，具体末位因数值库而异。

原始结果快照在raw/，源数据/代码SHA256在source_sha256.json。复现后比较精确数学结果；耗时和图像文件字节不要求跨平台一致。

## 数据生成规则

reconstruct.py对每个n=3,…,8使用种子7和19，随机数生成器初始化为seed+100n，顺序生成a,b,e,c,d和各对(p_i,q_(i+1))，每个速率从整数2,…,19中抽取。预设12例均报告，无论第二分支是否为正，不只挑选两正解案例。图2选用n4_seed7是因为它提供明确二义性实例，不用于估计二义性出现频率。

旧screen.py使用另一套采样规则与种子7、19、43，其参数点和证书全部保存在screen.json；不要把两类种子混为同一实验设计。

## 已完成的核验

- 有理数与多项式恒等式、生成参数精确恢复。
- 四房室一般符号变换；特化完整矩阵系数理想的另一计算路径。
- 图2两个完整传递函数精确相同、数值曲线一致、总量守恒。
- 图表生成后检查可读性、标签、图例和数据一致性。

## 尚未完成，必须在稿件中如实说明

- 1979经典受约束房室论文和2011三对角论文的全文覆盖核查。
- 外部数学专家对证明的独立审核。
- 另一套成熟辨识软件的交叉验证。另一SymPy算法不等于另一软件。
- n≥5的全部代数候选枚举及准确泛型次数。
- 完整求解任务下的公平性能基准；因此不主张速度或内存优势。
- 噪声、采样、参数估计条件数与实际可辨识性分析。

前两项直接关系投稿论证质量；其余可按最终论文范围作为限制或后续工作，不一定全部扩成新实验。

## 文稿必备的声明内容

数据来源：本研究使用受控生成的数学模型与精确参数，无患者、临床或湿实验数据。不能把这些实例标为公开生物数据集。

数据/代码可用性草稿：

> The exact parameter instances, coefficient certificates, symbolic verification scripts and figure-generation code accompany the manuscript as supplementary materials. All instances are controlled mathematical examples; no patient-level data were used.

投稿时用真实的公开仓库或补充材料位置替换，不虚构DOI、仓库URL或访问日期。

作者与贡献：需由真实作者填写姓名、单位、通讯方式、实际贡献、资金及利益冲突。不得由系统补造作者、基金号、伦理批号或外部审核者。

伦理：模型研究未使用人/动物数据是事实说明；是否需要具体伦理栏目及措辞应依实际机构与期刊要求确定，不能声称已获伦理审批。

AI使用：按作者真实使用情况及目标期刊当时要求披露工具辅助，作者须承担数学、代码、引文和最终稿责任。这里不提供已经核实的期刊合规结论。

## 投稿前核对

- [ ] 正文所有n、输出和泄漏条件与主定理一致。
- [ ] 有限上界没有写成一般n准确次数。
- [ ] 复数解、正解和不同解/重数分开定义。
- [ ] 一般定理由证明支撑，样本验证不冒充证明。
- [ ] 四房室实例给精确分数和两个完整传递函数的证据。
- [ ] 图3不被写成正解频率或一般纤维分类。
- [ ] n≥5未枚举全部候选的限制清楚。
- [ ] 相关工作不把已知思想、低维复现或经典反演步骤作为新贡献。
- [ ] 经典全文覆盖缺口与最终创新性判断已经解决或缩减主张。
- [ ] 实际作者审核全部证明、图表、代码、引用与声明。
- [ ] 根据投稿当日官方作者指南检查格式、篇幅和披露要求。
