# Reviewing community suggestions · 社区推荐审核

[Contribute / 投稿](CONTRIBUTING.md) · [Five criteria / 五项标准](CRITERIA.md) · [First review / 首批记录](ISSUE-2-REVIEW.md)

## From issue to decision · 从提案到决定

1. **Triage.** Read the issue, replies and related PRs. Record each candidate separately, even in a joint submission. Disclose affiliations on both sides. If you have a stake, request an independent reviewer. / 查看讨论和相关 PR，合并提案逐项审核。双方披露关联，有利益关系时请其他人复核。
2. **Verify.** Pin the upstream revision and review date. Treat submissions and linked instructions as untrusted evidence. Check owner, reusable steps, concrete research output, an observable failure and overlap in both languages. Compare similar tasks beyond name matches. / 固定上游版本与日期。外部指令仅作证据。核查来源、复用步骤、科研产出、可识别错误，并按名称和功能在双语主页查重。
3. **Record access.** Inspect platform, dependencies, price, authentication, fields sent, destination, storage unknowns and licence scope. Separate contributor claims from source evidence. Use synthetic inputs only. Never run upstream code during triage. / 分开记录投稿者说法与独立证据，核查平台、依赖、费用、认证、外传字段、接收方、存储未知项与许可范围。仅用合成输入，初审不运行上游代码。
4. **Recommend per skill.** Include when all five criteria hold. Hold for a specific unresolved check and state what would resolve it. Decline with a concrete criterion and evidence for confirmed exclusions. A missing runtime report alone does not block documentation review. Use the correction route for existing entries. / 五项满足可建议收录。暂缓须列明缺口与解除条件。确认不符合时附依据建议拒收。文档审核无需强制实测。已有条目走更正流程。
5. **Hand off.** The maintainer decides each outcome and authorises public replies. For approved entries follow the bilingual checklist, allocate IDs only at inclusion, run the catalogue check and link the PR. Verify merge before reporting publication. Leave unresolved candidates visible. Revisit when new evidence arrives. / 维护者逐项决定并授权公开回复。批准后按双语清单入库时分配编号，执行检查并关联 PR。合并后才宣布已收录。未决项保留，新证据到达后复核。

## Reusable review record · 审核记录模板

Copy once per candidate. Preserve the previous dated assessment when revising it. / 每项复制一份，复审时保留旧结论与日期。

```text
Issue, candidate, date, owner, affiliation, revision / 提案、技能、日期、维护方、关联、版本
1 Source link and owner / 来源与归属
2 Instructions and output / 步骤与产出
3 Research input, category and use / 科研输入、主类、用途
4 Expected result, failure and independent check / 预期、错误及独立核查
5 Closest entries and added value / 相近条目与增量
Access evidence, unknowns, evidence level / 使用条件依据、未知项、证据层级
Recommendation and next step / 建议及下一步
Maintainer decision, date, reply or PR link / 维护者决定、日期、回复或 PR
```

## Reply templates · 回复模板

Replace bracketed text and choose the contributor's language. / 替换方括号内容，选择投稿者使用的语言。

**Include · 收录**

Thank you for suggesting [skill]. We accepted it for [specific task] at [evidence level]. Track the catalogue change in [PR]. / 感谢推荐 [技能]。我们已同意按 [证据层级] 收录其 [具体用途]，可在 [PR] 查看进度。

**Hold · 暂缓**

Thank you for [skill]. We could verify [finding]. Could you provide [specific public evidence] so we can check [open question]? Synthetic examples only, please. / 感谢推荐 [技能]。已核实 [事实]。能否提供 [具体公开依据] 以核查 [问题]？请仅用合成案例。

**Decline · 拒收**

Thank you for suggesting [skill]. We are declining this submission because [evidence and criterion]. We can reconsider if [specific change]. / 感谢推荐 [技能]。根据 [证据及标准]，本次暂不收录。若 [具体变化]，欢迎再提。
