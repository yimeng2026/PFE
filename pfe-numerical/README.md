# PFE Numerical · 开放扩散参考项目

本目录新增 `open_diffusion.py`，作为边界组合与结构翻译的最小数学参考实现。

## 范围

- 两层串联导热：有效热阻、热流、界面温度及显式界面热阻；
- 相同材料细分前后的响应不变性；
- 单位区间零边界 \(-u''=f\) 的位置空间／正弦谱对照；
- 相同边界响应不能唯一识别内部排列的反例。

它是数学模型与数值工程示例，不是新物理理论、材料发现或实验验证。输出固定 `evidenceUpgrade=false`。

## 复核

在 PFE 仓库根目录运行：

```bash
python pfe-numerical/tests/test_open_diffusion.py
python pfe-numerical/run_open_diffusion.py
```

第二条命令会重新执行测试，并在成功后生成 `pfe-numerical/certificates/open-diffusion.json`，记录实际测试数、退出码、输入对应的输出和源码哈希。

设计边界见 `docs/superpowers/specs/2026-11-15-open-diffusion-design.md`。开发过程中曾缺少输出侧正弦基归一化因子，已由已知解析解测试检出并修正；不能用放宽误差阈值替代修正。
