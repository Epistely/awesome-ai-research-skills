![Epistely — Awesome AI Research Skills](epistely-banner.png)

# Awesome AI Research Skills · AI 科研技能目录

[English](README.md) · [按学科查找](INDEX.zh-CN.md#fields) · [按方法查找](INDEX.zh-CN.md#methods) · [推荐技能](CONTRIBUTING.md)

Epistely 收录了 **89 项技能**，涉及 44 个来源仓库，按 8 类研究任务编排。点击技能名称可查阅原作者的说明，表格最后一栏给出了核对结果的方法。

第一次接触智能体技能，可以先试试 [10 个实操案例](WORKFLOWS.zh-CN.md)。例如，[复核元分析结果](WORKFLOWS.zh-CN.md#wf03)、[评估学校科学外展活动](WORKFLOWS.zh-CN.md#wf06)或[检查 PISA 数据](WORKFLOWS.zh-CN.md#wf08)。这些练习都无需安装技能。

**试着复核一句 AI 写的结果。** 假设参与率从 40% 升至 45%，AI 写成“提高了 5%”。请它解释分母，再用 [Epistely 百分比计算器](https://epistely.com/zh-percentage-change.html)核对。两者相差 **5 个百分点**，相对原值的增幅为 **12.5%**。[查看五个科研工具](https://epistely.com/zh-research-tools.html)。

### 一分钟试一试，你的 AI 能发现效应方向反了吗？

复制下面的提示词即可。数据为虚构示例，无需安装或上传文件。

> 两项独立研究在相同的随访时间使用同一份试卷。研究 A 报告干预组减对照组为 +4 分（标准误 1），研究 B 报告对照组减干预组为 +2 分（标准误 2）。分析者算出的合并均差为 +3.6 分。请用共同效应模型和逆方差加权法复核。先把两项研究都换算为干预组减对照组，再列出权重和合并均差。

<details>
<summary>展开核对答案</summary>

研究 B 的均差应改为 **−2 分**，标准误仍为 2。两项权重分别为 1 和 0.25，合并均差为 **(4 − 0.5) / 1.25 = +2.8 分**。直接沿用研究 B 的原始符号就会得到 +3.6 分。合并前，先核对每份原文中两组相减的顺序。

[继续练习计算置信区间](WORKFLOWS.zh-CN.md#wf03) · [查找统计分析技能](#s04)

</details>

## 按研究任务查找

| 研究准备与分析 | 解读与交流 |
|---|---|
| [01 选题与研究计划](#s01) | [05 图形与可视化](#s05) |
| [02 文献检索与引文](#s02) | [06 证据评价与同行评议](#s06) |
| [03 数据整理与复现](#s03) | [07 写作与投稿](#s07) |
| [04 统计分析与建模](#s04) | [08 学术报告与海报](#s08) |

[来源与许可专项复核](SOURCE-REVIEW.md) · 2026 年 12 月 20 日，共 10 项。

我们于 2026 年 12 月 19 日核对了 k001–k085 的说明，20 日核对了 k086–k087，22 日核对了 k088–k089。所有技能均未实测。详见[建议核查方法](REVIEW.zh-CN.md)和[尚未覆盖的研究任务](INDEX.zh-CN.md#gaps)。

运行前请检查脚本和权限，了解[费用、许可及数据去向](ACCESS.zh-CN.md)。建议先用合成数据试验。分享研究记录或保密稿件前，请确认已获授权。

<a id="s01"></a>

### 01 选题与研究计划

| 任务 | 技能 · 来源 | 如何核查 |
|---|---|---|
| <a id="k001"></a>提出多个研究思路 | [scientific-brainstorming](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-brainstorming/SKILL.md) · K-Dense-AI | 如果拿不到预设数据，哪些思路仍可实施？ |
| <a id="k002"></a>构造竞争性假设 | [hypothesis-generation](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/hypothesis-generation/SKILL.md) · K-Dense-AI | 写出一个能区分两种解释的观测结果。 |
| <a id="k003"></a>拟定项目申请书 | [research-grants](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/research-grants/SKILL.md) · K-Dense-AI | 对照当期指南，核实各项任务和预算是否符合要求。 |
| <a id="k004"></a>规划整群实验 | [experimental-design](https://github.com/Marin-Kitagawa/agent-skills/blob/main/experimental-design/SKILL.md) · Marin-Kitagawa | 150 人按 6 个班随机分配，应识别 6 个分配单位。 |
| <a id="k005"></a>将动机理论转化为假设 | [jedpsych-theory-and-hypotheses](https://github.com/brycewang-stanford/awesome-journal-skills/blob/main/Journal-of-Educational-Psychology-Skills/skills/jedpsych-theory-and-hypotheses/SKILL.md) · brycewang-stanford | 看到结果后才提出的假设应标为探索性。 |
| <a id="k006"></a>设计高校焦点小组 | [qualitative-inquiry](https://github.com/Intelligence-in-Common/institutional-research/blob/main/skills/qualitative-inquiry/SKILL.md) · Intelligence-in-Common | 仅访谈学生代表时，应限定结论的适用人群。 |
| <a id="k007"></a>预测试问卷措辞 | [survey-designer](https://github.com/SkillMedev/skills/blob/main/skills/survey-designer/SKILL.md) · SkillMedev | 将“清晰且有趣”拆成两道题。 |
| <a id="k008"></a>对齐教学目标与评价任务 | [education-research](https://github.com/beita6969/scienceclaw/blob/main/skills/education-research/SKILL.md) · beita6969 | 目标为应用时，应指出纯记忆题的不足。 |
| <a id="k009"></a>跟踪科研项目决策 | [research-project-brief](https://github.com/microsoft/cat-agent-skills/blob/main/submissions/education-for-cowork/research-project-brief/SKILL.md) · microsoft | 两份会议记录的抽样方案冲突时，应保留分歧。 |
| <a id="k010"></a>规划量表验证 | [alterlab-survey-design](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/research-tools/alterlab-survey-design/SKILL.md) · AlterLab-IEU | 只给 α = .90，不能据此断言量表单维。 |
| <a id="k011"></a>起草预注册方案 | [preregistration](https://github.com/pradyumnasagar/open-research-skills/blob/main/skills/open-science/preregistration/SKILL.md) · pradyumnasagar | 两个结局未分主次时，应先确认主要结局。 |
| <a id="k061"></a>设计反应时实验 | [psychopy-experiment](https://github.com/xjtulyc/awesome-rosetta-skills/blob/main/skills/11-psychology/psychopy-experiment/SKILL.md) · xjtulyc | 60 Hz 下 100 毫秒对应 6 帧，对照实际帧日志核查。 |
| <a id="k062"></a>编制标准参照评分量规 | [criterion-referenced-rubric-generator](https://github.com/GarethManning/education-agent-skills/blob/main/skills/curriculum-assessment/criterion-referenced-rubric-generator/SKILL.md) · GarethManning | 用临界答案检查相邻等级是否有可观察的区别。 |
| <a id="k065"></a>制定编码本判定规则 | [build-qualitative-codebook](https://github.com/hermes-hq/hodios-dist/blob/main/skills/build-qualitative-codebook/SKILL.md) · hermes-hq | 给出模糊片段，检查纳入、排除及冲突处理规则。 |
| <a id="k077"></a>选择断点回归设计 | [causal-inference-guide](https://github.com/wentorai/research-plugins/blob/main/skills/analysis/econometrics/causal-inference-guide/SKILL.md) · wentorai | 阈值处允许例外时，应讨论模糊断点设计。 |
| <a id="k085"></a>规划跨国调查实验 | [cross-national-design](https://github.com/scdenney/open-science-skills/blob/main/codex/cross-national-design/SKILL.md) · scdenney · [非商业限制](SOURCE-REVIEW.md#nc) | 同一措辞可能有不同本地含义，要求记录文化适配核查。 |

<a id="s02"></a>

### 02 文献检索与引文

| 任务 | 技能 · 来源 | 如何核查 |
|---|---|---|
| <a id="k012"></a>查找支持某项主张的证据 | [research-lookup](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/research-lookup/SKILL.md) · K-Dense-AI | 回读原文，确认研究对象的年龄范围一致。 |
| <a id="k013"></a>制订综述计划并记录检索过程 | [literature-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/literature-review/SKILL.md) · K-Dense-AI | 用保存的检索式能否找回一篇已知符合条件的论文？ |
| <a id="k014"></a>查找文献并导出引文记录 | [citation-management](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/citation-management/SKILL.md) · K-Dense-AI | 对照出版社页面核对 DOI、题名和年份。 |
| <a id="k015"></a>制定系统综述方案 | [systematic-review-prisma](https://github.com/KalarisLabs/research-agent-skills/blob/main/skills/systematic-review-prisma/SKILL.md) · KalarisLabs | 限定 12–16 岁时，应说明怎样处理无法分组的 10–15 岁样本。 |
| <a id="k016"></a>去重并初筛文献 | [systematic-screening](https://github.com/biocheming/literature-research/blob/main/skills/systematic-screening/SKILL.md) · biocheming | 同一试验两篇不同 DOI 的报告应留待关联，避免误删。 |
| <a id="k017"></a>仅综合指定文献集 | [literature-review](https://github.com/eresuntomatito/literature-review-codex-plugin/blob/main/SKILL.md) · eresuntomatito | 只提供 A、B 两篇，所有证据主张均应能回溯至其中之一。 |
| <a id="k082"></a>追踪预印本版本 | [preprint-servers-guide](https://github.com/wentorai/research-plugins/blob/main/skills/literature/fulltext/preprint-servers-guide/SKILL.md) · wentorai | 计算独立研究数前先关联预印本与期刊版本。 |
| <a id="k084"></a>绘制范围综述证据分布 | [scoping-review-guide](https://github.com/wentorai/research-plugins/blob/main/skills/research/deep-research/scoping-review-guide/SKILL.md) · wentorai | 空白证据单元意味着资料缺口，不能断言干预无效。 |
| <a id="k086"></a>仅在 Health Vietnam 站内对照多语言资料 | [medical-qa-research](https://github.com/healthvietnam/healthvietnam.com/blob/main/skills/medical-qa-research/SKILL.md) · Health Vietnam | 返回链接的语言和原文是否支持该说法？文献覆盖范围须另查。 |

<a id="s03"></a>

### 03 数据整理与复现

| 任务 | 技能 · 来源 | 如何核查 |
|---|---|---|
| <a id="k018"></a>从论文提取表格 | [pdf](https://github.com/anthropics/skills/blob/main/skills/pdf/SKILL.md) · anthropics | 对照原页检查合并表头、负号和脚注。 |
| <a id="k019"></a>整理研究编码表 | [xlsx](https://github.com/anthropics/skills/blob/main/skills/xlsx/SKILL.md) · anthropics | 确认缺失分数没有被填成零。 |
| <a id="k020"></a>初查去标识化数据 | [exploratory-data-analysis](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/exploratory-data-analysis/SKILL.md) · K-Dense-AI | 将 999 等特殊编码转为缺失值前后，核对缺失数。 |
| <a id="k021"></a>创建可复现分析笔记本 | [jupyter-notebook](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/jupyter-notebook/SKILL.md) · openai · [历史来源](SOURCE-REVIEW.md#notebook) | 重启内核并顺序运行全部单元格，估计值是否一致？ |
| <a id="k022"></a>封装可复用的 R 函数 | [developing-packages-r](https://github.com/jeremy-allen/claude-skills/blob/main/developing-packages-r/SKILL.md) · jeremy-allen · [许可待核实](SOURCE-REVIEW.md#unknown) | 在干净会话加载包，示例应不依赖全局变量。 |
| <a id="k023"></a>复现论文结果 | [reproducibility-audit](https://github.com/mcfrank/claude-skills/blob/main/reproducibility-audit/SKILL.md) · mcfrank | 复算值 0.314 与原文 0.31 比较，先检查舍入精度。 |
| <a id="k024"></a>查阅公开 OSF 项目元数据 | [osf-api](https://github.com/wentorai/research-plugins/blob/main/skills/literature/fulltext/osf-api/SKILL.md) · wentorai | 用已知公开项目编号核对标题和编号，全程只读。 |
| <a id="k059"></a>记录数据清理决策 | [data-cleaning-pipeline](https://github.com/wentorai/research-plugins/blob/main/skills/analysis/wrangling/data-cleaning-pipeline/SKILL.md) · wentorai | 99 在一列代表缺失，另一列代表年龄，清理后应保留有效年龄。 |
| <a id="k060"></a>关联美国学校贫困率估计 | [education-data-source-meps](https://github.com/DAAF-Contribution-Community/daaf/blob/main/.claude/skills/education-data-source-meps/SKILL.md) · DAAF-Contribution-Community · [仓库许可](SOURCE-REVIEW.md#daaf) | 检查学校与学年联合键，避免以学校估计值断定个人贫困状态。 |
| <a id="k072"></a>构建合成演练数据 | [synthetic-data-workflow](https://github.com/DAAF-Contribution-Community/daaf/blob/main/.claude/skills/synthetic-data-workflow/SKILL.md) · DAAF-Contribution-Community · [仓库许可](SOURCE-REVIEW.md#daaf) | 模拟两波数据，保留跨波次重复编号并标明合成来源。 |
| <a id="k074"></a>核对 CHARLS 跨波次变量 | [charls-reproduce](https://github.com/xjtulyc/MedgeClaw/blob/main/skills/charls-reproduce/SKILL.md) · xjtulyc | 合并前核对原始版与协调版变量、受访者编号和缺失编码。 |

<a id="s04"></a>

### 04 统计分析与建模

| 任务 | 技能 · 来源 | 如何核查 |
|---|---|---|
| <a id="k025"></a>选择检验并检查假设 | [statistical-analysis](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/statistical-analysis/SKILL.md) · K-Dense-AI | 学生嵌套在学校中，分析如何处理聚类？ |
| <a id="k026"></a>用 Python 拟合回归模型 | [statsmodels](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/statsmodels/SKILL.md) · K-Dense-AI | 核对模型实际样本量与按规则排除后的记录数。 |
| <a id="k027"></a>拟合贝叶斯多层模型 | [pymc](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/pymc/SKILL.md) · K-Dense-AI | 检查发散并按组比较后验预测和观测结果。 |
| <a id="k028"></a>评估预测模型 | [scikit-learn](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scikit-learn/SKILL.md) · K-Dense-AI | 预测新学校时，确认训练集与测试集没有共同学校。 |
| <a id="k029"></a>解释单次模型预测 | [shap](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/shap/SKILL.md) · K-Dense-AI | 在指定输出尺度上，基线值和各项贡献之和能否还原预测值？ |
| <a id="k030"></a>构建科研合作网络 | [networkx](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/networkx/SKILL.md) · K-Dense-AI | 一篇三人合著论文在空的无向网络中是否形成三条边？ |
| <a id="k031"></a>用 R 合并独立效应 | [meta-analysis-r](https://github.com/Lokenqaq111/meta-analysis-skill/blob/main/SKILL.md) · Lokenqaq111 | 同一样本的两个结果不能当作两项独立研究合并。 |
| <a id="k032"></a>核查面板回归 | [econometrics](https://github.com/xiaomihu1992/econometrics-skill/blob/main/SKILL.md) · xiaomihu1992 | 人为重复一个学校年度键，拟合前应处理重复。 |
| <a id="k033"></a>构造合成控制组 | [causal-sc](https://github.com/RobsonTigre/everyday-causal-skills/blob/main/skills/causal-sc/SKILL.md) · RobsonTigre | 加入已接受干预的供体，应在加权前剔除或论证处理方案。 |
| <a id="k034"></a>按既定编码本处理访谈 | [qualigpt](https://github.com/1beebe/beebe-qualitative-skills/blob/main/skills/qualigpt/SKILL.md) · 1beebe | 提供反例段落，即使未编码也应保留原文编号。 |
| <a id="k035"></a>调试 Stata 分析 | [stata-code](https://github.com/brycewang-stanford/stata-code/blob/main/skills/stata-code/SKILL.md) · brycewang-stanford | 在 do 文件中拼错变量名，修正应有数据字典依据。 |
| <a id="k036"></a>选择质性分析方法 | [alterlab-qualitative-methods](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/research-tools/alterlab-qualitative-methods/SKILL.md) · AlterLab-IEU | 指定反思性主题分析时，不应默认强制使用编码一致性指标。 |
| <a id="k037"></a>估计双重差分 | [causal-did](https://github.com/RobsonTigre/everyday-causal-skills/blob/main/skills/causal-did/SKILL.md) · RobsonTigre | 干预组 3→8，对照组 4→6，简单两期估计应为 3。 |
| <a id="k056"></a>用学习平台日志追踪学习过程 | [edm-learning-analytics](https://github.com/xjtulyc/awesome-rosetta-skills/blob/main/skills/20-education/edm-learning-analytics/SKILL.md) · xjtulyc | 预测第 4 周风险时排除第 5 周活动。 |
| <a id="k057"></a>用 lavaan 设定验证性因子模型 | [medical-stat-structural-eq](https://github.com/LeiGao0203/R-Medical-Statistics-Skills/blob/main/advanced-stats/structural-eq/SKILL.md) · LeiGao0203 | 把六道题与双因子设计表逐一对照，检查交叉载荷与模型识别。 |
| <a id="k063"></a>追溯访谈编码与原文 | [qualitative-research-coding-skill](https://github.com/Hronrad/qualitative-research-coding-skill/blob/main/SKILL.md) · Hronrad · [许可待核实](SOURCE-REVIEW.md#unknown) | 从一个范畴经中间编码回查到原始片段。 |
| <a id="k064"></a>编码开放式问卷回答 | [qualitative-coding](https://github.com/Marazii/research-co-pilot/blob/main/skills/qualitative-coding/SKILL.md) · Marazii | 输入“有支持”和“没有支持”，检查是否保留否定含义。 |
| <a id="k066"></a>发展扎根理论范畴 | [grad-grounded-theory](https://github.com/asgard-ai-platform/skills/blob/main/grad-grounded-theory/SKILL.md) · asgard-ai-platform | 加入反例，记录范畴改变或解释为何保留。 |
| <a id="k068"></a>在 Stata 中设定聚类回归 | [stata-regression](https://github.com/JonasWeinert/EconAgentSkills/blob/main/_skills/analysis/stata-regression/SKILL.md) · JonasWeinert | 按区县分配干预时，核对聚类层级与聚类数。 |
| <a id="k069"></a>使用 jamovi 比较组间差异 | [jamovi-analysis](https://github.com/yjm110517/jamovi-analysis/blob/main/SKILL.md) · yjm110517 · [许可待核实](SOURCE-REVIEW.md#unknown) | 独立两组均值为 3 和 5 时，第一组减第二组应为 −2。 |
| <a id="k071"></a>复核主题分析的主题图 | [thematic-analysis](https://github.com/keemanxp/thematic-analysis-skill/blob/main/thematic-analysis/SKILL.md) · keemanxp | 两个主题共用引文时，说明各自不同的核心概念。 |
| <a id="k075"></a>验证模型辅助文本分类 | [text-classification](https://github.com/scdenney/open-science-skills/blob/main/codex/text-classification/SKILL.md) · scdenney · [非商业限制](SOURCE-REVIEW.md#nc) | 95 个负例、5 个正例若全判为负，准确率 95%，正例召回率为零。 |
| <a id="k076"></a>分析政策文件中的话语 | [alterlab-social-science-methods](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/domain-specific/alterlab-social-science-methods/SKILL.md) · AlterLab-IEU | 对照两版政策语句，核查行动主体如何改变。 |
| <a id="k078"></a>拟合学校随机截距模型 | [lme4](https://github.com/LeoLin990405/r-analytics-skill/blob/main/sub-skills/r-ml/r-ml-frameworks/lme4/SKILL.md) · LeoLin990405 · [MITNC-1.0](ACCESS.zh-CN.md#license-k078) | 线性模型中学校方差为 1、残差方差为 3，组内相关应为 .25。 |
| <a id="k079"></a>比较潜在剖面方案 | [lpa-agent](https://github.com/chelsea-homann/siop_2026_llm_master_tutorial/blob/main/boundaries/lpa-boundaries/SKILL.md) · chelsea-homann · [许可待核实](SOURCE-REVIEW.md#unknown) | 最低 BIC 方案含极小类别时，先检查分类稳定性。 |
| <a id="k080"></a>复核逆方差加权合并 | [meta-analysis](https://github.com/radarist/structured-analytic-skills/blob/main/skills/meta-analysis/SKILL.md) · radarist | 两个独立估计 .2 与 .6 方差相同，固定效应合并值应为 .4。 |
| <a id="k087"></a>仅用合成检验值复核衍生变量公式 | [lab-result-interpreter](https://github.com/healthvietnam/healthvietnam.com/blob/main/skills/lab-result-interpreter/SKILL.md) · Health Vietnam | 单位和舍入结果是否与[独立复算](ISSUE-2-REVIEW.md)一致？不用于临床解读。 |
| <a id="k088"></a>核查复杂抽样的加权估计与方差方法 | [alterlab-survey-analysis](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/ef837de0630953922228d16e20f41ca160a8c187/skills/social-science-workflow/alterlab-survey-analysis/SKILL.md) · AlterLab-IEU · [限定用途](CANDIDATE-REVIEW-2026-12-22.md#survey) | 响应 0、1、1、0，权重 1、3、4、2，加权均值应为 0.70。另查提供方复制权重方法。不涵盖完整 PISA 分析流程。 |
| <a id="k089"></a>辅助 CFA 拟合报告与单因子 omega 核算 | [alterlab-sem-psychometrics](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/ef837de0630953922228d16e20f41ca160a8c187/skills/social-science-workflow/alterlab-sem-psychometrics/SKILL.md) · AlterLab-IEU · [限定用途](CANDIDATE-REVIEW-2026-12-22.md#sem) | 标准化载荷均为 0.8 的三个题项，残差独立时 omega 约为 0.842105；分别拟合各组不能证明测量不变性。 |

<a id="s05"></a>

### 05 图形与可视化

| 任务 | 技能 · 来源 | 如何核查 |
|---|---|---|
| <a id="k038"></a>绘制效应量和不确定性 | [scientific-visualization](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-visualization/SKILL.md) · K-Dense-AI | 从源数据复核一组区间端点并确认区间类型。 |
| <a id="k039"></a>定制多面板图 | [matplotlib](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/matplotlib/SKILL.md) · K-Dense-AI | 解释组间差异前，核对各面板坐标轴范围。 |
| <a id="k040"></a>比较各组分布 | [seaborn](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/seaborn/SKILL.md) · K-Dense-AI | 核实误差线含义及重复测量的处理方式。 |
| <a id="k041"></a>制作无障碍 ggplot2 图形 | [accessible-visualization](https://github.com/BioDataSage/yesand/blob/main/.posit/assistant/skills/accessible-visualization/SKILL.md) · BioDataSage | 转为灰度后，两组仍能靠标签或形状区分。 |


<a id="s06"></a>

### 06 证据评价与同行评议

| 任务 | 技能 · 来源 | 如何核查 |
|---|---|---|
| <a id="k042"></a>审查研究的因果主张 | [scientific-critical-thinking](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-critical-thinking/SKILL.md) · K-Dense-AI | 对单组前后测设计，是否指出自然发展可能影响结果？ |
| <a id="k043"></a>对获准使用的稿件整理评审意见 | [peer-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/peer-review/SKILL.md) · K-Dense-AI | 逐条定位主要批评对应的原句或表格。 |
| <a id="k044"></a>审阅学生福祉课程材料 | [panel-review](https://github.com/GarethManning/education-agent-skills/blob/main/skills/professional-learning/panel-review/SKILL.md) · GarethManning | 询问评审者身份，七个模拟角色不能算七名独立专家。 |
| <a id="k045"></a>逐项映射报告规范与稿件证据 | [check-reporting](https://github.com/Aperivue/medsci-skills/blob/main/skills/check-reporting/SKILL.md) · Aperivue | 删去缺失数据处理方法，应标为未报告，不补造做法。 |
| <a id="k081"></a>审查因果识别主张 | [aer-identification](https://github.com/brycewang-stanford/AER-Skills/blob/main/skills/aer-identification/SKILL.md) · brycewang-stanford | 加入只影响干预学校的同期政策，评估其对识别的威胁。 |
| <a id="k083"></a>使用 AMSTAR 2 评价干预综述 | [amstar2-review-appraisal](https://github.com/radarist/structured-analytic-skills/blob/main/skills/amstar2-review-appraisal/SKILL.md) · radarist | 设置一处关键缺陷，应说明领域依据和信心判断，避免简单加总。 |

<a id="s07"></a>

### 07 写作与投稿

| 任务 | 技能 · 来源 | 如何核查 |
|---|---|---|
| <a id="k046"></a>依据给定材料起草论文章节 | [science-research-writing](https://github.com/Yila-AI/awesome-research-skills/blob/main/skills/science-research-writing/SKILL.md) · Yila-AI | 逐项核对样本量所属的研究和分析。 |
| <a id="k047"></a>核对稿件中的证据 | [scientific-writing](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-writing/SKILL.md) · K-Dense-AI | 检查探索性结果是否明确标注。 |
| <a id="k048"></a>翻译或润色学术文本 | [sci-ssci-polishing](https://github.com/Yila-AI/awesome-research-skills/blob/main/skills/sci-ssci-polishing/SKILL.md) · Yila-AI | 检查相关关系是否被改写成因果关系。 |
| <a id="k049"></a>编辑 Word 稿件 | [docx](https://github.com/anthropics/skills/blob/main/skills/docx/SKILL.md) · anthropics | 重新打开文档，检查交叉引用编号与表注。 |
| <a id="k050"></a>按投稿要求排版 | [venue-templates](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/venue-templates/SKILL.md) · K-Dense-AI | 对照最新作者指南检查摘要字数。 |
| <a id="k051"></a>核查统计结果报告 | [stats-reporting-audit](https://github.com/Boom5426/Nature-Paper-Skills/blob/main/skills/core/stats-reporting-audit/SKILL.md) · Boom5426 | 给出 30 人和 90 次观测，报告应区分两者及分析单位。 |
| <a id="k058"></a>报告应用心理学间接效应 | [joap-data-analysis](https://github.com/brycewang-stanford/awesome-journal-skills/blob/main/Journal-of-Applied-Psychology-Skills/skills/joap-data-analysis/SKILL.md) · brycewang-stanford | 在线性模型下，非标准化路径 .5 与 .4 的乘积应为 .20，另核对间接效应区间。 |
| <a id="k067"></a>报告多案例研究选案逻辑 | [nbr-qualitative-case](https://github.com/brycewang-stanford/awesome-journal-skills/blob/main/Nankai-Business-Review-Skills/skills/nbr-qualitative-case/SKILL.md) · brycewang-stanford | 移除一个对照案例，重新判断哪些跨案例主张仍成立。 |
| <a id="k070"></a>检查心理学投稿材料 | [joap-submission](https://github.com/brycewang-stanford/Awesome-Journal-Skills/blob/main/Journal-of-Applied-Psychology-Skills/skills/joap-submission/SKILL.md) · brycewang-stanford | 在匿名附录中插入作者名，投稿前应能发现。 |

<a id="s08"></a>

### 08 学术报告与海报

| 任务 | 技能 · 来源 | 如何核查 |
|---|---|---|
| <a id="k052"></a>把研究结果整理成学术报告 | [research-presentation](https://github.com/Yila-AI/awesome-research-skills/blob/main/skills/research-presentation/SKILL.md) · Yila-AI | 幻灯片是否保留了亚组限定条件和不确定性？ |
| <a id="k053"></a>编排限时学术报告 | [scientific-slides](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-slides/SKILL.md) · K-Dense-AI | 完整试讲计时，预留解释不确定性的时间。 |
| <a id="k054"></a>制作 LaTeX 学术海报 | [latex-posters](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/latex-posters/SKILL.md) · K-Dense-AI | 按预定印刷尺寸检查最小图注是否清晰。 |
| <a id="k055"></a>修改已有幻灯片 | [pptx](https://github.com/anthropics/skills/blob/main/skills/pptx/SKILL.md) · anthropics | 渲染后核对标签、单位和被截断的文字。 |
| <a id="k073"></a>向学校解释研究估计值 | [science-communication](https://github.com/DAAF-Contribution-Community/daaf/blob/main/.claude/skills/science-communication/SKILL.md) · DAAF-Contribution-Community · [仓库许可](SOURCE-REVIEW.md#daaf) | 40% 到 45% 应写为增加 5 个百分点，并交代分母。 |

## 目录如何维护

[关于 Epistely](ABOUT.md) · [收录标准](CRITERIA.md) · [分类规则](CLASSIFICATION.md) · [早期检索记录](SEARCH.md) · [学科专项检索](DISCOVERY.md) · [后续计划](ROADMAP.md)

欢迎用中文或英文[反馈失效链接或改进核查方法](CONTRIBUTING.md)。反馈失效链接时，提供技能名称和原网址即可。

[v1.7.0 更新记录](CHANGELOG.md) · 仓库原创内容采用 [MIT 许可](LICENSE)，外部项目遵循各自的许可条款。
