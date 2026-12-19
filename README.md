# Awesome AI Research Skills

**Epistely · 知弦**　 /　English · [简体中文](README.zh-CN.md)

Find an AI agent skill for a research task and see how to check its output. Each entry links directly to the author’s instructions and pairs them with a check you can perform yourself.

[About](ABOUT.md) · [Classification](CLASSIFICATION.md) · [Selection criteria](CRITERIA.md) · [Suggest a skill](CONTRIBUTING.md) · [Changes](CHANGELOG.md)

> **v1.0.0 · 30 skills · 4 repositories**  
> Upstream descriptions checked on 19 December 2026. No listed skill was executed for this edition. The checks are suggestions from Epistely. Links follow upstream changes.

## Try one small check

A study recruited 240 pupils. Only 198 completed the post-test. Three extraction runs give 240 for the post-test sample. All three agree. All three are wrong.

Use [PDF](#s03) to locate the source table. In your coding sheet, keep recruitment and post-test counts in separate fields. Record the page and row for each value. Before analysis, [check the model sample](#s04) separately.

## Browse by task

[01 Questions and proposals](#s01) · [02 Literature and citations](#s02) · [03 Data and reproducibility](#s03) · [04 Statistics and modelling](#s04) · [05 Figures and visualisation](#s05) · [06 Appraisal and peer review](#s06) · [07 Writing and submission](#s07) · [08 Talks and posters](#s08)

Before using a skill, inspect its instructions, scripts, permissions, service charges and licence. Start with synthetic inputs. Check authorisation before sharing research records or confidential manuscripts.

<a id="s01"></a>

### 01 Questions and proposals

| Task | Skill · Source | Check the output |
|---|---|---|
| Generate competing research ideas | [scientific-brainstorming](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-brainstorming/SKILL.md) · K-Dense-AI | Which idea survives if the assumed dataset is unavailable? |
| Develop rival hypotheses | [hypothesis-generation](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/hypothesis-generation/SKILL.md) · K-Dense-AI | Name an observation that distinguishes two explanations. |
| Outline a funding proposal | [research-grants](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/research-grants/SKILL.md) · K-Dense-AI | Match each work package to the actual call and budget rules. |

<a id="s02"></a>

### 02 Literature and citations

| Task | Skill · Source | Check the output |
|---|---|---|
| Find evidence for a specific claim | [research-lookup](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/research-lookup/SKILL.md) · K-Dense-AI | Read the source passage. Does it cover the same age group? |
| Plan a review and document searches | [literature-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/literature-review/SKILL.md) · K-Dense-AI | Can the saved query retrieve a known eligible paper? |
| Resolve references and export citation records | [citation-management](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/citation-management/SKILL.md) · K-Dense-AI | Match the DOI, title and year to the publisher record. |

<a id="s03"></a>

### 03 Data and reproducibility

| Task | Skill · Source | Check the output |
|---|---|---|
| Read a table from a paper | [pdf](https://github.com/anthropics/skills/blob/main/skills/pdf/SKILL.md) · anthropics | Compare a merged header, a minus sign and a footnote with the page image. |
| Organise a study coding sheet | [xlsx](https://github.com/anthropics/skills/blob/main/skills/xlsx/SKILL.md) · anthropics | Check that missing scores remain distinct from zero. |
| Inspect a de-identified data file | [exploratory-data-analysis](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/exploratory-data-analysis/SKILL.md) · K-Dense-AI | Compare missing counts before and after recoding sentinel values such as 999. |
| Build a notebook for a reproducible analysis | [jupyter-notebook](https://github.com/openai/skills/blob/main/skills/.curated/jupyter-notebook/SKILL.md) · openai | Restart the kernel and run every cell in order. Do the estimates match? |

<a id="s04"></a>

### 04 Statistics and modelling

| Task | Skill · Source | Check the output |
|---|---|---|
| Choose a test and examine assumptions | [statistical-analysis](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/statistical-analysis/SKILL.md) · K-Dense-AI | For pupils nested in schools, how is clustering handled? |
| Fit a regression model in Python | [statsmodels](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/statsmodels/SKILL.md) · K-Dense-AI | Compare the fitted sample size with the count after exclusions. |
| Fit a Bayesian multilevel model | [pymc](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/pymc/SKILL.md) · K-Dense-AI | Inspect divergences and compare posterior predictions with observed groups. |
| Evaluate a prediction model | [scikit-learn](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scikit-learn/SKILL.md) · K-Dense-AI | For prediction in new schools, check that no school occurs in both partitions. |
| Interpret a model prediction | [shap](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/shap/SKILL.md) · K-Dense-AI | On the stated output scale, do baseline and contributions reconstruct the prediction? |
| Construct a collaboration network | [networkx](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/networkx/SKILL.md) · K-Dense-AI | For a paper with three authors, check how many undirected ties it adds. |

<a id="s05"></a>

### 05 Figures and visualisation

| Task | Skill · Source | Check the output |
|---|---|---|
| Plot effects and uncertainty | [scientific-visualization](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-visualization/SKILL.md) · K-Dense-AI | Check one interval against the source data and identify the interval type. |
| Customise a multi-panel figure | [matplotlib](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/matplotlib/SKILL.md) · K-Dense-AI | Compare axis limits across panels before interpreting group differences. |
| Compare distributions across groups | [seaborn](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/seaborn/SKILL.md) · K-Dense-AI | Check what the plotted error bars represent and how repeated measures were treated. |

<a id="s06"></a>

### 06 Appraisal and peer review

| Task | Skill · Source | Check the output |
|---|---|---|
| Examine a study’s causal claims | [scientific-critical-thinking](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-critical-thinking/SKILL.md) · K-Dense-AI | Does the critique identify maturation in a single-group pre–post design? |
| Structure feedback on an authorised draft | [peer-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/peer-review/SKILL.md) · K-Dense-AI | Locate the sentence or table behind each major criticism. |

<a id="s07"></a>

### 07 Writing and submission

| Task | Skill · Source | Check the output |
|---|---|---|
| Draft a section from supplied materials | [science-research-writing](https://github.com/Yila-AI/awesome-research-skills/blob/main/skills/science-research-writing/SKILL.md) · Yila-AI | Trace each sample size to the correct study and analysis. |
| Audit the evidence behind a draft | [scientific-writing](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-writing/SKILL.md) · K-Dense-AI | Check whether exploratory outcomes are labelled as exploratory. |
| Translate or edit academic prose | [sci-ssci-polishing](https://github.com/Yila-AI/awesome-research-skills/blob/main/skills/sci-ssci-polishing/SKILL.md) · Yila-AI | Check that an association has not become a causal effect. |
| Edit a Word manuscript | [docx](https://github.com/anthropics/skills/blob/main/skills/docx/SKILL.md) · anthropics | Reopen the file and check numbered references and table notes. |
| Format a manuscript for a venue | [venue-templates](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/venue-templates/SKILL.md) · K-Dense-AI | Compare the abstract length with the current author instructions. |

<a id="s08"></a>

### 08 Talks and posters

| Task | Skill · Source | Check the output |
|---|---|---|
| Turn findings into a research talk | [research-presentation](https://github.com/Yila-AI/awesome-research-skills/blob/main/skills/research-presentation/SKILL.md) · Yila-AI | Does the slide retain the subgroup restriction and uncertainty? |
| Plan a timed conference talk | [scientific-slides](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-slides/SKILL.md) · K-Dense-AI | Time a rehearsal including the explanation of uncertainty. |
| Prepare a conference poster | [latex-posters](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/latex-posters/SKILL.md) · K-Dense-AI | Read the smallest caption at the intended print size. |
| Revise an existing slide deck | [pptx](https://github.com/anthropics/skills/blob/main/skills/pptx/SKILL.md) · anthropics | Render the slides and compare labels, units and clipped text with the original. |

## Keep the list useful

Found a moved file, a better check or a missing research task? [Send a suggestion](CONTRIBUTING.md). We welcome reports in English or Chinese.

The [MIT licence](LICENSE) covers original repository content. Linked projects retain their own terms.

