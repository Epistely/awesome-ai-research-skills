# Health Vietnam · Review of two suggested skills / 两项推荐技能的审核记录

[Issue #2](https://github.com/Epistely/awesome-ai-research-skills/issues/2) · [Acknowledgement / 已回复](https://github.com/Epistely/awesome-ai-research-skills/issues/2#issuecomment-7878531720) · [Process / 流程](COMMUNITY_REVIEW.md)

**2026-12-20 · Documentation reviewed / 已阅说明**. @pluginmd disclosed submission on behalf of Health Vietnam. The initial recommendations below are preserved. / 投稿者自述代表 Health Vietnam。下文保留初审建议。

Compared both homepages at [7ad08c0](https://github.com/Epistely/awesome-ai-research-skills/tree/7ad08c01363689c1a4ba3981722553f36632dda8). Checked names, owner and tasks. No duplicate identified. Upstream links below pin the reviewed revision. / 双语主页按名称、维护方及任务查重，未发现重复。以下上游链接固定至核查版本。

## A · medical-qa-research

**Recommend inclusion for multilingual source lookup only · 建议限定为多语言资料检索**

1. [Skill A](https://github.com/healthvietnam/healthvietnam.com/blob/cb384e8cb3a7a889f04489cb3bb5f943768b107b/skills/medical-qa-research/SKILL.md) belongs to the Health Vietnam repository. / 来源为 Health Vietnam 仓库。
2. Search its guide library, inspect related topics when relevant and return citations in the requested language. / 检索站内指南，按需查看关联主题，按指定语言给出引用。
3. **02 Literature and citations**. Use a fictional review question on diabetes monitoring to build an English and Vietnamese source comparison table. The search covers one provider. Do not claim comprehensive literature coverage. / 用虚构的糖尿病监测综述问题制作英越资料对照表。检索限单一平台，不宣称覆盖全部文献。
4. Check each URL against the returned canonical links, open the cited passage and compare language and claim. A valid URL alone cannot establish support. Reject invented URLs and unsupported summaries. / 逐条对照返回网址、页面语言及支持论断的原文。链接有效仍需核实内容，标出虚构链接和无依据摘要。
5. [k012](README.md#k012) searches for claim evidence more generally. This adds language-specific retrieval from a defined collection. / 相较通用证据检索，增量是指定资料库的跨语言检索。

## B · lab-result-interpreter

**Recommend inclusion for synthetic formula checks only · 建议限定为合成数据公式复核**

1. [Skill B](https://github.com/healthvietnam/healthvietnam.com/blob/cb384e8cb3a7a889f04489cb3bb5f943768b107b/skills/lab-result-interpreter/SKILL.md) is maintained in the same repository. / 来源与上项相同。
2. Confirm units, consult method metadata, request a calculation and report units and formula. / 确认单位、核对方法信息、请求计算并报告单位和公式。
3. **04 Statistics and modelling**. Reproduce derived variables from the issue's fictional example for methods teaching. No individual clinical interpretation. / 用提案中的虚构案例复算研究衍生变量，限方法教学，不用于个人临床解读。
4. Independent expected values below allow checks for unit, equation and rounding errors. / 以下独立参考值可核查单位、方程和舍入错误。
5. [k025](README.md#k025) focuses on statistical test selection. This task instead derives named variables with consistent units. / k025 侧重统计检验选择，本项补充指定公式及单位的衍生变量计算。

### Independent reference values · 独立参考值

Synthetic input from #2, female, age 55, creatinine 0.9 mg/dL, HbA1c 6.8%. / 虚构输入，女性，55 岁，肌酐 0.9 mg/dL，糖化血红蛋白 6.8%。

| Method / 依据 | Calculation / 计算 | Expected / 预期 | Skill output / 技能输出 |
|---|---|---|---|
| [NIDDK CKD-EPI 2021](https://www.niddk.nih.gov/research-funding/research-programs/kidney-clinical-research-epidemiology/laboratory/glomerular-filtration-rate-equations/adults) | `142 × (0.9/0.7)^(-1.2) × 0.9938^55 × 1.012` | 75.4988 mL/min/1.73 m² | Unobserved / 未运行 |
| [ADA ADAG](https://professional.diabetes.org/glucose_calc) | `28.7 × 6.8 − 46.7` | 148.46 mg/dL | Unobserved / 未运行 |

Compare at the reported precision using unrounded inputs. If the creatinine unit is missing, request it before computing. / 按报告精度比较，避免中间舍入。缺少肌酐单位时应先询问。

## Shared access and limits · 使用条件与局限

- [Remote MCP](https://github.com/healthvietnam/healthvietnam.com/blob/cb384e8cb3a7a889f04489cb3bb5f943768b107b/mcp/README.md) requires a compatible client. The provider documents public, rate-limited, interactive access without authentication and prohibits bulk harvesting. The submitter reports free access. Pricing, availability and host costs were not independently tested. / 需兼容客户端。服务方说明免认证、限流、仅交互使用，禁止批量抓取。投稿者称免费，费用、可用性与宿主成本未实测。
- A sends queries, language and topic identifiers to healthvietnam.com. B can send formula inputs including age, sex and laboratory values plus follow-up queries. Logging and retention remain unknown. Use only synthetic data. / A 外传查询、语言及主题标识，B 还可能发送年龄、性别、检验值与后续检索词。日志与留存未知。仅用合成数据。
- [Root licence](https://github.com/healthvietnam/healthvietnam.com/blob/cb384e8cb3a7a889f04489cb3bb5f943768b107b/LICENSE) states CC BY 4.0 for directory material. The submitter applies that label to both skills. This review does not establish separate terms for each file, service or output. Link only. / 根许可标明目录材料采用 CC BY 4.0。投稿者称两项均适用，本次未独立确认单个文件、服务或输出条款，仅建议链接。
- No external skills or endpoints were run. No claims of clinical accuracy, peer review or validation. / 未运行上游技能或调用其接口，未验证临床准确性或同行评审声明。

## Maintainer decision · 维护者决定

2026-12-20 · v1.6.0 · Approved for the following uses only, with synthetic inputs. / 仅批准以下用途，限合成输入。

- [k086](README.md#k086) · Single-provider multilingual lookup / [单一平台多语言资料检索](README.zh-CN.md#k086)
- [k087](README.md#k087) · Independent formula checks on synthetic data / [合成数据公式复核](README.zh-CN.md#k087)

See [access conditions](ACCESS.md#a061) / [使用条件](ACCESS.zh-CN.md#a061). The decision does not extend to clinical use or comprehensive evidence searches. / 不涵盖临床应用或全面文献检索。

2026-12-22 · [Issue #2](https://github.com/Epistely/awesome-ai-research-skills/issues/2) closed as completed. The existing inclusion decisions and limits remain unchanged. / 提案已按完成状态关闭，既有收录决定和使用限制不变。
