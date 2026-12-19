# Decision log · 项目决策记录

[Status / 交接](PROJECT_STATUS.md) · [Roadmap / 路线图](ROADMAP.md) · [Maintenance / 维护](AGENTS.md)

Recorded 2026-12-20 from the [v1.5.0 baseline](https://github.com/Epistely/awesome-ai-research-skills/pull/1). These entries describe existing practice. / 2026-12-20 根据 v1.5.0 基线整理，记录现行做法。日期为整理日期。

## D001 · Active · Markdown and bilingual editing / 生效中 · 双语手工维护

Keep English and Simplified Chinese Markdown editable on GitHub without a build. This allows browser contributions and requires paired edits and checks. / 中英文 Markdown 均可直接在 GitHub 网页编辑，无需构建。为方便网页贡献，维护者需同步修改并检查两个版本。 [Guide / 指南](CONTRIBUTING.md)

## D002 · Active · Stable identity / 生效中 · 稳定编号

Preserve each kNNN when renaming or moving an entry. Assign one primary task by output and use additional tags for discovery. This preserves tutorial links and avoids inflated counts. / 更名或移动时保留编号。按产出确定一个主类，其他维度用标签索引，避免教程断链和重复计数。 [Classification / 分类](CLASSIFICATION.md)

Similar names can serve different tasks. Compare inputs, outputs and owner before deduplicating, as with [k013](README.md#k013) and [k017](README.md#k017). / 同名技能可能覆盖不同任务，去重前比较输入、产出及维护方。

## D003 · Active · Evidence boundaries / 生效中 · 证据边界

Separate upstream documentation, editorial exercises and observed execution. Only claim a tested result for the steps actually run. Record unknown costs and licence scope explicitly so readers can assess suitability. / 区分上游说明、编辑示例与实际运行。仅对执行过的步骤报告实测结论，明确费用和许可范围中的未知项，便于读者判断。 [Criteria / 标准](CRITERIA.md) · [Access / 使用条件](ACCESS.zh-CN.md)

## D004 · Active · Public examples / 生效中 · 公开示例

Use synthetic cases to make examples shareable. Keep private data, unpublished manuscripts, credentials and internal records out of commits and PRs. / 使用合成案例便于公开复核。提交和 PR 均不得包含私人数据、未发表稿件、凭据或内部记录。 [Instructions / 维护说明](AGENTS.md)

## D005 · Active · Reviewable changes / 生效中 · 变更审核

Use topic branches and PRs by default so maintainers can inspect changes before merging. Keep release and recurring task permissions separate from a documentation request. / 默认使用独立分支和 PR，方便维护者在合并前检查差异。文档任务不包含发布版本或启用定时任务的授权。 [Instructions / 维护说明](AGENTS.md)

## Changing a decision · 变更决策

Append the next D-number with date, status, reason, consequences and a source link. Keep proposals on the roadmap until accepted. When replacing a decision, retain its text, mark it superseded and link both IDs. / 新决策按序追加编号、日期、状态、理由、影响和依据链接。提议获采纳前留在路线图。替代旧决策时保留原文，标明已被替代并双向引用编号。
