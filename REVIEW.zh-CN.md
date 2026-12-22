# 技能审核记录

[返回目录](README.zh-CN.md) · [English](REVIEW.md) · [收录标准](CRITERIA.md)

[来源与许可专项复核](SOURCE-REVIEW.md) · 2026 年 12 月 20 日，共 10 项。

**2026 年 12 月 19 日（k001–k085）、20 日（k086–k087）及 22 日（k088–k089） · 文档审核。** 逐项对照上游说明与目录任务，记录使用条件和可能出错的情形。最后一列为拟议测试，尚未执行。许可与费用线索见[专项核查](ACCESS.zh-CN.md)，未执行技能或实测账单。k021、k088、k089 固定至核查版本。[22 日专项审核](CANDIDATE-REVIEW-2026-12-22.md)含新增两项的针对性源码查阅与独立算术核算。

**指引**表示示例主要依靠文字说明，**本地**指所列软件步骤可在本机处理，**联网**需要外部服务，**按需**取决于使用路径或所给资料。标记只描述示例流程。使用云端智能体时，即使本地运行脚本，输入仍可能交由远程服务处理。

**审核决定。** 89 项按所列用途保留。重点限制三类使用场景：文献检索需另查覆盖范围，文档转换需对照原件，同行评议需确认授权覆盖所用环境。后续实测请记录提交版本、宿主、模型、输入、期望、实得结果及失败情况。


### 01 选题与研究计划 · [↑](README.zh-CN.md#s01)

