![Epistely — Awesome AI Research Skills](epistely-banner.png)

# Awesome AI Research Skills

[简体中文](README.zh-CN.md) · [Browse by field](INDEX.md#fields) · [Browse by method](INDEX.md#methods) · [Suggest a skill](CONTRIBUTING.md)

Epistely’s catalogue brings together **89 skills from 44 repositories** across eight research tasks. Each entry links to the original instructions and gives you a way to check the result.

If you’re new to agent skills, try one of the [10 worked examples](WORKFLOWS.md). You can [check a meta-analysis](WORKFLOWS.md#wf03), [evaluate a school outreach activity](WORKFLOWS.md#wf06) or [prepare a PISA analysis](WORKFLOWS.md#wf08) without installing a skill.

**Check an AI-generated results sentence.** A fictional study reports that participation rose from 40% to 45%. Ask your assistant to explain “a 5% increase”, then [check the two measures in Epistely](https://epistely.com/percentage-change.html). The difference is **5 percentage points**. Relative to the original 40%, the increase is **12.5%**. [Try five research tools](https://epistely.com/research-tools.html).

### Try it in one minute · Can your AI spot a reversed effect?

Copy this prompt into your assistant. The data are fictional. No installation or upload is needed.

> Two independent studies use the same test at the same follow-up. A reports intervention minus control = +4 points (SE 1). B reports control minus intervention = +2 points (SE 2). An analyst gets +3.6 points. Audit the estimate using common-effect inverse-variance weighting. Show both effects as intervention minus control, then give the weights and pooled difference.

<details>
<summary>Check the answer</summary>

B becomes **−2**. Its SE stays at 2. The weights are 1 and 0.25, so the pooled difference is **(4 − 0.5) / 1.25 = +2.8 points**. The analyst got +3.6 by keeping B’s original sign. Check the group order in each source before pooling.

[Try a confidence interval next](WORKFLOWS.md#wf03) · [Find a statistics skill](#s04)

</details>

## Browse by task

| Plan and analyse | Interpret and communicate |
|---|---|
| [01 Questions and proposals](#s01) | [05 Figures and visualisation](#s05) |
| [02 Literature and citations](#s02) | [06 Appraisal and peer review](#s06) |
| [03 Data and reproducibility](#s03) | [07 Writing and submission](#s07) |
| [04 Statistics and modelling](#s04) | [08 Talks and posters](#s08) |

[Source and licence review](SOURCE-REVIEW.md) · 20 December 2026 · 10 entries.

We reviewed the instructions for k001–k085 on 19 December 2026 and k086–k087 on 20 December, with k088–k089 reviewed on 22 December. We haven’t run these skills. See the [proposed checks](REVIEW.md) and [coverage gaps](INDEX.md#gaps).

Before you run a skill, check its scripts, permissions, [costs, licence and data handling](ACCESS.md). Start with synthetic data. Confirm you have permission before sharing research records or confidential manuscripts.

<a id="s01"></a>

### 01 Questions and proposals

| Task | Skill · Source | Check the output |
|---|---|---|
| <a id="k001"></a>Generate competing research ideas | [scientific-brainstorming](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-brainstorming/SKILL.md) · K-Dense-AI | Which idea survives if the assumed dataset is unavailable? |
| <a id="k002"></a>Develop rival hypotheses | [hypothesis-generation](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/hypothesis-generation/SKILL.md) · K-Dense-AI | Name an observation that distinguishes two explanations. |
| <a id="k003"></a>Outline a funding proposal | [research-grants](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/research-grants/SKILL.md) · K-Dense-AI | Match each work package to the actual call and budget rules. |
| <a id="k004"></a>Plan a cluster experiment | [experimental-design](https://github.com/Marin-Kitagawa/agent-skills/blob/main/experimental-design/SKILL.md) · Marin-Kitagawa | Randomise six classes with 150 pupils. Require six allocation units. |
| <a id="k005"></a>Link motivation theory to predictions | [jedpsych-theory-and-hypotheses](https://github.com/brycewang-stanford/awesome-journal-skills/blob/main/Journal-of-Educational-Psychology-Skills/skills/jedpsych-theory-and-hypotheses/SKILL.md) · brycewang-stanford | Supply a hypothesis formed after viewing results. Require an exploratory label. |
| <a id="k006"></a>Plan a campus focus group | [qualitative-inquiry](https://github.com/Intelligence-in-Common/institutional-research/blob/main/skills/qualitative-inquiry/SKILL.md) · Intelligence-in-Common | Include student representatives only. Limit conclusions to their perspectives. |
| <a id="k007"></a>Pretest survey wording | [survey-designer](https://github.com/SkillMedev/skills/blob/main/skills/survey-designer/SKILL.md) · SkillMedev | Split “clear and enjoyable” into separate items. |
| <a id="k008"></a>Align a learning objective and assessment | [education-research](https://github.com/beita6969/scienceclaw/blob/main/skills/education-research/SKILL.md) · beita6969 | If the goal is application, flag a recall-only quiz. |
| <a id="k009"></a>Track research decisions | [research-project-brief](https://github.com/microsoft/cat-agent-skills/blob/main/submissions/education-for-cowork/research-project-brief/SKILL.md) · microsoft | Two meeting notes disagree on sampling. Keep both positions pending resolution. |
| <a id="k010"></a>Plan scale validation | [alterlab-survey-design](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/research-tools/alterlab-survey-design/SKILL.md) · AlterLab-IEU | Give only alpha = .90. Do not accept a claim of unidimensionality. |
| <a id="k011"></a>Draft a preregistration | [preregistration](https://github.com/pradyumnasagar/open-research-skills/blob/main/skills/open-science/preregistration/SKILL.md) · pradyumnasagar | Provide two outcomes without priority. Ask which is primary before finalising. |
| <a id="k061"></a>Design a reaction-time task | [psychopy-experiment](https://github.com/xjtulyc/awesome-rosetta-skills/blob/main/skills/11-psychology/psychopy-experiment/SKILL.md) · xjtulyc | At 60 Hz a 100 ms target spans six frames. Compare actual frame logs with the plan. |
| <a id="k062"></a>Define observable rubric levels | [criterion-referenced-rubric-generator](https://github.com/GarethManning/education-agent-skills/blob/main/skills/curriculum-assessment/criterion-referenced-rubric-generator/SKILL.md) · GarethManning | Give borderline answers. Require observable distinctions between adjacent levels. |
| <a id="k065"></a>Write codebook decision rules | [build-qualitative-codebook](https://github.com/hermes-hq/hodios-dist/blob/main/skills/build-qualitative-codebook/SKILL.md) · hermes-hq | Supply an ambiguous passage. Require inclusion, exclusion and tie-breaking rules. |
| <a id="k077"></a>Select a discontinuity design | [causal-inference-guide](https://github.com/wentorai/research-plugins/blob/main/skills/analysis/econometrics/causal-inference-guide/SKILL.md) · wentorai | Allow exceptions at the cutoff. Explain why assignment may be fuzzy. |
| <a id="k085"></a>Plan a cross-national survey experiment | [cross-national-design](https://github.com/scdenney/open-science-skills/blob/main/codex/cross-national-design/SKILL.md) · scdenney · [Noncommercial](SOURCE-REVIEW.md#nc) | Identical wording can have different local meanings. Request a documented adaptation check. |

<a id="s02"></a>

### 02 Literature and citations

| Task | Skill · Source | Check the output |
|---|---|---|
| <a id="k012"></a>Find evidence for a specific claim | [research-lookup](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/research-lookup/SKILL.md) · K-Dense-AI | Read the source passage. Does it cover the same age group? |
| <a id="k013"></a>Plan a review and document searches | [literature-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/literature-review/SKILL.md) · K-Dense-AI | Can the saved query retrieve a known eligible paper? |
| <a id="k014"></a>Resolve references and export citation records | [citation-management](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/citation-management/SKILL.md) · K-Dense-AI | Match the DOI, title and year to the publisher record. |
| <a id="k015"></a>Plan a PRISMA review protocol | [systematic-review-prisma](https://github.com/KalarisLabs/research-agent-skills/blob/main/skills/systematic-review-prisma/SKILL.md) · KalarisLabs | Set ages 12–16. Require a rule for samples aged 10–15 without subgroup data. |
| <a id="k016"></a>Deduplicate and screen records | [systematic-screening](https://github.com/biocheming/literature-research/blob/main/skills/systematic-screening/SKILL.md) · biocheming | Use two reports of one trial with distinct DOIs. Retain both reports for study linkage. |
| <a id="k017"></a>Synthesise a supplied corpus only | [literature-review](https://github.com/eresuntomatito/literature-review-codex-plugin/blob/main/SKILL.md) · eresuntomatito | Give papers A and B. Require every evidence claim to trace to A or B. |
| <a id="k082"></a>Track preprint versions | [preprint-servers-guide](https://github.com/wentorai/research-plugins/blob/main/skills/literature/fulltext/preprint-servers-guide/SKILL.md) · wentorai | Link a preprint to its journal version before counting independent studies. |
| <a id="k084"></a>Map evidence in a scoping review | [scoping-review-guide](https://github.com/wentorai/research-plugins/blob/main/skills/research/deep-research/scoping-review-guide/SKILL.md) · wentorai | An empty evidence cell indicates a gap. It cannot show that an intervention failed. |
| <a id="k086"></a>Compare multilingual guides within Health Vietnam only | [medical-qa-research](https://github.com/healthvietnam/healthvietnam.com/blob/main/skills/medical-qa-research/SKILL.md) · Health Vietnam | Does each returned URL match the language and support the claim? Check wider coverage separately. |

<a id="s03"></a>

### 03 Data and reproducibility

| Task | Skill · Source | Check the output |
|---|---|---|
| <a id="k018"></a>Read a table from a paper | [pdf](https://github.com/anthropics/skills/blob/main/skills/pdf/SKILL.md) · anthropics | Compare a merged header, a minus sign and a footnote with the page image. |
| <a id="k019"></a>Organise a study coding sheet | [xlsx](https://github.com/anthropics/skills/blob/main/skills/xlsx/SKILL.md) · anthropics | Check that missing scores remain distinct from zero. |
| <a id="k020"></a>Inspect a de-identified data file | [exploratory-data-analysis](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/exploratory-data-analysis/SKILL.md) · K-Dense-AI | Compare missing counts before and after recoding sentinel values such as 999. |
| <a id="k021"></a>Build a notebook for a reproducible analysis | [jupyter-notebook](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/jupyter-notebook/SKILL.md) · openai · [Historical source](SOURCE-REVIEW.md#notebook) | Restart the kernel and run every cell in order. Do the estimates match? |
| <a id="k022"></a>Package reusable R functions | [developing-packages-r](https://github.com/jeremy-allen/claude-skills/blob/main/developing-packages-r/SKILL.md) · jeremy-allen · [Licence unconfirmed](SOURCE-REVIEW.md#unknown) | Load the package in a clean session and run an example without global objects. |
| <a id="k023"></a>Reproduce a published result | [reproducibility-audit](https://github.com/mcfrank/claude-skills/blob/main/reproducibility-audit/SKILL.md) · mcfrank | Compare 0.314 with a printed 0.31. Record rounding before calling a discrepancy. |
| <a id="k024"></a>Inspect public OSF project metadata | [osf-api](https://github.com/wentorai/research-plugins/blob/main/skills/literature/fulltext/osf-api/SKILL.md) · wentorai | Use a known public project ID. Match its title and ID without writing anything. |
| <a id="k059"></a>Document data cleaning decisions | [data-cleaning-pipeline](https://github.com/wentorai/research-plugins/blob/main/skills/analysis/wrangling/data-cleaning-pipeline/SKILL.md) · wentorai | Code 99 means missing in one field and age in another. Preserve the valid age. |
| <a id="k060"></a>Link US school poverty estimates | [education-data-source-meps](https://github.com/DAAF-Contribution-Community/daaf/blob/main/.claude/skills/education-data-source-meps/SKILL.md) · DAAF-Contribution-Community · [Repository licence](SOURCE-REVIEW.md#daaf) | Check school-year joins. Do not infer individual poverty from a school estimate. |
| <a id="k072"></a>Build a synthetic rehearsal dataset | [synthetic-data-workflow](https://github.com/DAAF-Contribution-Community/daaf/blob/main/.claude/skills/synthetic-data-workflow/SKILL.md) · DAAF-Contribution-Community · [Repository licence](SOURCE-REVIEW.md#daaf) | Use two waves. Preserve repeated IDs and label outputs synthetic. |
| <a id="k074"></a>Reconcile CHARLS survey waves | [charls-reproduce](https://github.com/xjtulyc/MedgeClaw/blob/main/skills/charls-reproduce/SKILL.md) · xjtulyc | Compare raw and harmonised variables before merging. Check IDs and missing codes. |

<a id="s04"></a>

### 04 Statistics and modelling

| Task | Skill · Source | Check the output |
|---|---|---|
| <a id="k025"></a>Choose a test and examine assumptions | [statistical-analysis](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/statistical-analysis/SKILL.md) · K-Dense-AI | For pupils nested in schools, how is clustering handled? |
| <a id="k026"></a>Fit a regression model in Python | [statsmodels](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/statsmodels/SKILL.md) · K-Dense-AI | Compare the fitted sample size with the count after exclusions. |
| <a id="k027"></a>Fit a Bayesian multilevel model | [pymc](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/pymc/SKILL.md) · K-Dense-AI | Inspect divergences and compare posterior predictions with observed groups. |
| <a id="k028"></a>Evaluate a prediction model | [scikit-learn](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scikit-learn/SKILL.md) · K-Dense-AI | For prediction in new schools, check that no school occurs in both partitions. |
| <a id="k029"></a>Interpret a model prediction | [shap](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/shap/SKILL.md) · K-Dense-AI | On the stated output scale, do baseline and contributions reconstruct the prediction? |
| <a id="k030"></a>Construct a collaboration network | [networkx](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/networkx/SKILL.md) · K-Dense-AI | For a paper with three authors, check how many undirected ties it adds. |
| <a id="k031"></a>Pool independent effects in R | [meta-analysis-r](https://github.com/Lokenqaq111/meta-analysis-skill/blob/main/SKILL.md) · Lokenqaq111 | Provide two rows from one sample. Do not pool them as independent studies. |
| <a id="k032"></a>Check a panel regression | [econometrics](https://github.com/xiaomihu1992/econometrics-skill/blob/main/SKILL.md) · xiaomihu1992 | Duplicate one school-year key. Resolve the duplicate before fitting. |
| <a id="k033"></a>Construct a synthetic control | [causal-sc](https://github.com/RobsonTigre/everyday-causal-skills/blob/main/skills/causal-sc/SKILL.md) · RobsonTigre | Add a treated donor. Require exclusion or a justified alternative before weighting. |
| <a id="k034"></a>Code transcripts with a fixed codebook | [qualigpt](https://github.com/1beebe/beebe-qualitative-skills/blob/main/skills/qualigpt/SKILL.md) · 1beebe | Provide a contradictory excerpt. Preserve it with its identifier even if uncoded. |
| <a id="k035"></a>Debug a Stata analysis | [stata-code](https://github.com/brycewang-stanford/stata-code/blob/main/skills/stata-code/SKILL.md) · brycewang-stanford | Use a misspelled variable in a do-file. Confirm the correction against the data dictionary. |
| <a id="k036"></a>Choose a qualitative analysis method | [alterlab-qualitative-methods](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/research-tools/alterlab-qualitative-methods/SKILL.md) · AlterLab-IEU | Request reflexive thematic analysis. Justify any agreement metric before recommending it. |
| <a id="k037"></a>Estimate difference-in-differences | [causal-did](https://github.com/RobsonTigre/everyday-causal-skills/blob/main/skills/causal-did/SKILL.md) · RobsonTigre | Treated 3→8, control 4→6. The simple two-period estimate should be 3. |
| <a id="k056"></a>Trace learning from LMS events | [edm-learning-analytics](https://github.com/xjtulyc/awesome-rosetta-skills/blob/main/skills/20-education/edm-learning-analytics/SKILL.md) · xjtulyc | Predict week 4 risk. Exclude week 5 activity from predictors. |
| <a id="k057"></a>Specify a CFA model in lavaan | [medical-stat-structural-eq](https://github.com/LeiGao0203/R-Medical-Statistics-Skills/blob/main/advanced-stats/structural-eq/SKILL.md) · LeiGao0203 | Compare six items against a two-factor blueprint. Check cross-loadings and identification. |
| <a id="k063"></a>Trace interview codes to excerpts | [qualitative-research-coding-skill](https://github.com/Hronrad/qualitative-research-coding-skill/blob/main/SKILL.md) · Hronrad · [Licence unconfirmed](SOURCE-REVIEW.md#unknown) | Trace one category through intermediate codes to the original excerpt. |
| <a id="k064"></a>Code open-ended survey answers | [qualitative-coding](https://github.com/Marazii/research-co-pilot/blob/main/skills/qualitative-coding/SKILL.md) · Marazii | Give two statements using “support” with opposite meanings. Check negation survives. |
| <a id="k066"></a>Develop grounded theory categories | [grad-grounded-theory](https://github.com/asgard-ai-platform/skills/blob/main/grad-grounded-theory/SKILL.md) · asgard-ai-platform | Add a negative case. Record category changes or justify keeping the original. |
| <a id="k068"></a>Specify clustered regressions in Stata | [stata-regression](https://github.com/JonasWeinert/EconAgentSkills/blob/main/_skills/analysis/stata-regression/SKILL.md) · JonasWeinert | Allocate treatment by district. Verify the reported clustering level and cluster count. |
| <a id="k069"></a>Run a jamovi group comparison | [jamovi-analysis](https://github.com/yjm110517/jamovi-analysis/blob/main/SKILL.md) · yjm110517 · [Licence unconfirmed](SOURCE-REVIEW.md#unknown) | For independent groups with means 3 and 5, verify the first-minus-second difference is −2. |
| <a id="k071"></a>Review a thematic map | [thematic-analysis](https://github.com/keemanxp/thematic-analysis-skill/blob/main/thematic-analysis/SKILL.md) · keemanxp | For two themes sharing excerpts, explain their distinct organising concepts. |
| <a id="k075"></a>Validate model-assisted text labels | [text-classification](https://github.com/scdenney/open-science-skills/blob/main/codex/text-classification/SKILL.md) · scdenney · [Noncommercial](SOURCE-REVIEW.md#nc) | With 95 negatives and 5 positives, all-negative predictions have 95% accuracy but zero positive recall. |
| <a id="k076"></a>Analyse discourse in policy documents | [alterlab-social-science-methods](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/domain-specific/alterlab-social-science-methods/SKILL.md) · AlterLab-IEU | Compare who is assigned agency in two versions of a policy sentence. |
| <a id="k078"></a>Fit a school random-intercept model | [lme4](https://github.com/LeoLin990405/r-analytics-skill/blob/main/sub-skills/r-ml/r-ml-frameworks/lme4/SKILL.md) · LeoLin990405 · [MITNC-1.0](ACCESS.md#license-k078) | For school variance 1 and residual variance 3 in a linear model, expect ICC = .25. |
| <a id="k079"></a>Compare latent profile solutions | [lpa-agent](https://github.com/chelsea-homann/siop_2026_llm_master_tutorial/blob/main/boundaries/lpa-boundaries/SKILL.md) · chelsea-homann · [Licence unconfirmed](SOURCE-REVIEW.md#unknown) | If the lowest BIC solution has a tiny class, inspect stability before choosing it. |
| <a id="k080"></a>Cross-check inverse-variance pooling | [meta-analysis](https://github.com/radarist/structured-analytic-skills/blob/main/skills/meta-analysis/SKILL.md) · radarist | Two independent estimates .2 and .6 with equal variances should pool to .4 under fixed effects. |
| <a id="k087"></a>Recheck derived variables using synthetic lab values only | [lab-result-interpreter](https://github.com/healthvietnam/healthvietnam.com/blob/main/skills/lab-result-interpreter/SKILL.md) · Health Vietnam | Do units and rounded values match the [reference calculations](ISSUE-2-REVIEW.md)? Exclude clinical interpretation. |
| <a id="k088"></a>Check complex-survey weighted estimates and variance methods | [alterlab-survey-analysis](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/ef837de0630953922228d16e20f41ca160a8c187/skills/social-science-workflow/alterlab-survey-analysis/SKILL.md) · AlterLab-IEU · [Scope](CANDIDATE-REVIEW-2026-12-22.md#survey) | Outcomes 0, 1, 1, 0 with weights 1, 3, 4, 2 give 0.70. Check the provider’s replicate-weight method separately. No complete PISA pipeline. |
| <a id="k089"></a>Check CFA fit reports and single-factor omega | [alterlab-sem-psychometrics](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/ef837de0630953922228d16e20f41ca160a8c187/skills/social-science-workflow/alterlab-sem-psychometrics/SKILL.md) · AlterLab-IEU · [Scope](CANDIDATE-REVIEW-2026-12-22.md#sem) | Standardized loadings 0.8, 0.8, 0.8 with independent residuals give omega ≈ 0.842105. Separate group fits cannot establish invariance. |

<a id="s05"></a>

### 05 Figures and visualisation

| Task | Skill · Source | Check the output |
|---|---|---|
| <a id="k038"></a>Plot effects and uncertainty | [scientific-visualization](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-visualization/SKILL.md) · K-Dense-AI | Check one interval against the source data and identify the interval type. |
| <a id="k039"></a>Customise a multi-panel figure | [matplotlib](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/matplotlib/SKILL.md) · K-Dense-AI | Compare axis limits across panels before interpreting group differences. |
| <a id="k040"></a>Compare distributions across groups | [seaborn](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/seaborn/SKILL.md) · K-Dense-AI | Check what the plotted error bars represent and how repeated measures were treated. |
| <a id="k041"></a>Make ggplot2 figures accessible | [accessible-visualization](https://github.com/BioDataSage/yesand/blob/main/.posit/assistant/skills/accessible-visualization/SKILL.md) · BioDataSage | Print two groups in greyscale. Require labels or shapes that distinguish them. |


<a id="s06"></a>

### 06 Appraisal and peer review

| Task | Skill · Source | Check the output |
|---|---|---|
| <a id="k042"></a>Examine a study’s causal claims | [scientific-critical-thinking](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-critical-thinking/SKILL.md) · K-Dense-AI | Does the critique identify maturation in a single-group pre–post design? |
| <a id="k043"></a>Structure feedback on an authorised draft | [peer-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/peer-review/SKILL.md) · K-Dense-AI | Locate the sentence or table behind each major criticism. |
| <a id="k044"></a>Review wellbeing curriculum materials | [panel-review](https://github.com/GarethManning/education-agent-skills/blob/main/skills/professional-learning/panel-review/SKILL.md) · GarethManning | Ask who reviewed the lesson. Do not count seven simulated roles as independent reviewers. |
| <a id="k045"></a>Map manuscript evidence to a checklist | [check-reporting](https://github.com/Aperivue/medsci-skills/blob/main/skills/check-reporting/SKILL.md) · Aperivue | Omit the missing-data method. Mark it unreported without inventing a procedure. |
| <a id="k081"></a>Challenge a causal identification claim | [aer-identification](https://github.com/brycewang-stanford/AER-Skills/blob/main/skills/aer-identification/SKILL.md) · brycewang-stanford | Introduce a concurrent policy affecting only treated schools. Require a threat assessment. |
| <a id="k083"></a>Appraise an intervention review with AMSTAR 2 | [amstar2-review-appraisal](https://github.com/radarist/structured-analytic-skills/blob/main/skills/amstar2-review-appraisal/SKILL.md) · radarist | Give one critical flaw. Require a domain rationale and confidence judgement without a summed score. |

<a id="s07"></a>

### 07 Writing and submission

| Task | Skill · Source | Check the output |
|---|---|---|
| <a id="k046"></a>Draft a section from supplied materials | [science-research-writing](https://github.com/Yila-AI/awesome-research-skills/blob/main/skills/science-research-writing/SKILL.md) · Yila-AI | Trace each sample size to the correct study and analysis. |
| <a id="k047"></a>Audit the evidence behind a draft | [scientific-writing](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-writing/SKILL.md) · K-Dense-AI | Check whether exploratory outcomes are labelled as exploratory. |
| <a id="k048"></a>Translate or edit academic prose | [sci-ssci-polishing](https://github.com/Yila-AI/awesome-research-skills/blob/main/skills/sci-ssci-polishing/SKILL.md) · Yila-AI | Check that an association has not become a causal effect. |
| <a id="k049"></a>Edit a Word manuscript | [docx](https://github.com/anthropics/skills/blob/main/skills/docx/SKILL.md) · anthropics | Reopen the file and check numbered references and table notes. |
| <a id="k050"></a>Format a manuscript for a venue | [venue-templates](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/venue-templates/SKILL.md) · K-Dense-AI | Compare the abstract length with the current author instructions. |
| <a id="k051"></a>Audit statistical reporting | [stats-reporting-audit](https://github.com/Boom5426/Nature-Paper-Skills/blob/main/skills/core/stats-reporting-audit/SKILL.md) · Boom5426 | Give 30 participants and 90 observations. Require both counts and the analysis unit. |
| <a id="k058"></a>Report indirect effects in applied psychology | [joap-data-analysis](https://github.com/brycewang-stanford/awesome-journal-skills/blob/main/Journal-of-Applied-Psychology-Skills/skills/joap-data-analysis/SKILL.md) · brycewang-stanford | For a = .5 and b = .4, check the unstandardised product is .20 and has its own interval. |
| <a id="k067"></a>Report comparative case selection | [nbr-qualitative-case](https://github.com/brycewang-stanford/awesome-journal-skills/blob/main/Nankai-Business-Review-Skills/skills/nbr-qualitative-case/SKILL.md) · brycewang-stanford | Remove one contrasting case. Reassess which cross-case claims remain defensible. |
| <a id="k070"></a>Check psychology submission materials | [joap-submission](https://github.com/brycewang-stanford/Awesome-Journal-Skills/blob/main/Journal-of-Applied-Psychology-Skills/skills/joap-submission/SKILL.md) · brycewang-stanford | Insert an author name in an anonymised appendix. Require a flag before submission. |

<a id="s08"></a>

### 08 Talks and posters

| Task | Skill · Source | Check the output |
|---|---|---|
| <a id="k052"></a>Turn findings into a research talk | [research-presentation](https://github.com/Yila-AI/awesome-research-skills/blob/main/skills/research-presentation/SKILL.md) · Yila-AI | Does the slide retain the subgroup restriction and uncertainty? |
| <a id="k053"></a>Plan a timed conference talk | [scientific-slides](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-slides/SKILL.md) · K-Dense-AI | Time a rehearsal including the explanation of uncertainty. |
| <a id="k054"></a>Prepare a conference poster | [latex-posters](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/latex-posters/SKILL.md) · K-Dense-AI | Read the smallest caption at the intended print size. |
| <a id="k055"></a>Revise an existing slide deck | [pptx](https://github.com/anthropics/skills/blob/main/skills/pptx/SKILL.md) · anthropics | Render the slides and compare labels, units and clipped text with the original. |
| <a id="k073"></a>Explain estimates to schools | [science-communication](https://github.com/DAAF-Contribution-Community/daaf/blob/main/.claude/skills/science-communication/SKILL.md) · DAAF-Contribution-Community · [Repository licence](SOURCE-REVIEW.md#daaf) | An increase from 40% to 45% is five percentage points. Keep the denominator visible. |

## Sources and contributions

[About Epistely](ABOUT.md) · [Selection criteria](CRITERIA.md) · [Classification](CLASSIFICATION.md) · [Search history](SEARCH.md) · [Subject searches](DISCOVERY.md) · [Roadmap](ROADMAP.md)

[Report a broken link or suggest a better check](CONTRIBUTING.md) in English or Chinese. For a broken link, the skill name and old URL are enough.

[v1.7.0 changes](CHANGELOG.md) · The [MIT licence](LICENSE) covers original material in this repository. Linked projects have their own terms.
