# Output Templates

Use concise versions for small tasks and fuller versions for project planning.

## Plain-language research output contract

This template is used for user-facing research topic and project-plan outputs. The routing fields below may remain compact, but the scientific content must be readable without prior knowledge of the abbreviations.

### Required order for topic incubation and plan generation

1. **一句话建议**：先直接说推荐哪条路线，以及它为什么接着用户已有工作。
2. **人话版课题名**：用完整中文写研究对象、问题和目标；英文术语/缩写只在括号中补充。
3. **科学问题**：用一个问句说明要解释或检验的物理/统计问题。
4. **为什么适合当前研究线**：连接用户已有论文、代码、数据或物理问题。
5. **方法来源与迁移边界**：写清引用论文实际做了什么，本课题借用哪一部分，哪些内容仍是假设或待验证。
6. **实施步骤**：按数据、模型、训练/搜索、对照实验、评估顺序写；每一步用动词开头。
7. **成功判据**：列出预先冻结的量化指标和对标对象。区分探索性诊断与论文级证据。
8. **交付物**：列出数据表、模型、图、代码、日志或报告。
9. **与配套课题的接口**：明确输入、输出和依赖关系，不能只说“为主课题打基础”。
10. **风险与停止条件**：说明什么结果会证明路线不值得继续。

### Language rules

- Do not use unexplained noun chains such as `LLM-guided glitch-aware NPE front-end OOD calibration` as a title or opening sentence.
- Replace noun chains with complete sentences containing an actor, action, object and evaluation target.
- Define each abbreviation at first use: “神经后验估计（neural posterior estimation, NPE）”。
- Keep these categories separate: **方法**（怎么做）、**目标**（想改善什么）、**证据**（凭什么认为改善了）。
- Use calibrated status words: “已由文献验证”“拟复现”“拟检验”“待验证”“假设”。Reserve “显示”“达到”“优于” for verified results.
- If two topics are linked, describe the interface explicitly, for example: “本科生课题输出每个样本的 glitch 概率和误分类清单；主课题把该概率作为一个冻结的条件变量，并在独立测试集上验证它是否改善后验覆盖率。”

### Minimal candidate-topic schema

```text
课题名称（人话版）:
一句话目标:
科学问题:
适合本人的原因:
已有方法依据:
本课题借用的方法:
仍需检验的部分:
实施步骤:
成功判据与对标:
交付物:
与配套课题的接口:
主要风险与停止条件:
```

## Standard Response

```text
Detected axes:
- domain:
- entry_type:
- mode:
- journal_axis:
- handoff_axis:

Scientific domain:
- Main:
- Auxiliary:
- 理由:
- 已加载 profile:

入口判断:
- 类型:
- 理由:

运行模式:
- 当前模式:
- 是否需要确认:

关键假设:
- ...

当前资源:
- 代码:
- 数据:
- 文献:
- 计算环境:
- 目标期刊:

下一步计划:
1.
2.
3.

是否调用子 skill:
- 结论:
- axis:
- 内部模块:
- specialist skill:
- 子 skill:
- handoff 任务:

验证门槛:
- 最小可通过标准:
- 对标对象:
- domain-specific checks:
- 未通过/未验证项:

当前风险:
- ...

需要我裁决的事项:
- ...
```

## Candidate Topic Table

| 选题 | 类型 | 可行性 | 创新性 | 数据/代码成本 | 验证路径 | 投稿潜力 | 风险 |
|---|---|---:|---:|---:|---|---|---|

Types:
- 短平快
- 稳妥增量
- 冲刺

## Journal Gradient

| 档位 | 期刊 | 为什么适合 | 需要补强 | 风险 |
|---|---|---|---|---|
| 冲刺 |  |  |  |  |
| 稳妥 |  |  |  |  |
| 保底 |  |  |  |  |

## Decision Point

```text
首选:
理由:
替代选择:
如果选择 A:
如果选择 B:
需要你裁决:
```
