# sylva-lab 开仓判定：四项记分卡与三条触发条件

> **文档性质**：判定登记（decision record），不是执行计划。开仓属于红色门，任何实际开仓动作必须人工确认。
> **数据截止**：2026-11-27。判定依据来自《收敛期收尾与下阶段执行方案》§8（2026-11-27）与当日仓库实测。
> **适用范围**：`yimeng2026` 账户理论线。本文只回答一个问题——**现在要不要为可复现实验单开一个 `sylva-lab` 仓**。

---

## 1. 结论

**暂不开 `sylva-lab`。** 四项判定条件 **0/4 满足**（第 4 项为「紧张」，不是「满足」）。在 PFE 管道尚未跑通、evidence 回执尚未统一格式时开第 10 个仓，只会把「实验散落在一个仓」变成「实验散落在两个仓」，维护成本翻倍而问题未解决。

替代方案：在 `PFE/experiments/` 内承接，30 天后按 §3 的 T1/T2/T3 复议。

---

## 2. 四项判定记分卡

判定规则：**四项缺一不可**。任何一项为「未达」即不得开仓；四项全为「满足」才进入开仓评估。

| # | 判定条件 | 阈值 | 现状（2026-11-27） | 判定 |
|---|---|---|---|---|
| 1 | 合规实验回执数量 | ≥30 份 | 0 份统一格式回执。TOE 全仓有 31 个 `verify*.py`（`*.py` 共 126 个），PFE 有 24 份 alpha 文档，但格式各异，无一份按 `evidence-schema` 出具 | **未达** |
| 2 | 跨仓独立消费方 | ≥2 个 | 0 个。目前只有 PFE/TOE 自身使用；`observer-method-gardener`、`frontier-breakthrough`、`garden-widgets` 均未实际引用实验回执 | **未达** |
| 3 | 现有仓无法承载 | 必须无法承载 | PFE 完全可以建 `experiments/` 目录，不需要新仓 | **未达** |
| 4 | 维护预算 | ≥0.5 人日/月 | 单人 + AI 代理，7 个业务仓已接近维护上限 | **紧张**（不计为满足） |

### 2.1 记分卡的使用方式

- 每次复议**逐项重填**，不得沿用旧结论；「现状」列必须写明证据来源（命令、文件、日期）。
- 第 1 项的「合规」以 `evidence-schema` 的 `evidence-record.schema.json` 为准，**不是**「看起来像回执的 JSON」。
- 第 2 项的「消费方」必须是**实际引用**（代码里读取回执、页面渲染回执、报告引用回执 ID），口头约定不算。
- 第 3 项是**否决项**：只要现有仓能承载，就不构成开仓理由。

---

## 3. 三条硬触发条件

满足**任一**条件才进入开仓评估；T1/T2 为「启动评估」，T3 为「立即评估」。

| 编号 | 触发条件 | 判定方式 | 动作 |
|---|---|---|---|
| **T1** | 30 天内 `experiments/` 合规回执 ≥30 份 | CI 统计 `receipt.json` 数量，且全部通过 `python3 tools/evidence_check.py check` | 启动开仓评估 |
| **T2** | 出现 ≥2 个独立消费方 | `observer` 审计、`frontier` 复现、`widgets` 展示中至少 2 个**实际引用**实验回执 | 启动开仓评估 |
| **T3** | PFE 仓职责超载 | 顶层实验域 >10 个，**或**仓库体积 >500 MB，**或** CI 因实验产物频繁超时 | **立即**开仓评估 |

### 3.1 每条触发条件的取证口径

| 编号 | 必须留下的证据 | 不予采信的证据 |
|---|---|---|
| T1 | CI 产物中的计数清单 + 每份回执的 CLI 校验输出（含退出码） | 手工数的文件数、README 里的自述数字 |
| T2 | 消费方仓库中的引用位置（仓/文件/行）+ 一次真实读取记录 | 「计划引用」「接口已预留」 |
| T3 | `git count-objects -vH`、`du -sh`、Actions 超时日志 | 「感觉有点慢」 |

### 3.2 触发后的动作边界

触发只代表**开始评估**，不等于开仓。评估必须回答：

