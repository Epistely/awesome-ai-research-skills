# Contributing · 贡献指南

[English home](README.md) · [中文主页](README.zh-CN.md) · [Criteria / 收录](CRITERIA.md) · [Categories / 分类](CLASSIFICATION.md)

## Recommend a skill · 推荐技能

[Suggest a skill / 推荐技能](https://github.com/Epistely/awesome-ai-research-skills/issues/new?template=skill-suggestion.yml) · [Report a correction / 反馈更正](https://github.com/Epistely/awesome-ai-research-skills/issues/new?template=correction.md) · [Review process / 审核流程](COMMUNITY_REVIEW.md)

Open an Issue if available, or propose a change through a pull request. English or Chinese is welcome. For a broken link, the entry name and old URL are enough. Use synthetic examples only.

可通过 Issues（如已开启）或 Pull Request 提交建议。中英文均可。反馈失效链接只需条目名称和旧链接。示例仅使用合成数据。

```text
Name and upstream SKILL.md / 名称与说明直链
Owner and affiliation / 维护方及利益关系
Category and intended user / 分类和使用者
Example input → expected output / 示例输入 → 期望输出
Possible error and how to detect it / 易错点与核查办法
Dependencies, costs, data transfer, licence / 依赖、费用、数据传输、许可
Documentation review date and optional test report / 查阅日期及可选测试报告
```

## Writing for the catalogue · 写作约定

Use a short verb phrase for the task and give readers one concrete check. Keep upstream names intact. Write each translation for its readers and preserve the same limits, numbers and sources.

用简短动词说明研究任务，再给出一项可以实际核对的检查。保留上游名称。中英文可以各自采用自然表达，限制条件、数字和来源须一致。

Use descriptive commit and PR titles such as `Clarify data access for survey skills`. In release notes, describe what changed for readers, credit contributors and state any evidence limits. Keep internal tracking numbers in your own notes.

提交和 PR 标题直接说明改动，例如“补充问卷技能的数据访问条件”。发布说明写清对读者的影响、贡献者和证据边界。内部编号留在维护笔记中。

## Editorial checklist · 网页维护清单

1. Read the source and apply the five criteria. Compare existing rows. / 阅读上游说明，逐项核对五条标准并排重。
2. Edit the appropriate table in README.md and README.zh-CN.md. Copy the row pattern below, replacing every placeholder. / 在两份主页的相同分类下参照下方格式添加一行，替换全部示例字段。
3. Use the same URL, skill name and order in both editions. Keep the section anchors stable. / 保持链接、技能名和顺序一致，保留章节锚点。
4. Update totals, dates and the source list in ABOUT.md when needed. For a partial review, retain the previous review date and note exactly which entries changed in CHANGELOG.md. / 按需更新总数、日期和来源列表。局部复查时保留原查阅日期，在更新记录中写明本次变动的条目。
5. Preview both tables and open the changed links. Record the change in CHANGELOG.md. / 预览两张表并逐一打开改动的链接，填写更新记录。

```markdown
| Research task | [skill-name](URL) · Owner | What can the reader verify? |
| 科研任务 | [skill-name](URL) · 维护方 | 读者可以如何核查？ |
```

For a correction, quote the smallest necessary fragment and cite its location. Never attach private manuscripts, identifiable data, access tokens or confidential reviews.

更正时请标明具体位置，只引用必要片段。切勿上传私人稿件、可识别数据、访问令牌或保密评审材料。


## Review notes · 审核记录

When changing an entry, update both [English](REVIEW.md) and [Chinese](REVIEW.zh-CN.md) notes in the same order. Link the source, label the workflow and specify an observable outcome. Record actual runs separately with revisions and dates.

变更条目时同步维护两份审核记录，保留相同顺序，链接原文，标记使用路径，写出可观察的预期结果。实测记录应另附版本和日期。

## Maintain the index · 维护索引

Choose the next unused ID after checking open PRs and both editions. Copy the anchor into both README and both REVIEW rows. Never reuse retired IDs. Add links to both INDEX files in at least one field and one method group. Update counts and test links in Preview. A second skill with the same name needs an owner qualifier in the index.

核对待合并 PR 和两份目录后，顺序选用下一个空闲编号。用同一编号标记两份主页和两份审核表，旧编号不回收。两份索引中各补至少一个学科和方法标签，修改组内数量并检查跳转。同名技能须在索引中注明来源。

```markdown
<a id="k088"></a>
[skill-name](README.md#k088)
[skill-name](README.zh-CN.md#k088)
```

## Access review · 使用条件审核

Update [English](ACCESS.md) and [中文](ACCESS.zh-CN.md) together. Use the same ID and check the linked skill folder, repository, component terms and any provider pricing. Flag ambiguity rather than inferring permission from public access. Recheck after a host change, a new data destination or a licence update. Never paste credentials or restricted inputs in issues.

同步更新两份使用条件表。按相同编号检查技能目录、来源仓库、组件条款与服务费用。宿主、数据去向或许可变更时重新核对，保留未知项。不得在公开反馈中粘贴凭据或受限材料。
