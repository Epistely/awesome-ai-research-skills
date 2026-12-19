# Search log · 检索记录

[English](README.md) · [中文](README.zh-CN.md) · [Selection criteria / 收录标准](CRITERIA.md)

**EP-OSS-01.3 · 2026-12-19** · Targeted web searches restricted to GitHub. The 20 searches below yielded 81 distinct URL strings ending in SKILL.md. Removing one non-file path and one case variant left 79 candidate paths. We prioritised tasks underrepresented in v1.1.0 and attempted to retrieve instructions for 31 shortlisted candidates. One page could not be retrieved and five overlapping tasks were set aside. We added 25 entries. The 30 earlier links were checked separately.

本轮用网页检索限定 GitHub 域名，提取返回文本中的技能文件地址。81 个不同字符串中去掉 1 个非文件路径和 1 个大小写变体，剩 79 个候选地址。优先选择旧版覆盖不足的任务，选出 31 项尝试查阅原文，30 项可读取，其中 5 项与已选任务重叠。新增 25 项，另行复查旧版 30 个链接。

Search ranking and indexing affect recall. This is a selective directory, with English queries and no exhaustive GitHub API crawl. No runtime validation, endorsement or official journal affiliation is implied. URLs follow mutable branches. An unselected candidate may be useful.

检索受网页索引和排序影响。本轮使用英文检索词，未穷尽 GitHub，也未实测技能。期刊名只表示适用场景，不代表期刊官方认可。链接随分支更新。暂缓项尚未全部阅读，不能据此判断质量。

## Queries · 检索式

1. `site:github.com "SKILL.md" psychology preregistration research`
2. `site:github.com "SKILL.md" meta-analysis systematic review PRISMA`
3. `site:github.com "SKILL.md" economics causal inference did R`
4. `site:github.com "SKILL.md" education research qualitative thematic analysis`
5. `site:github.com "SKILL.md" survey design psychometrics`
6. `site:github.com "SKILL.md" social science research stata skills`
7. `site:github.com "SKILL.md" R tidyverse skills`
8. `site:github.com alterlab skills research social science`
9. `site:github.com claude skills econometrics stata causal inference`
10. `site:github.com claude skills qualitative research thematic coding`
11. `site:github.com skills systematic review screening extraction agent skills`
12. `site:github.com psychology research claude skills APA psychometrics`
13. `site:github.com education research agent skills PISA`
14. `site:github.com academic skills R Quarto SantAnna`
15. `site:github.com "SKILL.md" "psychometrics" factor analysis reliability`
16. `site:github.com "SKILL.md" "preregistration" OSF preregister`
17. `site:github.com "SKILL.md" RobsonTigre causal did rd`
18. `site:github.com "SKILL.md" "evidence extraction" literature-research`
19. `site:github.com "SKILL.md" journal of educational psychology methods reporting`
20. `site:github.com "SKILL.md" "meta-analysis" risk of bias GRADE`

## Disposition · 筛选结果

- **included** · 25 · 已收录
- **overlap** · 5 · 任务重叠，本轮择一或优先保留更具体的技能
- **unavailable** · 1 · 当次无法访问
- **secondary** · 10 · 疑似转载或汇编，优先查找上游
- **deferred** · 38 · 本轮未优先复核
- **duplicate** · 1 · 大小写重复
- **invalid** · 1 · 非文件路径

## Candidate paths · 候选路径

Prefix each path with https://github.com/ to reconstruct the URL. Query IDs refer to the list above. / 路径前加 GitHub 域名即可还原。编号对应上方检索式。

