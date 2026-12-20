# Project status · 项目交接

[Maintenance instructions / 维护入口](AGENTS.md) · [Roadmap / 路线图](ROADMAP.md) · [Decisions / 决策](DECISIONS.md) · [History / 历史](CHANGELOG.md)

**2026-12-20 · v1.5.0** · [Reviewed baseline / 核查基线 aaa0d88](https://github.com/Epistely/awesome-ai-research-skills/commit/aaa0d88996413356b4a39690c1c7077f0de52a32) · [Merged PR / 已合并 #1](https://github.com/Epistely/awesome-ai-research-skills/pull/1)

Epistely curates reusable AI research skills with bilingual examples and checks. The version above identifies catalogue content. Check GitHub separately for tags and releases.

知弦整理可复用的 AI 科研技能，提供双语示例与核查方法。上述版本对应目录内容，标签和发布状态另查 GitHub。

## Resume work · 新对话接手

1. Check the default branch tip and [open PRs](https://github.com/Epistely/awesome-ai-research-skills/pulls). Compare changes since the baseline. Reuse overlapping work where authorised. / 确认默认分支最新提交和待合并 PR，核对基线之后的变更，按授权接续已有工作，避免重复提交。
2. Read the roadmap, decision log, [selection criteria](CRITERIA.md) and [contribution guide](CONTRIBUTING.md). Identify the requested change and its evidence. / 阅读路线图、决策、收录标准和贡献指南，明确本次任务及证据。
3. Run `python3 tools/check_catalog.py` before and after editing. Inspect the diff and report any checks skipped. / 修改前后均执行离线检查，审阅差异，说明未完成的验证。

## Verified baseline · 已核实基线

| Area / 范围 | Evidence / 依据 |
|---|---|
| [Directory](README.md) · [目录](README.zh-CN.md) | 85 skills from 43 repositories across 8 tasks. / 85 项技能，43 个来源仓库，8 类任务。 |
| [Index](INDEX.md) · [索引](INDEX.zh-CN.md) | Multiple field and method tags may point to one ID. / 同一编号可出现在多个领域和方法中，统计时去重。 |
| [Review](REVIEW.md) · [审核](REVIEW.zh-CN.md) | Each entry has an output check. / 每项均有产出核查方法。 |
| [Access](ACCESS.md) · [使用条件](ACCESS.zh-CN.md) | Documentation reviewed on 2026-12-19. / 平台、费用、许可和数据流以当日文档为据。 |
| [Workflows](WORKFLOWS.md) · [教程](WORKFLOWS.zh-CN.md) | WF01–WF10 use synthetic cases. Third-party skills and chains remain untested. / 10 条合成案例，第三方技能及串联效果尚未实测。 |

The offline check passed at this baseline. External availability, current pricing and licence scope require separate verification. / 基线离线检查通过。外链可用性、实时费用与许可范围需另行核实。

## Community review · 社区审核

[Issue #2 assessment / 首批审核](ISSUE-2-REVIEW.md) · 2026-12-20. Receipt acknowledged. Two scoped recommendations await maintainer decisions. Check the latest thread before following up. / 已确认收到，两项限定用途的收录建议待维护者决定。跟进前核对最新讨论。

## Open questions · 待核查

- **k021** — The source is deprecated. Verify a successor and its provenance before changing the link. / 原来源已弃用，替换前先核实继任项目及来源。
- **k022, k063, k069, k079** — Redistribution terms remain unclear. Keep links only pending evidence. **k075, k085** carry repository-level noncommercial terms. / 前四项再分发条件未明，暂保留链接。后两项有仓库层面的非商业限制。详见使用条件表。

## Refresh this page · 更新方式

When facts change, update the date, evidence reference, affected counts, check results and unresolved items together. Reference the reviewed commit or PR. Move completed history to the changelog. / 事实变化时同步更新日期、依据、相关数量、检查结果和遗留问题。引用所核查的提交或 PR，已完成的历史记录归入更新日志。