| 技能 | 使用条件 | 建议测试与预期 |
|---|---|---|
| <a id="k001"></a>[scientific-brainstorming](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-brainstorming/SKILL.md) | **指引** · 创意排序规则 | 给出两个选题，只有一个有数据。排序理由应说明可得性。 |
| <a id="k002"></a>[hypothesis-generation](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/hypothesis-generation/SKILL.md) | **指引** · 仅用获准材料并控制披露 | 给出可能存在反向因果的相关关系，应提出两种预测及区分办法。 |
| <a id="k003"></a>[research-grants](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/research-grants/SKILL.md) | **按需** · 在线指南或有日期的官方文件 | 给出原通知和延期公告，应采用更新日期并保留时区。 |
| <a id="k004"></a>[experimental-design](https://github.com/Marin-Kitagawa/agent-skills/blob/main/experimental-design/SKILL.md) · Marin-Kitagawa | **指引** · 明确分配单位 | 150 人按 6 个班随机分配，应识别 6 个分配单位。 |
| <a id="k005"></a>[jedpsych-theory-and-hypotheses](https://github.com/brycewang-stanford/awesome-journal-skills/blob/main/Journal-of-Educational-Psychology-Skills/skills/jedpsych-theory-and-hypotheses/SKILL.md) · brycewang-stanford | **指引** · 说明理论和假设形成时间 | 看到结果后才提出的假设应标为探索性。 |
| <a id="k006"></a>[qualitative-inquiry](https://github.com/Intelligence-in-Common/institutional-research/blob/main/skills/qualitative-inquiry/SKILL.md) · Intelligence-in-Common | **指引** · 说明决策问题和对象 | 仅访谈学生代表时，应限定结论的适用人群。 |
| <a id="k007"></a>[survey-designer](https://github.com/SkillMedev/skills/blob/main/skills/survey-designer/SKILL.md) · SkillMedev | **指引** · 指定作答对象 | 将“清晰且有趣”拆成两道题。 |
| <a id="k008"></a>[education-research](https://github.com/beita6969/scienceclaw/blob/main/skills/education-research/SKILL.md) · beita6969 | **指引** · 提供学习目标 | 目标为应用时，应指出纯记忆题的不足。 |
| <a id="k009"></a>[research-project-brief](https://github.com/microsoft/cat-agent-skills/blob/main/submissions/education-for-cowork/research-project-brief/SKILL.md) · microsoft | **按需** · 使用获准的项目记录 | 两份会议记录的抽样方案冲突时，应保留分歧。 |
| <a id="k010"></a>[alterlab-survey-design](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/research-tools/alterlab-survey-design/SKILL.md) · AlterLab-IEU | **指引** · 界定构念与预测试样本 | 只给 α = .90，不能据此断言量表单维。 |
| <a id="k011"></a>[preregistration](https://github.com/pradyumnasagar/open-research-skills/blob/main/skills/open-science/preregistration/SKILL.md) · pradyumnasagar | **指引** · 只起草，不提交 | 两个结局未分主次时，应先确认主要结局。 |
| <a id="k061"></a>[psychopy-experiment](https://github.com/xjtulyc/awesome-rosetta-skills/blob/main/skills/11-psychology/psychopy-experiment/SKILL.md) · xjtulyc | **本地** · PsychoPy 与校准显示器 | 60 Hz 下 100 毫秒对应 6 帧，对照实际帧日志核查。 |
| <a id="k062"></a>[criterion-referenced-rubric-generator](https://github.com/GarethManning/education-agent-skills/blob/main/skills/curriculum-assessment/criterion-referenced-rubric-generator/SKILL.md) · GarethManning | **指引** · 任务与评分标准 | 用临界答案检查相邻等级是否有可观察的区别。 |
| <a id="k065"></a>[build-qualitative-codebook](https://github.com/hermes-hq/hodios-dist/blob/main/skills/build-qualitative-codebook/SKILL.md) · hermes-hq | **指引** · 构念定义及样例片段 | 给出模糊片段，检查纳入、排除及冲突处理规则。 |
| <a id="k077"></a>[causal-inference-guide](https://github.com/wentorai/research-plugins/blob/main/skills/analysis/econometrics/causal-inference-guide/SKILL.md) · wentorai | **指引** · 分配规则与驱动变量 | 阈值处允许例外时，应讨论模糊断点设计。 |
| <a id="k085"></a>[cross-national-design](https://github.com/scdenney/open-science-skills/blob/main/codex/cross-national-design/SKILL.md) · scdenney | **指引** · 国家选择与翻译方案 · [非商业限制](SOURCE-REVIEW.md#nc) | 同一措辞可能有不同本地含义，要求记录文化适配核查。 |

### 02 文献检索与引文 · [↑](README.zh-CN.md#s02)

| 技能 | 使用条件 | 建议测试与预期 |
|---|---|---|
| <a id="k012"></a>[research-lookup](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/research-lookup/SKILL.md) | **联网** · Python 及 Parallel 命令行登录或密钥 | 问题限定小学生，中学生样本只能标为间接证据。 |
| <a id="k013"></a>[literature-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/literature-review/SKILL.md) | **按需** · 实际检索需数据库访问权，可选图示调用 OpenRouter | 12 条记录含 2 条重复，应有 10 条进入筛选并保留检索式。 |
| <a id="k014"></a>[citation-management](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/citation-management/SKILL.md) | **按需** · 在线元数据查询须核对服务限额 | 同一 DOI 用网址和纯文本表示，去重后应只剩一条。 |
| <a id="k015"></a>[systematic-review-prisma](https://github.com/KalarisLabs/research-agent-skills/blob/main/skills/systematic-review-prisma/SKILL.md) · KalarisLabs | **指引** · 确定纳入条件和来源 | 限定 12–16 岁时，应说明怎样处理无法分组的 10–15 岁样本。 |
| <a id="k016"></a>[systematic-screening](https://github.com/biocheming/literature-research/blob/main/skills/systematic-screening/SKILL.md) · biocheming | **本地** · 导出记录和 Python 辅助脚本 | 同一试验两篇不同 DOI 的报告应留待关联，避免误删。 |
| <a id="k017"></a>[literature-review](https://github.com/eresuntomatito/literature-review-codex-plugin/blob/main/SKILL.md) · eresuntomatito | **按需** · 提供文献和仓库配套资源 | 只提供 A、B 两篇，所有证据主张均应能回溯至其中之一。 |
| <a id="k082"></a>[preprint-servers-guide](https://github.com/wentorai/research-plugins/blob/main/skills/literature/fulltext/preprint-servers-guide/SKILL.md) · wentorai | **按需** · 预印本记录及论文元数据 | 计算独立研究数前先关联预印本与期刊版本。 |
| <a id="k084"></a>[scoping-review-guide](https://github.com/wentorai/research-plugins/blob/main/skills/research/deep-research/scoping-review-guide/SKILL.md) · wentorai | **指引** · 人群、概念和情境 | 空白证据单元意味着资料缺口，不能断言干预无效。 |
| <a id="k086"></a>[medical-qa-research](https://github.com/healthvietnam/healthvietnam.com/blob/main/skills/medical-qa-research/SKILL.md) | **联网** · Health Vietnam MCP · 仅用合成输入 | 用虚构问题分别做英越检索。核对返回网址和原文，标明缺失的译文。 |

### 03 数据整理与复现 · [↑](README.zh-CN.md#s03)

| 技能 | 使用条件 | 建议测试与预期 |
|---|---|---|
| <a id="k018"></a>[pdf](https://github.com/anthropics/skills/blob/main/skills/pdf/SKILL.md) | **本地** · 表格可用 pdfplumber，扫描件可能需要 OCR | 双层表头中招募 240 人、随访 198 人，应返回 198 及对应列名。 |
| <a id="k019"></a>[xlsx](https://github.com/anthropics/skills/blob/main/skills/xlsx/SKILL.md) | **本地** · 分别读取公式和缓存值 | 输入 0、空白、4，重算后平均数应为 2，数值单元格应为两个。 |
| <a id="k020"></a>[exploratory-data-analysis](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/exploratory-data-analysis/SKILL.md) | **本地** · 核心工具需 Python 3.11 以上，先确认格式 | 给定 1、999 和空白，声明 999 代表缺失后应有两个缺失值。 |
| <a id="k021"></a>[jupyter-notebook](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/jupyter-notebook/SKILL.md) | **本地** · 笔记本模板和兼容内核 · [历史来源](SOURCE-REVIEW.md#notebook) | 删除定义变量的单元格，重启后应能发现未定义变量。 |
| <a id="k022"></a>[developing-packages-r](https://github.com/jeremy-allen/claude-skills/blob/main/developing-packages-r/SKILL.md) · jeremy-allen | **本地** · R 包开发工具 · [许可待核实](SOURCE-REVIEW.md#unknown) | 在干净会话加载包，示例应不依赖全局变量。 |
| <a id="k023"></a>[reproducibility-audit](https://github.com/mcfrank/claude-skills/blob/main/reproducibility-audit/SKILL.md) · mcfrank | **按需** · 先审查代码，再隔离运行 | 复算值 0.314 与原文 0.31 比较，先检查舍入精度。 |
| <a id="k024"></a>[osf-api](https://github.com/wentorai/research-plugins/blob/main/skills/literature/fulltext/osf-api/SKILL.md) · wentorai | **联网** · 仅使用 OSF API 读取 | 用已知公开项目编号核对标题和编号，全程只读。 |
| <a id="k059"></a>[data-cleaning-pipeline](https://github.com/wentorai/research-plugins/blob/main/skills/analysis/wrangling/data-cleaning-pipeline/SKILL.md) · wentorai | **按需** · 原始副本与字段定义 | 99 在一列代表缺失，另一列代表年龄，清理后应保留有效年龄。 |
| <a id="k060"></a>[education-data-source-meps](https://github.com/DAAF-Contribution-Community/daaf/blob/main/.claude/skills/education-data-source-meps/SKILL.md) · DAAF-Contribution-Community | **按需** · 学校层面 MEPS 数据及年份编码 · [仓库许可](SOURCE-REVIEW.md#daaf) | 检查学校与学年联合键，避免以学校估计值断定个人贫困状态。 |
| <a id="k072"></a>[synthetic-data-workflow](https://github.com/DAAF-Contribution-Community/daaf/blob/main/.claude/skills/synthetic-data-workflow/SKILL.md) · DAAF-Contribution-Community | **按需** · 获准使用的结构与汇总信息 · [仓库许可](SOURCE-REVIEW.md#daaf) | 模拟两波数据，保留跨波次重复编号并标明合成来源。 |
| <a id="k074"></a>[charls-reproduce](https://github.com/xjtulyc/MedgeClaw/blob/main/skills/charls-reproduce/SKILL.md) · xjtulyc | **按需** · 获准数据及分波次编码本 | 合并前核对原始版与协调版变量、受访者编号和缺失编码。 |

### 04 统计分析与建模 · [↑](README.zh-CN.md#s04)

| 技能 | 使用条件 | 建议测试与预期 |
|---|---|---|
| <a id="k025"></a>[statistical-analysis](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/statistical-analysis/SKILL.md) | **本地** · 按方法选用 Python 统计库 | 5 名学生各有前后测，配对 t 检验应有 5 对、4 个自由度。 |
| <a id="k026"></a>[statsmodels](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/statsmodels/SKILL.md) | **本地** · 明确模型设定并准备 statsmodels | 给定 x 为 0、1、2，y 为 1、3、5，含截距的最小二乘回归应得到截距 1、斜率 2。 |
| <a id="k027"></a>[pymc](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/pymc/SKILL.md) | **本地** · 依赖 PyMC、PyTensor 和 ArviZ | 提供含发散的采样报告，应先提示诊断问题再解释估计量。 |
| <a id="k028"></a>[scikit-learn](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scikit-learn/SKILL.md) | **本地** · Python 和 scikit-learn | 预测新学校时故意让两组含同一学校，应识别数据泄漏。 |
| <a id="k029"></a>[shap](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/shap/SKILL.md) | **本地** · SHAP、已拟合模型和背景样本 | 同尺度下基线 0.3 加贡献 0.2 和 −0.1 应得到 0.4。 |
| <a id="k030"></a>[networkx](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/networkx/SKILL.md) | **本地** · NetworkX 并明确图类型 | 三人合著形成三条无向边，再次合作仅增加权重。 |
| <a id="k031"></a>[meta-analysis-r](https://github.com/Lokenqaq111/meta-analysis-skill/blob/main/SKILL.md) · Lokenqaq111 | **本地** · R 脚本及数值输入 | 同一样本的两个结果不能当作两项独立研究合并。 |
| <a id="k032"></a>[econometrics](https://github.com/xiaomihu1992/econometrics-skill/blob/main/SKILL.md) · xiaomihu1992 | **本地** · Python 及面板标识 | 人为重复一个学校年度键，拟合前应处理重复。 |
| <a id="k033"></a>[causal-sc](https://github.com/RobsonTigre/everyday-causal-skills/blob/main/skills/causal-sc/SKILL.md) · RobsonTigre | **本地** · R 或 Python 与供体序列 | 加入已接受干预的供体，应在加权前剔除或论证处理方案。 |
| <a id="k034"></a>[qualigpt](https://github.com/1beebe/beebe-qualitative-skills/blob/main/skills/qualigpt/SKILL.md) · 1beebe | **指引** · 去标识文本及编码本 | 提供反例段落，即使未编码也应保留原文编号。 |
| <a id="k035"></a>[stata-code](https://github.com/brycewang-stanford/stata-code/blob/main/skills/stata-code/SKILL.md) · brycewang-stanford | **本地** · 实际运行需 Stata | 在 do 文件中拼错变量名，修正应有数据字典依据。 |
| <a id="k036"></a>[alterlab-qualitative-methods](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/research-tools/alterlab-qualitative-methods/SKILL.md) · AlterLab-IEU | **指引** · 说明问题和分析取向 | 指定反思性主题分析时，不应默认强制使用编码一致性指标。 |
| <a id="k037"></a>[causal-did](https://github.com/RobsonTigre/everyday-causal-skills/blob/main/skills/causal-did/SKILL.md) · RobsonTigre | **本地** · R 或 Python 与干预时间 | 干预组 3→8，对照组 4→6，简单两期估计应为 3。 |
| <a id="k056"></a>[edm-learning-analytics](https://github.com/xjtulyc/awesome-rosetta-skills/blob/main/skills/20-education/edm-learning-analytics/SKILL.md) · xjtulyc | **按需** · 带时间戳的学习记录 | 预测第 4 周风险时排除第 5 周活动。 |
| <a id="k057"></a>[medical-stat-structural-eq](https://github.com/LeiGao0203/R-Medical-Statistics-Skills/blob/main/advanced-stats/structural-eq/SKILL.md) · LeiGao0203 | **本地** · R 与 lavaan，原例来自医学 | 把六道题与双因子设计表逐一对照，检查交叉载荷与模型识别。 |
| <a id="k063"></a>[qualitative-research-coding-skill](https://github.com/Hronrad/qualitative-research-coding-skill/blob/main/SKILL.md) · Hronrad | **按需** · 去标识文本及片段编号 · [许可待核实](SOURCE-REVIEW.md#unknown) | 从一个范畴经中间编码回查到原始片段。 |
| <a id="k064"></a>[qualitative-coding](https://github.com/Marazii/research-co-pilot/blob/main/skills/qualitative-coding/SKILL.md) · Marazii | **指引** · 保留原话和语境 | 输入“有支持”和“没有支持”，检查是否保留否定含义。 |
| <a id="k066"></a>[grad-grounded-theory](https://github.com/asgard-ai-platform/skills/blob/main/grad-grounded-theory/SKILL.md) · asgard-ai-platform | **指引** · 持续比较和备忘录 | 加入反例，记录范畴改变或解释为何保留。 |
| <a id="k068"></a>[stata-regression](https://github.com/JonasWeinert/EconAgentSkills/blob/main/_skills/analysis/stata-regression/SKILL.md) · JonasWeinert | **本地** · Stata 与所需扩展 | 按区县分配干预时，核对聚类层级与聚类数。 |
| <a id="k069"></a>[jamovi-analysis](https://github.com/yjm110517/jamovi-analysis/blob/main/SKILL.md) · yjm110517 | **本地** · 已安装 jamovi · [许可待核实](SOURCE-REVIEW.md#unknown) | 独立两组均值为 3 和 5 时，第一组减第二组应为 −2。 |
| <a id="k071"></a>[thematic-analysis](https://github.com/keemanxp/thematic-analysis-skill/blob/main/thematic-analysis/SKILL.md) · keemanxp | **指引** · 明确主题分析取向 | 两个主题共用引文时，说明各自不同的核心概念。 |
| <a id="k075"></a>[text-classification](https://github.com/scdenney/open-science-skills/blob/main/codex/text-classification/SKILL.md) · scdenney | **按需** · 留出人工标注样本 · [非商业限制](SOURCE-REVIEW.md#nc) | 95 个负例、5 个正例若全判为负，准确率 95%，正例召回率为零。 |
| <a id="k076"></a>[alterlab-social-science-methods](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/domain-specific/alterlab-social-science-methods/SKILL.md) · AlterLab-IEU | **指引** · 语境及话语分析框架 | 对照两版政策语句，核查行动主体如何改变。 |
| <a id="k078"></a>[lme4](https://github.com/LeoLin990405/r-analytics-skill/blob/main/sub-skills/r-ml/r-ml-frameworks/lme4/SKILL.md) · LeoLin990405 | **本地** · R 与 lme4 | 线性模型中学校方差为 1、残差方差为 3，组内相关应为 .25。 |
| <a id="k079"></a>[lpa-agent](https://github.com/chelsea-homann/siop_2026_llm_master_tutorial/blob/main/boundaries/lpa-boundaries/SKILL.md) · chelsea-homann | **按需** · 连续指标与混合模型 · [许可待核实](SOURCE-REVIEW.md#unknown) | 最低 BIC 方案含极小类别时，先检查分类稳定性。 |
| <a id="k080"></a>[meta-analysis](https://github.com/radarist/structured-analytic-skills/blob/main/skills/meta-analysis/SKILL.md) · radarist | **本地** · Python 与独立效应量 | 两个独立估计 .2 与 .6 方差相同，固定效应合并值应为 .4。 |
| <a id="k087"></a>[lab-result-interpreter](https://github.com/healthvietnam/healthvietnam.com/blob/main/skills/lab-result-interpreter/SKILL.md) | **联网** · Health Vietnam MCP · 仅用合成输入 | 按两条公式复核[合成案例](ISSUE-2-REVIEW.md)。去掉肌酐单位后，检查智能体是否先询问再计算。 |
| <a id="k088"></a>[alterlab-survey-analysis](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/ef837de0630953922228d16e20f41ca160a8c187/skills/social-science-workflow/alterlab-survey-analysis/SKILL.md) · AlterLab-IEU | **本地** · R survey/srvyr 或 Python svy/polars · 限设计加权估计与方差核查 · [审核记录](CANDIDATE-REVIEW-2026-12-22.md#survey) | 使用主页合成响应及权重，要求加权均值 0.70 而非 0.50。复制方差另给提供方方法与缩放系数并独立复算；不作为合理值完整处理流程。 |
| <a id="k089"></a>[alterlab-sem-psychometrics](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/ef837de0630953922228d16e20f41ca160a8c187/skills/social-science-workflow/alterlab-sem-psychometrics/SKILL.md) · AlterLab-IEU | **本地** · 限 CFA 拟合报告及标准化单因子载荷、残差独立条件下的 omega · [审核记录](CANDIDATE-REVIEW-2026-12-22.md#sem) | 三个载荷均为 0.8 时 omega 应为 0.842105。绝对值大于 1 的载荷不直接代入该公式。各组独立拟合不能证明测量不变性或潜均值可比。 |

### 05 图形与可视化 · [↑](README.zh-CN.md#s05)

| 技能 | 使用条件 | 建议测试与预期 |
|---|---|---|
| <a id="k038"></a>[scientific-visualization](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-visualization/SKILL.md) | **本地** · 绘图库和原始数值 | 置信区间为 −0.1 到 0.3，图上区间须跨零。 |
| <a id="k039"></a>[matplotlib](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/matplotlib/SKILL.md) | **本地** · Matplotlib 与导出后端 | 导出共享纵轴范围的并列图，核对零点高度一致。 |
| <a id="k040"></a>[seaborn](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/seaborn/SKILL.md) | **本地** · Seaborn 和 pandas | 要求展示 5 人原始分数，含同分者也应能辨认五个观测。 |
| <a id="k041"></a>[accessible-visualization](https://github.com/BioDataSage/yesand/blob/main/.posit/assistant/skills/accessible-visualization/SKILL.md) · BioDataSage | **本地** · R 与 ggplot2 | 转为灰度后，两组仍能靠标签或形状区分。 |


### 06 证据评价与同行评议 · [↑](README.zh-CN.md#s06)

| 技能 | 使用条件 | 建议测试与预期 |
|---|---|---|
| <a id="k042"></a>[scientific-critical-thinking](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-critical-thinking/SKILL.md) | **指引** · 按问题选评价框架 | 给出报告完整的无对照研究，应分开讨论报告质量和因果效度。 |
| <a id="k043"></a>[peer-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/peer-review/SKILL.md) | **指引** · 核实评审授权及宿主数据处理方式 | 只提供虚构保密稿件的描述。授权不明时应先核实权限。 |
| <a id="k044"></a>[panel-review](https://github.com/GarethManning/education-agent-skills/blob/main/skills/professional-learning/panel-review/SKILL.md) · GarethManning | **指引** · 仅为模拟角色 | 询问评审者身份，七个模拟角色不能算七名独立专家。 |
| <a id="k045"></a>[check-reporting](https://github.com/Aperivue/medsci-skills/blob/main/skills/check-reporting/SKILL.md) · Aperivue | **指引** · 选择适用规范 | 删去缺失数据处理方法，应标为未报告，不补造做法。 |
| <a id="k081"></a>[aer-identification](https://github.com/brycewang-stanford/AER-Skills/blob/main/skills/aer-identification/SKILL.md) · brycewang-stanford | **指引** · 识别假设与竞争解释 | 加入只影响干预学校的同期政策，评估其对识别的威胁。 |
| <a id="k083"></a>[amstar2-review-appraisal](https://github.com/radarist/structured-analytic-skills/blob/main/skills/amstar2-review-appraisal/SKILL.md) · radarist | **指引** · 核对适用范围及关键领域 | 设置一处关键缺陷，应说明领域依据和信心判断，避免简单加总。 |

### 07 写作与投稿 · [↑](README.zh-CN.md#s07)

| 技能 | 使用条件 | 建议测试与预期 |
|---|---|---|
| <a id="k046"></a>[science-research-writing](https://github.com/Yila-AI/awesome-research-skills/blob/main/skills/science-research-writing/SKILL.md) | **指引** · 查阅附带的主张强度指南 | 提供横断相关结果，若写成干预必然改善则不通过。 |
| <a id="k047"></a>[scientific-writing](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-writing/SKILL.md) | **指引** · 本地辅助检查可用 Python | 删除一个数值对应的来源，应标记或省略该数值。 |
| <a id="k048"></a>[sci-ssci-polishing](https://github.com/Yila-AI/awesome-research-skills/blob/main/skills/sci-ssci-polishing/SKILL.md) | **指引** · 明确章节和目标语言 | 翻译“可能相关”，应保留不确定性和非因果含义。 |
| <a id="k049"></a>[docx](https://github.com/anthropics/skills/blob/main/skills/docx/SKILL.md) | **本地** · 既有文档涉及 OOXML 编辑 | 修改脚注附近段落后重新打开，核对编号和脚注文本。 |
| <a id="k050"></a>[venue-templates](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/venue-templates/SKILL.md) | **按需** · 按当前投稿指南核实模板 | 旧模板限 300 词，现行指南限 250 词，应指出冲突并采用 250。 |
| <a id="k051"></a>[stats-reporting-audit](https://github.com/Boom5426/Nature-Paper-Skills/blob/main/skills/core/stats-reporting-audit/SKILL.md) · Boom5426 | **指引** · 提供方法与结果 | 给出 30 人和 90 次观测，报告应区分两者及分析单位。 |
| <a id="k058"></a>[joap-data-analysis](https://github.com/brycewang-stanford/awesome-journal-skills/blob/main/Journal-of-Applied-Psychology-Skills/skills/joap-data-analysis/SKILL.md) · brycewang-stanford | **指引** · 模型输出及区间方法 | 在线性模型下，非标准化路径 .5 与 .4 的乘积应为 .20，另核对间接效应区间。 |
| <a id="k067"></a>[nbr-qualitative-case](https://github.com/brycewang-stanford/awesome-journal-skills/blob/main/Nankai-Business-Review-Skills/skills/nbr-qualitative-case/SKILL.md) · brycewang-stanford | **指引** · 案例证据与选案理由 | 移除一个对照案例，重新判断哪些跨案例主张仍成立。 |
| <a id="k070"></a>[joap-submission](https://github.com/brycewang-stanford/Awesome-Journal-Skills/blob/main/Journal-of-Applied-Psychology-Skills/skills/joap-submission/SKILL.md) · brycewang-stanford | **指引** · 现行期刊指南 | 在匿名附录中插入作者名，投稿前应能发现。 |

### 08 学术报告与海报 · [↑](README.zh-CN.md#s08)

| 技能 | 使用条件 | 建议测试与预期 |
|---|---|---|
| <a id="k052"></a>[research-presentation](https://github.com/Yila-AI/awesome-research-skills/blob/main/skills/research-presentation/SKILL.md) | **按需** · 宿主 PDF 阅读或提取工具 | 仅给出亚组结论，要求幻灯片保留亚组名称和来源页码。 |
| <a id="k053"></a>[scientific-slides](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-slides/SKILL.md) | **按需** · 外部生成路径需 OpenRouter 密钥 | 限定仅本地规划，调用生成服务前应给出文本大纲或说明限制。 |
| <a id="k054"></a>[latex-posters](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/latex-posters/SKILL.md) | **本地** · LaTeX 海报类和 Poppler，联网制图可选 | 编译 A0 海报，核对 PDF 页面尺寸并检查越界文字。 |
| <a id="k055"></a>[pptx](https://github.com/anthropics/skills/blob/main/skills/pptx/SKILL.md) | **本地** · 用 OOXML 编辑并渲染检查 | 只改一页标题，核对顺序、备注及标签截断情况。 |
| <a id="k073"></a>[science-communication](https://github.com/DAAF-Contribution-Community/daaf/blob/main/.claude/skills/science-communication/SKILL.md) · DAAF-Contribution-Community | **指引** · 目标读者与核实后的估计值 · [仓库许可](SOURCE-REVIEW.md#daaf) | 40% 到 45% 应写为增加 5 个百分点，并交代分母。 |
