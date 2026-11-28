# NOTICE — 第三方内容与许可声明

本仓库（PFE）的许可由两部分组成：

1. 根目录 [`LICENSE`](LICENSE) 的 **MIT 许可**，适用于 PFE 原创工程成果；
2. 本文件列出的**第三方派生内容**，**不适用 MIT**，继续受其原始许可约束。

---

## 1. 派生自 TOE-SYLVA 的 Lean 语料与文档（CC BY 4.0）

- **来源仓库**：[yimeng2026/TOE-SYLVA](https://github.com/yimeng2026/TOE-SYLVA)
- **上游许可**：Creative Commons Attribution 4.0 International（**CC BY 4.0**），SPDX：`CC-BY-4.0`
- **许可全文**：<https://creativecommons.org/licenses/by/4.0/legalcode>
- **原始版权**：Copyright (c) 2026 **TOE-SYLVA Working Group**（见 TOE-SYLVA 仓库 `LICENSE`）
- **派生范围**：`sylva-release/`、`sylva_formalization/`、`sylva_complete/`、`sylva_academic/`、`toe_framework/`、`sylva_agents/`、`alpha_derivation/` 等目录中的 `.lean` 源码、文档与论文副本
- **修改说明**：本仓库对上述内容的全部修改均记录于本仓库 Git 历史；逐文件差异可与 TOE-SYLVA 对应版本做 `git diff` 比对获得

### 继承范围（哈希复核）

复核基准：PFE 提交 `c605355`（本 NOTICE 加入前的 2,933 个文件）与 TOE-SYLVA `main` 分支提交 `48e295f`（2026-11-28），按 SHA-256 内容哈希逐文件比对：

| 指标 | 数值 |
|---|---|
| PFE 文件总数 | 2,933 |
| 与 TOE-SYLVA 当前主分支**字节相同**的文件 | **2,587（88.20%）** |
| `.lean` 文件总数 | 470 |
| 其中字节相同 | **304（64.7%）**，另 166 个为修改版 |
| `sylva-release/` 与 TOE-SYLVA `releases/` 同路径文件 | 33 个：**27 个字节相同，6 个有修改**（`README.md` 及 `src/` 下 5 个） |
| `sylva-release/src/` 与 TOE-SYLVA `releases/src/` 同名文件 | 12 个：**7 个字节相同，5 个有修改**（`Complexity.lean`、`Hodge.lean`、`NavierStokes.lean`、`NumericalZeros.lean`、`RiemannHypothesis.lean`） |

按顶层目录的字节相同文件数：`sylva_papers` 1,552 · `sylva_formalization` 396 · `sylva_complete` 248 · `sylva_academic` 103 · `toe_framework` 101 · `papers` 67 · `sylva_agents` 37 · `sylva-release` 27 · `alpha_derivation` 26 · `research` 14 · `sylva_consumer` 6 · `sagemath_verification` 4 · 根目录 4 · `sylva_mirror` 1 · `memory` 1。

上述继承内容按 CC BY 4.0 使用；**PFE 未将其重新许可为 MIT**。按 CC BY 4.0 的要求，使用者应保留署名、许可链接与修改说明。

---

## 2. `sylva_papers/` 内自行声明许可的文件（不适用 MIT）

`sylva_papers/` 是历史论文与文档的归档副本。以下文件在正文中**自行声明**了许可，**不适用本仓库的 MIT 许可**，继续按原声明许可：

### 2.1 CC BY-SA 4.0（4 个文件，同一文档的 4 份副本）

| 文件 | 声明位置 |
|---|---|
| `sylva_papers/backup/2026-04-22/pheno_to_formal_transition_guide.md` | 第 394 行 |
| `sylva_papers/backup/latest/pheno_to_formal_transition_guide.md` | 第 394 行 |
| `sylva_papers/sylva_papers/backup/2026-04-22/pheno_to_formal_transition_guide.md` | 第 394 行 |
| `sylva_papers/sylva_papers/backup/latest/pheno_to_formal_transition_guide.md` | 第 394 行 |

- 声明原文：「**适用许可**: CC BY-SA 4.0」
- 许可全文：<https://creativecommons.org/licenses/by-sa/4.0/legalcode>
- **CC BY-SA 4.0 含相同方式共享（share-alike）条款，与 MIT 不兼容**；对该文件的改编与分发须按 CC BY-SA 4.0 进行。

### 2.2 CC BY 4.0（4 个文件，同一文档的 4 份副本）

| 文件 | 声明位置 |
|---|---|
| `sylva_papers/backup/2026-04-22/The_Principle_of_the_Most_Elementary_Particles_Review.md` | 第 230 行 |
| `sylva_papers/backup/latest/The_Principle_of_the_Most_Elementary_Particles_Review.md` | 第 230 行 |
| `sylva_papers/sylva_papers/backup/2026-04-22/The_Principle_of_the_Most_Elementary_Particles_Review.md` | 第 230 行 |
| `sylva_papers/sylva_papers/backup/latest/The_Principle_of_the_Most_Elementary_Particles_Review.md` | 第 230 行 |

- 声明原文：「**许可证**: Creative Commons Attribution 4.0 International」
- 许可全文：<https://creativecommons.org/licenses/by/4.0/legalcode>

> **计数说明**：2026-11-27《查漏补缺清单》记为「CC BY 4.0 共 5 个文件」。本次对 `sylva_papers/` 全部 1,585 个文件做逐字节正则扫描，仅检出上述 4 个文件（4 份副本），**未发现第 5 个**。另检出 4 个副本的 `SYLVA_RELEASE_NOTES.md` 声明 **Apache 2.0**，补充记录于 2.3。

### 2.3 Apache 2.0（4 个文件，补充记录）

| 文件 | 声明位置 |
|---|---|
| `sylva_papers/backup/2026-04-22/SYLVA_RELEASE_NOTES.md` | 第 200–202 行「## License / Apache 2.0」 |
| `sylva_papers/backup/latest/SYLVA_RELEASE_NOTES.md` | 第 200–202 行「## License / Apache 2.0」 |
| `sylva_papers/sylva_papers/backup/2026-04-22/SYLVA_RELEASE_NOTES.md` | 第 200–202 行「## License / Apache 2.0」 |
| `sylva_papers/sylva_papers/backup/latest/SYLVA_RELEASE_NOTES.md` | 第 200–202 行「## License / Apache 2.0」 |

---

## 3. MIT 许可的适用范围

除第 1、2 节列出的内容外，本仓库其余内容（PFE 原创的数值验证脚本、代理管道、工程文档等）适用根目录 [`LICENSE`](LICENSE) 的 MIT 许可。

---

## 4. 备注

- 上游 TOE-SYLVA 的 `LICENSE` 为 CC BY 4.0（SPDX：`CC-BY-4.0`，Copyright (c) 2026 TOE-SYLVA Working Group）；其 README 徽章仍显示 MIT，属上游待修正的不一致，本声明以 `LICENSE` 文件为准。
- 本文件不构成法律意见；CC BY 4.0 的再许可边界建议由专业人士复核。
