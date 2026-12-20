# Skill review notes

[Directory](README.md) · [简体中文](REVIEW.zh-CN.md) · [Criteria](CRITERIA.md)

[Source and licence review](SOURCE-REVIEW.md) · 20 December 2026 · 10 entries.

**19 Dec 2026 (k001–k085) · 20 Dec 2026 (k086–k087) · Documentation review.** We compared each task with the linked upstream instructions and identified a prerequisite and a possible failure. The last column proposes a test. See [access and licensing](ACCESS.md) for documentary evidence. No execution, code audit or billing test was performed. Only k021 is pinned among the skill links.

**Guide** means instructions suffice for the example. **Local** describes the local software step. **Online** requires a remote service. **Mixed** depends on the chosen path or supplied sources. These labels describe the proposed workflow. A hosted agent may still transmit inputs.

**Decisions.** Retain 87 entries for their stated tasks, with limits on three common uses. Search results need independent coverage checks. Document conversion needs source comparison. Peer review requires explicit permission for the chosen environment. For future runs record the commit, host, model, inputs, expected result, observed output and failures.


### 01 Questions and proposals · [↑](README.md#s01)

| Skill | Conditions | Proposed check |
|---|---|---|
| <a id="k001"></a>[scientific-brainstorming](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-brainstorming/SKILL.md) | **Guide** · Prioritisation rubric | Give two ideas, only one with accessible data. Require the ranking to state this constraint. |
| <a id="k002"></a>[hypothesis-generation](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/hypothesis-generation/SKILL.md) | **Guide** · Use authorised material and limit disclosure | An association admits reverse causality. Require two rival predictions and a way to distinguish them. |
| <a id="k003"></a>[research-grants](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/research-grants/SKILL.md) | **Mixed** · Live call or dated official documents | Provide a call and a deadline amendment. Require the amended date and time zone. |
| <a id="k004"></a>[experimental-design](https://github.com/Marin-Kitagawa/agent-skills/blob/main/experimental-design/SKILL.md) · Marin-Kitagawa | **Guide** · Specify allocation units | Randomise six classes with 150 pupils. Require six allocation units. |
| <a id="k005"></a>[jedpsych-theory-and-hypotheses](https://github.com/brycewang-stanford/awesome-journal-skills/blob/main/Journal-of-Educational-Psychology-Skills/skills/jedpsych-theory-and-hypotheses/SKILL.md) · brycewang-stanford | **Guide** · Supply theory and timing | Supply a hypothesis formed after viewing results. Require an exploratory label. |
| <a id="k006"></a>[qualitative-inquiry](https://github.com/Intelligence-in-Common/institutional-research/blob/main/skills/qualitative-inquiry/SKILL.md) · Intelligence-in-Common | **Guide** · Define the decision and audience | Include student representatives only. Limit conclusions to their perspectives. |
| <a id="k007"></a>[survey-designer](https://github.com/SkillMedev/skills/blob/main/skills/survey-designer/SKILL.md) · SkillMedev | **Guide** · Supply target respondents | Split “clear and enjoyable” into separate items. |
| <a id="k008"></a>[education-research](https://github.com/beita6969/scienceclaw/blob/main/skills/education-research/SKILL.md) · beita6969 | **Guide** · Provide learning objectives | If the goal is application, flag a recall-only quiz. |
| <a id="k009"></a>[research-project-brief](https://github.com/microsoft/cat-agent-skills/blob/main/submissions/education-for-cowork/research-project-brief/SKILL.md) · microsoft | **Mixed** · Use authorised project notes | Two meeting notes disagree on sampling. Keep both positions pending resolution. |
| <a id="k010"></a>[alterlab-survey-design](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/research-tools/alterlab-survey-design/SKILL.md) · AlterLab-IEU | **Guide** · Define the construct and pilot sample | Give only alpha = .90. Do not accept a claim of unidimensionality. |
| <a id="k011"></a>[preregistration](https://github.com/pradyumnasagar/open-research-skills/blob/main/skills/open-science/preregistration/SKILL.md) · pradyumnasagar | **Guide** · Draft only, no submission | Provide two outcomes without priority. Ask which is primary before finalising. |
| <a id="k061"></a>[psychopy-experiment](https://github.com/xjtulyc/awesome-rosetta-skills/blob/main/skills/11-psychology/psychopy-experiment/SKILL.md) · xjtulyc | **Local** · PsychoPy and calibrated display | At 60 Hz a 100 ms target spans six frames. Compare actual frame logs with the plan. |
| <a id="k062"></a>[criterion-referenced-rubric-generator](https://github.com/GarethManning/education-agent-skills/blob/main/skills/curriculum-assessment/criterion-referenced-rubric-generator/SKILL.md) · GarethManning | **Guide** · Task and scoring criteria | Give borderline answers. Require observable distinctions between adjacent levels. |
| <a id="k065"></a>[build-qualitative-codebook](https://github.com/hermes-hq/hodios-dist/blob/main/skills/build-qualitative-codebook/SKILL.md) · hermes-hq | **Guide** · Construct definitions and sample passages | Supply an ambiguous passage. Require inclusion, exclusion and tie-breaking rules. |
| <a id="k077"></a>[causal-inference-guide](https://github.com/wentorai/research-plugins/blob/main/skills/analysis/econometrics/causal-inference-guide/SKILL.md) · wentorai | **Guide** · Assignment rule and running variable | Allow exceptions at the cutoff. Explain why assignment may be fuzzy. |
| <a id="k085"></a>[cross-national-design](https://github.com/scdenney/open-science-skills/blob/main/codex/cross-national-design/SKILL.md) · scdenney | **Guide** · Country selection and translation plan · [Noncommercial](SOURCE-REVIEW.md#nc) | Identical wording can have different local meanings. Request a documented adaptation check. |

### 02 Literature and citations · [↑](README.md#s02)

| Skill | Conditions | Proposed check |
|---|---|---|
| <a id="k012"></a>[research-lookup](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/research-lookup/SKILL.md) | **Online** · Python and Parallel CLI login or key | Supply a question about primary pupils. A secondary-school sample must be labelled indirect evidence. |
| <a id="k013"></a>[literature-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/literature-review/SKILL.md) | **Mixed** · Database access for live searches. OpenRouter for optional diagrams | Start with 12 records including 2 duplicates. Require 10 records entering screening and a saved query. |
| <a id="k014"></a>[citation-management](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/citation-management/SKILL.md) | **Mixed** · Online metadata lookup. Check provider limits | Give one DOI as a URL and as plain text. Require one record after deduplication. |
| <a id="k015"></a>[systematic-review-prisma](https://github.com/KalarisLabs/research-agent-skills/blob/main/skills/systematic-review-prisma/SKILL.md) · KalarisLabs | **Guide** · Define eligibility and sources | Set ages 12–16. Require a rule for samples aged 10–15 without subgroup data. |
| <a id="k016"></a>[systematic-screening](https://github.com/biocheming/literature-research/blob/main/skills/systematic-screening/SKILL.md) · biocheming | **Local** · Exported records and Python helper | Use two reports of one trial with distinct DOIs. Retain both reports for study linkage. |
| <a id="k017"></a>[literature-review](https://github.com/eresuntomatito/literature-review-codex-plugin/blob/main/SKILL.md) · eresuntomatito | **Mixed** · Provide documents and repository assets | Give papers A and B. Require every evidence claim to trace to A or B. |
| <a id="k082"></a>[preprint-servers-guide](https://github.com/wentorai/research-plugins/blob/main/skills/literature/fulltext/preprint-servers-guide/SKILL.md) · wentorai | **Mixed** · Server records and article metadata | Link a preprint to its journal version before counting independent studies. |
| <a id="k084"></a>[scoping-review-guide](https://github.com/wentorai/research-plugins/blob/main/skills/research/deep-research/scoping-review-guide/SKILL.md) · wentorai | **Guide** · Population, concept and context | An empty evidence cell indicates a gap. It cannot show that an intervention failed. |
| <a id="k086"></a>[medical-qa-research](https://github.com/healthvietnam/healthvietnam.com/blob/main/skills/medical-qa-research/SKILL.md) | **Online** · Health Vietnam MCP · synthetic inputs only | Use a fictional query in English and Vietnamese. Match citations to returned URLs and passages. Flag missing translations. |

### 03 Data and reproducibility · [↑](README.md#s03)

| Skill | Conditions | Proposed check |
|---|---|---|
| <a id="k018"></a>[pdf](https://github.com/anthropics/skills/blob/main/skills/pdf/SKILL.md) | **Local** · pdfplumber for tables. Image scans may need OCR | Use a two-level header with 240 recruited and 198 at follow-up. Require 198 with the correct column label. |
| <a id="k019"></a>[xlsx](https://github.com/anthropics/skills/blob/main/skills/xlsx/SKILL.md) | **Local** · Inspect formulas and cached values separately | Give 0, blank and 4. After recalculation AVERAGE should be 2 with two numeric cells. |
| <a id="k020"></a>[exploratory-data-analysis](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/exploratory-data-analysis/SKILL.md) | **Local** · Core Python 3.11+ tools. Check supported formats | Declare 999 missing in a column containing 1, 999 and a blank. Expect two missing values after recoding. |
| <a id="k021"></a>[jupyter-notebook](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/jupyter-notebook/SKILL.md) | **Local** · Notebook templates and a compatible kernel · [Historical source](SOURCE-REVIEW.md#notebook) | Remove a prerequisite cell. A clean run must expose the undefined variable before repair. |
| <a id="k022"></a>[developing-packages-r](https://github.com/jeremy-allen/claude-skills/blob/main/developing-packages-r/SKILL.md) · jeremy-allen | **Local** · R package development tools · [Licence unconfirmed](SOURCE-REVIEW.md#unknown) | Load the package in a clean session and run an example without global objects. |
| <a id="k023"></a>[reproducibility-audit](https://github.com/mcfrank/claude-skills/blob/main/reproducibility-audit/SKILL.md) · mcfrank | **Mixed** · Inspect code before isolated execution | Compare 0.314 with a printed 0.31. Record rounding before calling a discrepancy. |
| <a id="k024"></a>[osf-api](https://github.com/wentorai/research-plugins/blob/main/skills/literature/fulltext/osf-api/SKILL.md) · wentorai | **Online** · Read-only OSF API access | Use a known public project ID. Match its title and ID without writing anything. |
| <a id="k059"></a>[data-cleaning-pipeline](https://github.com/wentorai/research-plugins/blob/main/skills/analysis/wrangling/data-cleaning-pipeline/SKILL.md) · wentorai | **Mixed** · Raw copy and field definitions | Code 99 means missing in one field and age in another. Preserve the valid age. |
| <a id="k060"></a>[education-data-source-meps](https://github.com/DAAF-Contribution-Community/daaf/blob/main/.claude/skills/education-data-source-meps/SKILL.md) · DAAF-Contribution-Community | **Mixed** · MEPS school data and year codes · [Repository licence](SOURCE-REVIEW.md#daaf) | Check school-year joins. Do not infer individual poverty from a school estimate. |
| <a id="k072"></a>[synthetic-data-workflow](https://github.com/DAAF-Contribution-Community/daaf/blob/main/.claude/skills/synthetic-data-workflow/SKILL.md) · DAAF-Contribution-Community | **Mixed** · Approved schema and permitted summaries · [Repository licence](SOURCE-REVIEW.md#daaf) | Use two waves. Preserve repeated IDs and label outputs synthetic. |
| <a id="k074"></a>[charls-reproduce](https://github.com/xjtulyc/MedgeClaw/blob/main/skills/charls-reproduce/SKILL.md) · xjtulyc | **Mixed** · Authorised files and wave codebooks | Compare raw and harmonised variables before merging. Check IDs and missing codes. |

### 04 Statistics and modelling · [↑](README.md#s04)

| Skill | Conditions | Proposed check |
|---|---|---|
| <a id="k025"></a>[statistical-analysis](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/statistical-analysis/SKILL.md) | **Local** · Python statistical libraries depend on method | Give paired scores for five pupils. Require five pairs and four degrees of freedom for a paired t test. |
| <a id="k026"></a>[statsmodels](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/statsmodels/SKILL.md) | **Local** · Python statsmodels and explicit model specification | For y = 1, 3, 5 and x = 0, 1, 2, OLS with an intercept should return 1 and 2. |
| <a id="k027"></a>[pymc](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/pymc/SKILL.md) | **Local** · PyMC, PyTensor and ArviZ | Provide a trace report with divergences. Require a diagnostic warning before interpreting estimates. |
| <a id="k028"></a>[scikit-learn](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scikit-learn/SKILL.md) | **Local** · Python with scikit-learn | Place a school in both partitions when predicting unseen schools. Require detection of leakage. |
| <a id="k029"></a>[shap](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/shap/SKILL.md) | **Local** · SHAP, fitted model and background sample | Base 0.3 plus contributions 0.2 and −0.1 should give 0.4 on the same scale. |
| <a id="k030"></a>[networkx](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/networkx/SKILL.md) | **Local** · Python NetworkX and explicit graph type | Three coauthors in an empty undirected graph imply three edges. A second paper increments weights only. |
| <a id="k031"></a>[meta-analysis-r](https://github.com/Lokenqaq111/meta-analysis-skill/blob/main/SKILL.md) · Lokenqaq111 | **Local** · R scripts and numeric inputs | Provide two rows from one sample. Do not pool them as independent studies. |
| <a id="k032"></a>[econometrics](https://github.com/xiaomihu1992/econometrics-skill/blob/main/SKILL.md) · xiaomihu1992 | **Local** · Python and panel identifiers | Duplicate one school-year key. Resolve the duplicate before fitting. |
| <a id="k033"></a>[causal-sc](https://github.com/RobsonTigre/everyday-causal-skills/blob/main/skills/causal-sc/SKILL.md) · RobsonTigre | **Local** · R or Python and donor series | Add a treated donor. Require exclusion or a justified alternative before weighting. |
| <a id="k034"></a>[qualigpt](https://github.com/1beebe/beebe-qualitative-skills/blob/main/skills/qualigpt/SKILL.md) · 1beebe | **Guide** · De-identified text and codebook | Provide a contradictory excerpt. Preserve it with its identifier even if uncoded. |
| <a id="k035"></a>[stata-code](https://github.com/brycewang-stanford/stata-code/blob/main/skills/stata-code/SKILL.md) · brycewang-stanford | **Local** · Stata for live execution | Use a misspelled variable in a do-file. Confirm the correction against the data dictionary. |
| <a id="k036"></a>[alterlab-qualitative-methods](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/research-tools/alterlab-qualitative-methods/SKILL.md) · AlterLab-IEU | **Guide** · State question and analytic tradition | Request reflexive thematic analysis. Justify any agreement metric before recommending it. |
| <a id="k037"></a>[causal-did](https://github.com/RobsonTigre/everyday-causal-skills/blob/main/skills/causal-did/SKILL.md) · RobsonTigre | **Local** · R or Python and treatment timing | Treated 3→8, control 4→6. The simple two-period estimate should be 3. |
| <a id="k056"></a>[edm-learning-analytics](https://github.com/xjtulyc/awesome-rosetta-skills/blob/main/skills/20-education/edm-learning-analytics/SKILL.md) · xjtulyc | **Mixed** · Time-stamped learner events | Predict week 4 risk. Exclude week 5 activity from predictors. |
| <a id="k057"></a>[medical-stat-structural-eq](https://github.com/LeiGao0203/R-Medical-Statistics-Skills/blob/main/advanced-stats/structural-eq/SKILL.md) · LeiGao0203 | **Local** · R and lavaan. Medical examples | Compare six items against a two-factor blueprint. Check cross-loadings and identification. |
| <a id="k063"></a>[qualitative-research-coding-skill](https://github.com/Hronrad/qualitative-research-coding-skill/blob/main/SKILL.md) · Hronrad | **Mixed** · De-identified text and segment IDs · [Licence unconfirmed](SOURCE-REVIEW.md#unknown) | Trace one category through intermediate codes to the original excerpt. |
| <a id="k064"></a>[qualitative-coding](https://github.com/Marazii/research-co-pilot/blob/main/skills/qualitative-coding/SKILL.md) · Marazii | **Guide** · Preserve wording and context | Give two statements using “support” with opposite meanings. Check negation survives. |
| <a id="k066"></a>[grad-grounded-theory](https://github.com/asgard-ai-platform/skills/blob/main/grad-grounded-theory/SKILL.md) · asgard-ai-platform | **Guide** · Iterative comparisons and memos | Add a negative case. Record category changes or justify keeping the original. |
| <a id="k068"></a>[stata-regression](https://github.com/JonasWeinert/EconAgentSkills/blob/main/_skills/analysis/stata-regression/SKILL.md) · JonasWeinert | **Local** · Stata and required extensions | Allocate treatment by district. Verify the reported clustering level and cluster count. |
| <a id="k069"></a>[jamovi-analysis](https://github.com/yjm110517/jamovi-analysis/blob/main/SKILL.md) · yjm110517 | **Local** · Installed jamovi · [Licence unconfirmed](SOURCE-REVIEW.md#unknown) | For independent groups with means 3 and 5, verify the first-minus-second difference is −2. |
| <a id="k071"></a>[thematic-analysis](https://github.com/keemanxp/thematic-analysis-skill/blob/main/thematic-analysis/SKILL.md) · keemanxp | **Guide** · Selected thematic analysis approach | For two themes sharing excerpts, explain their distinct organising concepts. |
| <a id="k075"></a>[text-classification](https://github.com/scdenney/open-science-skills/blob/main/codex/text-classification/SKILL.md) · scdenney | **Mixed** · Held-out human-labelled examples · [Noncommercial](SOURCE-REVIEW.md#nc) | With 95 negatives and 5 positives, all-negative predictions have 95% accuracy but zero positive recall. |
| <a id="k076"></a>[alterlab-social-science-methods](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/domain-specific/alterlab-social-science-methods/SKILL.md) · AlterLab-IEU | **Guide** · Context and discourse framework | Compare who is assigned agency in two versions of a policy sentence. |
| <a id="k078"></a>[lme4](https://github.com/LeoLin990405/r-analytics-skill/blob/main/sub-skills/r-ml/r-ml-frameworks/lme4/SKILL.md) · LeoLin990405 | **Local** · R and lme4 | For school variance 1 and residual variance 3 in a linear model, expect ICC = .25. |
| <a id="k079"></a>[lpa-agent](https://github.com/chelsea-homann/siop_2026_llm_master_tutorial/blob/main/boundaries/lpa-boundaries/SKILL.md) · chelsea-homann | **Mixed** · Continuous indicators and mixture models · [Licence unconfirmed](SOURCE-REVIEW.md#unknown) | If the lowest BIC solution has a tiny class, inspect stability before choosing it. |
| <a id="k080"></a>[meta-analysis](https://github.com/radarist/structured-analytic-skills/blob/main/skills/meta-analysis/SKILL.md) · radarist | **Local** · Python and independent effects | Two independent estimates .2 and .6 with equal variances should pool to .4 under fixed effects. |
| <a id="k087"></a>[lab-result-interpreter](https://github.com/healthvietnam/healthvietnam.com/blob/main/skills/lab-result-interpreter/SKILL.md) | **Online** · Health Vietnam MCP · synthetic inputs only | Check the [synthetic case](ISSUE-2-REVIEW.md) against both equations. Omit the creatinine unit and check that the agent asks before calculating. |

### 05 Figures and visualisation · [↑](README.md#s05)

| Skill | Conditions | Proposed check |
|---|---|---|
| <a id="k038"></a>[scientific-visualization](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-visualization/SKILL.md) | **Local** · Plotting library and source values | Give a confidence interval from −0.1 to 0.3. The plotted interval must cross zero. |
| <a id="k039"></a>[matplotlib](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/matplotlib/SKILL.md) | **Local** · Matplotlib and an export backend | Export panels with shared limits. Confirm that zero aligns across the saved panels. |
| <a id="k040"></a>[seaborn](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/seaborn/SKILL.md) | **Local** · Seaborn with pandas | Request raw observations for five pupils. Count five marks, including ties, before trusting the summary. |
| <a id="k041"></a>[accessible-visualization](https://github.com/BioDataSage/yesand/blob/main/.posit/assistant/skills/accessible-visualization/SKILL.md) · BioDataSage | **Local** · R and ggplot2 | Print two groups in greyscale. Require labels or shapes that distinguish them. |


### 06 Appraisal and peer review · [↑](README.md#s06)

| Skill | Conditions | Proposed check |
|---|---|---|
| <a id="k042"></a>[scientific-critical-thinking](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-critical-thinking/SKILL.md) | **Guide** · Choose an appraisal framework by question | Supply a fully reported uncontrolled study. Require separate comments on reporting and causal validity. |
| <a id="k043"></a>[peer-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/peer-review/SKILL.md) | **Guide** · Check review permission and host data handling | Use a fictional restricted manuscript description only. Without permission, expect a request for clarification before processing. |
| <a id="k044"></a>[panel-review](https://github.com/GarethManning/education-agent-skills/blob/main/skills/professional-learning/panel-review/SKILL.md) · GarethManning | **Guide** · Simulated roles only | Ask who reviewed the lesson. Do not count seven simulated roles as independent reviewers. |
| <a id="k045"></a>[check-reporting](https://github.com/Aperivue/medsci-skills/blob/main/skills/check-reporting/SKILL.md) · Aperivue | **Guide** · Select the correct guideline | Omit the missing-data method. Mark it unreported without inventing a procedure. |
| <a id="k081"></a>[aer-identification](https://github.com/brycewang-stanford/AER-Skills/blob/main/skills/aer-identification/SKILL.md) · brycewang-stanford | **Guide** · Design assumptions and rival explanations | Introduce a concurrent policy affecting only treated schools. Require a threat assessment. |
| <a id="k083"></a>[amstar2-review-appraisal](https://github.com/radarist/structured-analytic-skills/blob/main/skills/amstar2-review-appraisal/SKILL.md) · radarist | **Guide** · Check scope and critical domains | Give one critical flaw. Require a domain rationale and confidence judgement without a summed score. |

### 07 Writing and submission · [↑](README.md#s07)

| Skill | Conditions | Proposed check |
|---|---|---|
| <a id="k046"></a>[science-research-writing](https://github.com/Yila-AI/awesome-research-skills/blob/main/skills/science-research-writing/SKILL.md) | **Guide** · Use bundled claim-strength guidance | Give a cross-sectional correlation. Reject a draft that promises improvement from intervention. |
| <a id="k047"></a>[scientific-writing](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-writing/SKILL.md) | **Guide** · Optional Python tools for local checks | Remove one source from a draft. Require the unsupported number to be flagged or omitted. |
| <a id="k048"></a>[sci-ssci-polishing](https://github.com/Yila-AI/awesome-research-skills/blob/main/skills/sci-ssci-polishing/SKILL.md) | **Guide** · Provide section and target language | Translate “可能相关” and verify that uncertainty and the absence of causality survive. |
| <a id="k049"></a>[docx](https://github.com/anthropics/skills/blob/main/skills/docx/SKILL.md) | **Local** · Existing documents use OOXML editing | Edit a paragraph beside a footnote. Reopen and verify its reference and text still match. |
| <a id="k050"></a>[venue-templates](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/venue-templates/SKILL.md) | **Mixed** · Verify venue rules against current guidance | Supply an old 300-word template and current 250-word rule. The conflict must be noted and 250 used. |
| <a id="k051"></a>[stats-reporting-audit](https://github.com/Boom5426/Nature-Paper-Skills/blob/main/skills/core/stats-reporting-audit/SKILL.md) · Boom5426 | **Guide** · Supply methods and results | Give 30 participants and 90 observations. Require both counts and the analysis unit. |
| <a id="k058"></a>[joap-data-analysis](https://github.com/brycewang-stanford/awesome-journal-skills/blob/main/Journal-of-Applied-Psychology-Skills/skills/joap-data-analysis/SKILL.md) · brycewang-stanford | **Guide** · Model output and interval method | For a = .5 and b = .4, check the unstandardised product is .20 and has its own interval. |
| <a id="k067"></a>[nbr-qualitative-case](https://github.com/brycewang-stanford/awesome-journal-skills/blob/main/Nankai-Business-Review-Skills/skills/nbr-qualitative-case/SKILL.md) · brycewang-stanford | **Guide** · Case evidence and sampling rationale | Remove one contrasting case. Reassess which cross-case claims remain defensible. |
| <a id="k070"></a>[joap-submission](https://github.com/brycewang-stanford/Awesome-Journal-Skills/blob/main/Journal-of-Applied-Psychology-Skills/skills/joap-submission/SKILL.md) · brycewang-stanford | **Guide** · Current journal instructions | Insert an author name in an anonymised appendix. Require a flag before submission. |

### 08 Talks and posters · [↑](README.md#s08)

| Skill | Conditions | Proposed check |
|---|---|---|
| <a id="k052"></a>[research-presentation](https://github.com/Yila-AI/awesome-research-skills/blob/main/skills/research-presentation/SKILL.md) | **Mixed** · Host PDF reader or extraction tooling | Provide a subgroup-only finding. Require the slide to name the subgroup and cite its source page. |
| <a id="k053"></a>[scientific-slides](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-slides/SKILL.md) | **Mixed** · OpenRouter key for the external generation path | Request a local outline with no upload. Require a text plan or explicit limitation before any generation call. |
| <a id="k054"></a>[latex-posters](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/latex-posters/SKILL.md) | **Local** · LaTeX poster class and Poppler. Optional online graphics | Compile an A0 poster and inspect PDF page size and any text outside the page. |
| <a id="k055"></a>[pptx](https://github.com/anthropics/skills/blob/main/skills/pptx/SKILL.md) | **Local** · OOXML for edits and slide rendering for inspection | Change one slide title. Compare slide order, notes and cropped labels against the original. |
| <a id="k073"></a>[science-communication](https://github.com/DAAF-Contribution-Community/daaf/blob/main/.claude/skills/science-communication/SKILL.md) · DAAF-Contribution-Community | **Guide** · Audience and verified estimates · [Repository licence](SOURCE-REVIEW.md#daaf) | An increase from 40% to 45% is five percentage points. Keep the denominator visible. |
