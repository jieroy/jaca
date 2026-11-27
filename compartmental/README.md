# 房室模型参数可辨识性预研

```powershell
python -m pip install --target .deps -r compartmental/requirements.txt
python compartmental/screen.py
```

从项目根目录运行，脚本自动使用根目录.deps。无需临床数据或额外患者信息。

本轮为双向链加单向旁路1→3、已知单泄漏位置、入口1的线性房室模型；n=3、4，枚举全部包含观测1的输出集合，共44个配置。四个控制例用于区分全局、局部与连续不可辨识。

已有定理覆盖核查：

```powershell
python compartmental/coverage_check.py
```

5个无泄漏双输出种子通过精确证书核验，可用已知加泄漏/加输出定理推出37个正例；查新与研究选择见THEOREM_COVERAGE.md。当前优先一般n、无泄漏、输出{1,2}的局部命题，暂缓全局纤维计数。

有限重建与四房室符号分支验证：

```powershell
python compartmental/reconstruct.py
python compartmental/symbolic_four.py
```

推导见FINITE_FIBER_DRAFT.md，结果见results/RECONSTRUCTION_REPORT.md。当前一般n结果仍为待审核证明草稿，创新性尚未确认。

内部证明修订见PROOF_AUDIT.md，近邻文献逐项覆盖核查见NOVELTY_AUDIT.md。独立计算路径的四房室实例消元：

```powershell
python compartmental/audit_proof.py
```

该脚本直接比较完整矩阵系数，不代替一般证明或外部软件复核。

论文写作材料：paper_materials/README_写作入口.md。包含数据、四组图、LaTeX表格、模型与证明逻辑、全文结构、图注及复现清单。生成与打包：

```powershell
python compartmental/build_paper_materials.py
python compartmental/package_paper_materials.py
```

结果：results/screen.json包含完整符号系数映射、参数点、最小性检查与非零整数子式证书；results/REPORT.md给出结论与限制。MODEL_SPEC.md明确假设，RESEARCH_NOTES.md记录查新层级，RESEARCH_PLAN.md列出后续门槛。
