# Awesome AI Research Skills

**Epistely · 知弦**　 /　[English](README.md) · 简体中文

按科研任务查找 AI 智能体技能。每条链接直达作者的技能说明，并附一项可以自己动手完成的输出核查。

[项目定位](ABOUT.md) · [分类规则](CLASSIFICATION.md) · [收录标准](CRITERIA.md) · [推荐技能](CONTRIBUTING.md) · [更新记录](CHANGELOG.md)

> **v1.0.0 · 30 项技能 · 4 个来源仓库**  
> 本版于 2026 年 12 月 19 日核对上游说明，未运行所列技能。核查方法由知弦提出。链接指向上游维护中的版本。

## 先试一个小例子

一项研究招募了 240 名学生，其中 198 人完成后测。连续三次提取的后测人数都是 240。三次结果完全一致，也都错了。

用 [PDF 技能](#s03)定位原表，在编码表中分别记录招募人数和后测人数，并为每个值保留页码和行名。分析时再[核对模型实际使用的样本量](#s04)。

## 按任务浏览

[01 选题与研究计划](#s01) · [02 文献检索与引文](#s02) · [03 数据整理与复现](#s03) · [04 统计分析与建模](#s04) · [05 图形与可视化](#s05) · [06 证据评价与同行评议](#s06) · [07 写作与投稿](#s07) · [08 学术报告与海报](#s08)

使用前请查阅技能说明、脚本、权限、服务费用及许可。建议先用合成数据试验。分享研究记录或保密稿件前，先确认授权范围。

<a id="s01"></a>

### 01 选题与研究计划

| 任务 | 技能 · 来源 | 如何核查 |
|---|---|---|
| 提出多个研究思路 | [scientific-brainstorming](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-brainstorming/SKILL.md) · K-Dense-AI | 如果拿不到预设数据，哪些思路仍可实施？ |
| 构造竞争性假设 | [hypothesis-generation](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/hypothesis-generation/SKILL.md) · K-Dense-AI | 写出一个能区分两种解释的观测结果。 |
| 拟定项目申请书 | [research-grants](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/research-grants/SKILL.md) · K-Dense-AI | 对照当期指南，核实各项任务和预算是否符合要求。 |

<a id="s02"></a>

### 02 文献检索与引文

| 任务 | 技能 · 来源 | 如何核查 |
|---|---|---|
| 查找支持某项主张的证据 | [research-lookup](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/research-lookup/SKILL.md) · K-Dense-AI | 回读原文，确认研究对象的年龄范围一致。 |
| 制订综述计划并记录检索过程 | [literature-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/literature-review/SKILL.md) · K-Dense-AI | 用保存的检索式能否找回一篇已知符合条件的论文？ |
| 查找文献并导出引文记录 | [citation-management](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/citation-management/SKILL.md) · K-Dense-AI | 对照出版社页面核对 DOI、题名和年份。 |

<a id="s03"></a>

### 03 数据整理与复现

| 任务 | 技能 · 来源 | 如何核查 |
|---|---|---|
| 从论文提取表格 | [pdf](https://github.com/anthropics/skills/blob/main/skills/pdf/SKILL.md) · anthropics | 对照原页检查合并表头、负号和脚注。 |
| 整理研究编码表 | [xlsx](https://github.com/anthropics/skills/blob/main/skills/xlsx/SKILL.md) · anthropics | 确认缺失分数没有被填成零。 |
| 初查去标识化数据 | [exploratory-data-analysis](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/exploratory-data-analysis/SKILL.md) · K-Dense-AI | 将 999 等特殊编码转为缺失值前后，核对缺失数。 |
| 创建可复现分析笔记本 | [jupyter-notebook](https://github.com/openai/skills/blob/main/skills/.curated/jupyter-notebook/SKILL.md) · openai | 重启内核并顺序运行全部单元格，估计值是否一致？ |

<a id="s04"></a>

### 04 统计分析与建模

| 任务 | 技能 · 来源 | 如何核查 |
|---|---|---|
| 选择检验并检查假设 | [statistical-analysis](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/statistical-analysis/SKILL.md) · K-Dense-AI | 学生嵌套在学校中，分析如何处理聚类？ |
| 用 Python 拟合回归模型 | [statsmodels](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/statsmodels/SKILL.md) · K-Dense-AI | 核对模型实际样本量与按规则排除后的记录数。 |
| 拟合贝叶斯多层模型 | [pymc](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/pymc/SKILL.md) · K-Dense-AI | 检查发散并按组比较后验预测和观测结果。 |
| 评估预测模型 | [scikit-learn](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scikit-learn/SKILL.md) · K-Dense-AI | 预测新学校时，确认训练集与测试集没有共同学校。 |
| 解释单次模型预测 | [shap](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/shap/SKILL.md) · K-Dense-AI | 在指定输出尺度上，基线值和各项贡献之和能否还原预测值？ |
| 构建科研合作网络 | [networkx](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/networkx/SKILL.md) · K-Dense-AI | 一篇三人合著论文在空的无向网络中是否形成三条边？ |

<a id="s05"></a>

### 05 图形与可视化

| 任务 | 技能 · 来源 | 如何核查 |
|---|---|---|
| 绘制效应量和不确定性 | [scientific-visualization](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-visualization/SKILL.md) · K-Dense-AI | 从源数据复核一组区间端点并确认区间类型。 |
| 定制多面板图 | [matplotlib](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/matplotlib/SKILL.md) · K-Dense-AI | 解释组间差异前，核对各面板坐标轴范围。 |
| 比较各组分布 | [seaborn](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/seaborn/SKILL.md) · K-Dense-AI | 核实误差线含义及重复测量的处理方式。 |

<a id="s06"></a>

### 06 证据评价与同行评议

| 任务 | 技能 · 来源 | 如何核查 |
|---|---|---|
| 审查研究的因果主张 | [scientific-critical-thinking](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-critical-thinking/SKILL.md) · K-Dense-AI | 对单组前后测设计，是否指出自然发展可能影响结果？ |
| 对获准使用的稿件整理评审意见 | [peer-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/peer-review/SKILL.md) · K-Dense-AI | 逐条定位主要批评对应的原句或表格。 |

<a id="s07"></a>

### 07 写作与投稿

| 任务 | 技能 · 来源 | 如何核查 |
|---|---|---|
| 依据给定材料起草论文章节 | [science-research-writing](https://github.com/Yila-AI/awesome-research-skills/blob/main/skills/science-research-writing/SKILL.md) · Yila-AI | 逐项核对样本量所属的研究和分析。 |
| 核对稿件中的证据 | [scientific-writing](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-writing/SKILL.md) · K-Dense-AI | 检查探索性结果是否明确标注。 |
| 翻译或润色学术文本 | [sci-ssci-polishing](https://github.com/Yila-AI/awesome-research-skills/blob/main/skills/sci-ssci-polishing/SKILL.md) · Yila-AI | 检查相关关系是否被改写成因果关系。 |
| 编辑 Word 稿件 | [docx](https://github.com/anthropics/skills/blob/main/skills/docx/SKILL.md) · anthropics | 重新打开文档，检查交叉引用编号与表注。 |
| 按投稿要求排版 | [venue-templates](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/venue-templates/SKILL.md) · K-Dense-AI | 对照最新作者指南检查摘要字数。 |

<a id="s08"></a>

### 08 学术报告与海报

| 任务 | 技能 · 来源 | 如何核查 |
|---|---|---|
| 把研究结果整理成学术报告 | [research-presentation](https://github.com/Yila-AI/awesome-research-skills/blob/main/skills/research-presentation/SKILL.md) · Yila-AI | 幻灯片是否保留了亚组限定条件和不确定性？ |
| 编排限时学术报告 | [scientific-slides](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-slides/SKILL.md) · K-Dense-AI | 完整试讲计时，预留解释不确定性的时间。 |
| 制作 LaTeX 学术海报 | [latex-posters](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/latex-posters/SKILL.md) · K-Dense-AI | 按预定印刷尺寸检查最小图注是否清晰。 |
| 修改已有幻灯片 | [pptx](https://github.com/anthropics/skills/blob/main/skills/pptx/SKILL.md) · anthropics | 渲染后核对标签、单位和被截断的文字。 |

## 一起维护目录

发现链接迁移、有更好的核查办法，或希望补充某项科研任务？请按[贡献指南](CONTRIBUTING.md)提交建议，中英文均可。

[MIT 许可](LICENSE)适用于本仓库原创内容。外部项目各自保留其许可条款。