1. 现有仓为什么仍然不能承载（对 T3 尤其重要）；
2. 新仓的 License 与上游（TOE-SYLVA 为 CC BY 4.0）如何隔离；
3. 谁维护、每月多少预算、连续 3 个月无维护时的退出条件；
4. 回执如何回流到 `evidence-schema`，避免形成第二套标准。

---

## 4. 替代方案：`PFE/experiments/`

```text
PFE/
└── experiments/
    ├── README.md                 # 实验登记规范（回执格式、命名、边界声明）
    ├── 2026-11-28_alpha_3d/
    │   ├── receipt.json          # evidence-schema: numerically_reproduced
    │   ├── run.py                # 可复现命令
    │   └── RESULT.md             # 结果与边界（不含过度主张）
    └── 2026-11-30_misra1a/
        ├── receipt.json
        ├── run.py
        └── RESULT.md
```

选择该方案的理由：

1. 不新增仓库，维护成本最低；
2. 直接复用 `evidence-schema` 回执，不产生第二套格式；
3. PFE 管道的输出天然落到这里；
4. 未来若触发开仓，整个目录可原样迁移，不需要重构。

### 4.1 `experiments/` 的最小要求

- 每个实验一个目录，命名 `YYYY-MM-DD_<slug>/`；
- 必须含 `receipt.json`、`run.py`、`RESULT.md` 三件套；
- `receipt.json` 必须能通过 `python3 tools/evidence_check.py check`；
- `RESULT.md` 必须写明：模型、参数、随机种子、误差、失败条件、**不能推断什么**；
- 不得把 `synthetic: true` 的夹具当作真实实验登记。

---

## 5. 若开：规格草案（先写好，不执行）

| 项 | 设计 |
|---|---|
| 名称 | `sylva-lab`（遵循 `sylva-*` 理论域词根） |
| 定位 | 理论线可复现实验的统一归档；只放回执、脚本、快照，不放论文全文 |
| License | MIT（与生态主流一致）；若收纳 TOE 派生内容，须按 CC BY 4.0 单独署名 |
| 消费 | `evidence-schema` 回执格式、PFE 管道输出、TOE validation-scripts |
| 被消费 | `garden-widgets` 展示页、TOE/PFE 论文引用、未来外部复现者 |
| 验收 | ≥30 份回执全部通过 CLI；≥2 个消费方实际引用；CI 全绿 |

---

## 6. 工作量、风险与验收

| 维度 | 内容 |
|---|---|
| 工作量 | 不开：0.5 人日（建 `experiments/` + README + 首批模板）；开：3–5 人日 + 0.5 人日/月维护 |
| 风险 | 开早了 → 第 10 个仓、维护负担、与 PFE 职责重叠；开晚了 → 实验散落、无法复现 |
| 验收 | 30 天内 `experiments/` 有 ≥10 份合规回执 → 维持不开；若 ≥30 份或触发 T2/T3 → 复议 |
| 人工确认 | **开仓必须人类确认**；建 `experiments/` 目录与模板可直接执行 |

---

## 7. 复议记录（模板）

| 日期 | 触发条件 | 证据（仓/文件/行 或 命令输出） | 四项记分 | 结论 | 确认人 |
|---|---|---|---|---|---|
| 2026-11-27 | 初判 | 见 §2；`evidence_check.py map bloombloomgarden` 返回 `no format matching` | 0/4 | 暂不开，建 `experiments/` | 待确认 |
|  |  |  |  |  |  |

---

## 8. 与 `evidence-schema` 的接口

- 回执 Schema：`evidence-schema/schemas/evidence-record.schema.json`
- 校验命令：`python3 tools/evidence_check.py check <receipt.json>`
- 仓库级扫描：`python3 tools/evidence_check.py check-repo /path/to/PFE/experiments`
- 等级口径：`experiments/` 里的数值复现最高只能到 `numerically_reproduced`，不得自评 `externally_validated`。

---

## 9. 变更记录

| 日期 | 变更 | 依据 |
|---|---|---|
| 2026-11-27 | 初版：四项记分卡 + T1/T2/T3 + `experiments/` 替代方案 | 《收敛期收尾与下阶段执行方案》§8；当日 9 仓实测 |
