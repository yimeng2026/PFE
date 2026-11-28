# PFE 引用 TOE-SYLVA 核心形式化

本目录包含从 [TOE-SYLVA](https://github.com/yimeng2026/TOE-SYLVA) 同步的 `.lean` 源码副本（`src/`）、测试与示例（`test/`、`examples/`）及配套文档（`doc/`），均为**只读引用**，不在本仓修改。

## 引用规则

PFE 作为工程应用分支，不直接修改 TOE-SYLVA 的学术形式化代码。所有修改在 TOE-SYLVA 主仓库完成，PFE 通过以下方式引用：

### 1. 只读引用（数值验证）

PFE 的 `sagemath_verification/` 脚本读取 TOE-SYLVA 的 Lean 代码中的数学定义，转化为数值验证算法。

### 2. 状态同步（代理分析）

PFE 通过千界花园的 `POST /api/research/sylva-sync` 接口获取 TOE-SYLVA 的最新状态：
- 模块列表和编译状态
- 开放问题（sorry）分布
- 定理层次结构

### 3. 工程启发（反向反馈）

PFE 的数值实验结果可以启发 TOE-SYLVA 的定理方向：
- 数值验证成功 → 指导 TOE-SYLVA 优先证明该方向
- 数值反例发现 → 指导 TOE-SYLVA 修正定理边界条件
- 物理预言 → 为 TOE-SYLVA 提供新的公理化方向

## 本地同步方法

```bash
# 从 TOE-SYLVA 拉取最新形式化代码
# 但不直接编辑，只做数值验证和工程实验

cd sylva-release/src/
# 使用 Lean 文件作为数值验证的输入规范
# 使用 Python/SageMath 执行验证
```

## 引用状态

| 模块 | 引用版本 | 工程用途 |
|------|---------|---------|
| BSD.lean | v5.32 | 椭圆曲线约化验证、秩计算验证 |
| DynamicalSystem.lean | v5.32 | 动力系统因子检测 |
| RiemannHypothesis.lean | v5.32 | ζ函数零点数值验证 |
| Complexity.lean | v5.32 | SAT 求解器复杂度基准测试 |
| NavierStokes.lean | v5.32 | 流体模拟验证 |

---

**注意**：`sylva-release/` 下的 `.lean` 文件均为 TOE-SYLVA `releases/` 的同步副本（`src/` 与 `releases/src/` 的 12 个同名文件中，7 个字节相同、5 个有修改，差异见 Git 历史），本仓不在此目录直接修改。所有形式化修改应在 [TOE-SYLVA](https://github.com/yimeng2026/TOE-SYLVA) 中完成，再同步到本目录。
