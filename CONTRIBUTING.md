# Contributing · 贡献指南

[English home](README.md) · [中文主页](README.zh-CN.md) · [Criteria / 收录](CRITERIA.md) · [Categories / 分类](CLASSIFICATION.md)

## Recommend a skill · 推荐技能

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