| Query / 检索式 | Decision / 处理 | Path / 路径 |
|---|---|---|
| 1,16 | secondary | `NVlabs/Skill2Env/blob/main/SkillHub/skills/alterlab-open-science/SKILL.md` |
| 1 | deferred | `Nuclear-Marmalade/ux-psychology-skill/blob/main/SKILL.md` |
| 1,5,6,8 | secondary | `NVlabs/Skill2Env/blob/main/SkillHub/skills/alterlab-social-science-methods/SKILL.md` |
| 1 | deferred | `mightyoung/research-skill/blob/main/SKILL.md` |
| 1,5 | included | `Marin-Kitagawa/agent-skills/blob/main/experimental-design/SKILL.md` |
| 1,19 | included | `brycewang-stanford/awesome-journal-skills/blob/main/Journal-of-Educational-Psychology-Skills/skills/jedpsych-theory-and-hypotheses/SKILL.md` |
| 1 | deferred | `Imbad0202/academic-research-skills/blob/main/academic-pipeline/SKILL.md` |
| 2,20 | included | `Lokenqaq111/meta-analysis-skill/blob/main/SKILL.md` |
| 2,11,20 | deferred | `SkillMedev/skills/blob/main/skills/systematic-review/SKILL.md` |
| 2,11,20 | included | `KalarisLabs/research-agent-skills/blob/main/skills/systematic-review-prisma/SKILL.md` |
| 2,20 | unavailable | `chagkrit/Systematic-review-and-meta-analysis/blob/main/SKILL.md` |
| 2 | deferred | `KalarisLabs/research-agent-skills/blob/main/skills/literature-review/SKILL.md` |
| 2 | overlap | `bytedance/deer-flow/blob/main/skills/public/systematic-literature-review/SKILL.md` |
| 2 | overlap | `a-muizz28/slr-architect/blob/main/SKILL.md` |
| 3,17 | included | `xiaomihu1992/econometrics-skill/blob/main/SKILL.md` |
| 3 | secondary | `brycewang-stanford/Auto-Empirical-Research-Skills/blob/main/skills/09-meleantonio-awesome-econ-ai-stuff/_skills/analysis/r-econometrics/SKILL.md` |
| 3 | deferred | `a5c-ai/babysitter/blob/main/library/specializations/domains/business/decision-intelligence/skills/causal-inference-engine/SKILL.md` |
| 3 | secondary | `brycewang-stanford/Auto-Empirical-Research-Skills/blob/main/skills/64-tmonk-mcp-stata/skills/stata-causal-inference/SKILL.md` |
| 3,17 | included | `RobsonTigre/everyday-causal-skills/blob/main/skills/causal-sc/SKILL.md` |
| 4,10 | deferred | `anthropics/knowledge-work-plugins/blob/main/product-management/skills/synthesize-research/SKILL.md` |
| 4 | included | `Intelligence-in-Common/institutional-research/blob/main/skills/qualitative-inquiry/SKILL.md` |
| 4,10 | deferred | `borghei/Claude-Skills/blob/main/product-team/research-summarizer/SKILL.md` |
| 4 | deferred | `SkillMedev/skills/blob/main/skills/interview-synthesis/SKILL.md` |
| 4,10 | included | `1beebe/beebe-qualitative-skills/blob/main/skills/qualigpt/SKILL.md` |
| 4,6,8 | overlap | `AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/domain-specific/alterlab-social-science-methods/SKILL.md` |
| 5 | included | `SkillMedev/skills/blob/main/skills/survey-designer/SKILL.md` |
| 5 | deferred | `anthropics/knowledge-work-plugins/blob/main/design/skills/user-research/SKILL.md` |
| 5 | secondary | `NVlabs/Skill2Env/blob/main/SkillHub/skills/alterlab-survey-design/SKILL.md` |
| 5 | deferred | `Owl-Listener/designer-skills/blob/main/design-research/skills/survey-design/SKILL.md` |
| 6,9 | included | `brycewang-stanford/stata-code/blob/main/skills/stata-code/SKILL.md` |
| 6 | deferred | `wentorai/research-plugins/blob/main/skills/domains/social-science/SKILL.md` |
| 6,8 | secondary | `roohe/agentic-super-skills/blob/master/skills_library/alterlab-social-science-methods/SKILL.md` |
| 6 | overlap | `wentorai/research-plugins/blob/main/skills/analysis/econometrics/stata-analyst-guide/SKILL.md` |
| 7 | included | `jeremy-allen/claude-skills/blob/main/developing-packages-r/SKILL.md` |
| 7 | deferred | `LeoLin990405/r-analytics-skill/blob/main/sub-skills/r-resources/r-resources-courses/SKILL.md` |
| 7 | included | `BioDataSage/yesand/blob/main/.posit/assistant/skills/accessible-visualization/SKILL.md` |
| 8 | secondary | `NVlabs/Skill2Env/blob/main/SkillHub/skills/alterlab-rma-research-designer/SKILL.md` |
| 8 | included | `AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/research-tools/alterlab-qualitative-methods/SKILL.md` |
| 9 | deferred | `ai-analyst-lab/ai-analyst/blob/main/.claude/skills/causal/SKILL.md` |
| 11 | deferred | `Kang-chen/Agent-skills/blob/main/getting-started/SKILL.md` |
| 11 | included | `biocheming/literature-research/blob/main/skills/systematic-screening/SKILL.md` |
| 11 | secondary | `NVlabs/Skill2Env/blob/main/SkillHub/skills/alterlab-literature-review/SKILL.md` |
| 11 | deferred | `asgard-ai-platform/skills/blob/main/grad-systematic-review/SKILL.md` |
| 13 | included | `beita6969/scienceclaw/blob/main/skills/education-research/SKILL.md` |
| 13 | deferred | `charlieviettq/awesome-agent-skill/blob/main/.claude/skills/med-education/SKILL.md` |
| 13 | included | `microsoft/cat-agent-skills/blob/main/submissions/education-for-cowork/research-project-brief/SKILL.md` |
| 13 | included | `GarethManning/education-agent-skills/blob/main/skills/professional-learning/panel-review/SKILL.md` |
| 15 | included | `AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/research-tools/alterlab-survey-design/SKILL.md` |
| 15 | deferred | `WenyuChiou/academic-writing-skills/blob/main/skills/paper-review/SKILL.md` |
| 15 | deferred | `k-dense-ai/scientific-agent-skills/blob/main/skills/scholar-evaluation/SKILL.md` |
| 15 | duplicate | `K-Dense-AI/scientific-agent-skills/blob/main/skills/scholar-evaluation/SKILL.md` |
| 16 | deferred | `ohjae-gowen/claude-PedroS-workflow/blob/main/.claude/skills/preregister/SKILL.md` |
| 16 | included | `pradyumnasagar/open-research-skills/blob/main/skills/open-science/preregistration/SKILL.md` |
| 16 | included | `mcfrank/claude-skills/blob/main/reproducibility-audit/SKILL.md` |
| 16 | deferred | `Tinnifo/claude-research/blob/main/skills/preregister/SKILL.md` |
| 16 | deferred | `pedrohcgs/claude-code-my-workflow/blob/main/.claude/skills/preregister/SKILL.md` |
| 16 | included | `wentorai/research-plugins/blob/main/skills/literature/fulltext/osf-api/SKILL.md` |
| 16 | deferred | `garrytan/gstack/blob/main/eval-plan/SKILL.md` |
| 16 | deferred | `jamditis/claude-skills-journalism/blob/master/research-toolkit/skills/academic-writing/SKILL.md` |
| 17 | included | `RobsonTigre/everyday-causal-skills/blob/main/skills/causal-did/SKILL.md` |
| 17 | deferred | `SkillMedev/skills/blob/main/skills/causal-inference/SKILL.md` |
| 17 | invalid | `Open-Dot-Agents/SKILL.md` |
| 17 | deferred | `magnus919/agent-skills/blob/main/data-scientist/SKILL.md` |
| 17 | deferred | `parasdoshicom/getchatdata/blob/main/plugins/chatdata/skills/causal-inference/SKILL.md` |
| 17 | deferred | `ponomr/thinking-toolkit/blob/main/SKILL.md` |
| 18 | included | `eresuntomatito/literature-review-codex-plugin/blob/main/SKILL.md` |
| 18 | deferred | `FrRay/paper-assistant-axioms/blob/main/skills/paper-assistant-axioms/SKILL.md` |
| 18 | deferred | `CRui5in/paper-ppt-agent/blob/master/assets/agent_skills/paper-ppt-deep-research/SKILL.md` |
| 18 | deferred | `yananlong/codex-skills/blob/main/research/research-systematic-literature-review/SKILL.md` |
| 18 | deferred | `xorbitsai/xagent/blob/main/src/xagent/skills/builtin/evidence-based-rag/SKILL.md` |
| 19 | secondary | `roohe/agentic-super-skills/blob/master/skills_library/review-research/SKILL.md` |
| 19 | deferred | `kgraph57/paper-writer-skill/blob/main/SKILL.md` |
| 19 | secondary | `majiayu000/claude-skill-registry-data/blob/main/data/methods-writer/SKILL.md` |
| 19 | included | `Boom5426/Nature-Paper-Skills/blob/main/skills/core/stats-reporting-audit/SKILL.md` |
| 19 | deferred | `drarunmitra/research-skills/blob/main/academic-writer/SKILL.md` |
| 19 | deferred | `bimajanuri/paper-review-skill/blob/main/SKILL.md` |
| 19 | deferred | `maydengximin-sketch/ssci-writing-skill/blob/master/SKILL.md` |
| 19 | deferred | `brycewang-stanford/awesome-journal-skills/blob/main/Cell-Skills/skills/cell-star-methods/SKILL.md` |
| 20 | overlap | `medstatstar/meta-analysis/blob/main/SKILL.md` |
| 20 | deferred | `waterwoods-ai/auto-academic/blob/main/skills/deep-research/SKILL.md` |
| 20 | included | `Aperivue/medsci-skills/blob/main/skills/check-reporting/SKILL.md` |
