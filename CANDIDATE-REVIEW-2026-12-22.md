# Candidate review · 2026-12-22 / 四项候选技能审核

[Criteria / 收录标准](CRITERIA.md) · [Review process / 审核流程](COMMUNITY_REVIEW.md) · [Priorities / 后续计划](ROADMAP.md)

**Documentation reviewed / 已阅说明 · 22 December 2026.** Compared both catalogue editions at [3730ed4](https://github.com/Epistely/awesome-ai-research-skills/tree/3730ed4e918b860e85d84d34d4c344c425ed6c86), past search logs, and relevant upstream instructions. These are editor-discovered candidates from the 21 December search, not community submissions. No affiliation or sponsorship was indicated in the discovery record. Upstream documents and relevant helper source were read at pinned revisions. The worked checks below use independent arithmetic on synthetic inputs. Neither upstream code, package installation, skills, paid services nor integration tests were run. No IDs are allocated yet.

**2026 年 12 月 22 日。** 对照上述 main 固定提交的双语目录、历史检索记录和相关上游说明，复核 12 月 21 日检索发现的四项候选。这些是编辑检索所得，并非社区投稿，检索记录未显示关联关系或赞助。固定版本读取说明及相关源码，下列合成例题由独立算术核算。未运行上游代码、安装包、调用技能或付费服务，也未进行集成实测。暂不分配正式编号。

| Candidate / 候选 | Primary category / 主类 | Decision / 建议 |
|---|---|---|
| [alterlab-survey-analysis](#survey) | 04 Statistics and modelling / 统计分析与建模 | Include with scope / 限定收录 |
| [irt-psychometrics-edu](#irt) | 04 Statistics and modelling / 统计分析与建模 | Hold / 暂缓 |
| [alterlab-sem-psychometrics](#sem) | 04 Statistics and modelling / 统计分析与建模 | Include with scope / 限定收录 |
| [grade-sof](#grade) | 06 Appraisal and peer review / 证据评价与同行评议 | Hold / 暂缓 |

<a id="survey"></a>

## 1. alterlab-survey-analysis

**Source / 来源.** AlterLab-IEU · [SKILL.md](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/ef837de0630953922228d16e20f41ca160a8c187/skills/social-science-workflow/alterlab-survey-analysis/SKILL.md) · [design and variance](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/ef837de0630953922228d16e20f41ca160a8c187/skills/social-science-workflow/alterlab-survey-analysis/references/design_and_variance.md) · [Python versus R](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/ef837de0630953922228d16e20f41ca160a8c187/skills/social-science-workflow/alterlab-survey-analysis/references/python_vs_r.md) · [licence](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/ef837de0630953922228d16e20f41ca160a8c187/LICENSE) · [third-party notices](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/ef837de0630953922228d16e20f41ca160a8c187/THIRD_PARTY_NOTICES.md). Version 1.1.0 in the skill header.

| Criterion / 标准 | Evidence / 依据 |
|---|---|
| 1 Traceable / 可溯源 | Public original file, owner and revision verified. / 已读取原始公开文件并固定维护方及版本。 |
| 2 Reusable / 可复用 | Declares design variables, chooses variance estimator, estimates and reports design-based results. Includes R and Python recipes. / 声明设计变量、选择方差估计方法、估计并报告，提供 R 与 Python 示例。 |
| 3 Concrete / 用途明确 | Input synthetic survey responses, weights and provider design documentation; output weighted estimate, standard error, design report. / 输入合成调查响应、权重及设计说明，输出加权估计、标准误和设计报告。 |
| 4 Checkable / 可核查 | Outcomes 0, 1, 1, 0 with weights 1, 3, 4, 2 give a weighted mean of 0.70; unweighted mean is 0.50. For replicate SEs ask for provider scaling and reproduce with a second calculation. / 合成例的加权均值应为 0.70，未加权为 0.50；标准误另按提供方复制权重的方差系数独立复算。 |
| 5 Distinct / 独立价值 | k010 designs instruments and samples and explicitly routes design-based analysis here; k085 plans comparative experiments; k025 covers general statistics. This skill analyses the realised complex sample. / k010 负责问卷及抽样设计并明确指向此分析模块，k085 侧重跨国设计，k025 为一般统计。本项补充复杂样本实际分析。 |

**Access / 使用条件.** The skill frontmatter and repository licence declare MIT; third-party notices identify separate restrictions for four other skills. The parent [README](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/ef837de0630953922228d16e20f41ca160a8c187/README.md) documents Claude Code, Claude app and Agent Skills hosts, without platform testing here. Local routes need R survey/srvyr or Python svy and polars, sometimes uv and package downloads. No task-specific API key is declared. Model/host charges and package downloads are separate; use authorised runtimes only. Survey response, weight, design and subgroup fields are read by the host, and may be transmitted to a hosted model; destination/retention depend on that host. No dataset upload is prescribed for the local estimator. / 技能及仓库均标注 MIT，第三方声明对另外四项另有限制。上游说明列 Claude Code、Claude app 及 Agent Skills 宿主，未跨平台实测。依赖本地 R survey/srvyr 或 Python svy、polars，可能需 uv 下载包。未见该计算额外 API 密钥要求。宿主费用、下载权限和外传留存另核实。响应值、权重、设计变量及分组可能经托管模型处理，本地估计器未要求上传数据。

**Scope / 限定用途.** Recommend design-based weighted estimates and survey-variance planning. Do not assume clustering or stratification always changes variance in one direction; check design and estimator, including finite population correction if applicable. For provider-generated replicate weights, preserve their method, scales and treatment of missing data. The Python route is described as beta. The [OECD PISA analysis guidance](https://www.oecd.org/en/about/programmes/pisa/how-to-prepare-and-analyse-the-pisa-database.html) also requires combining plausible-value estimates and replicate variances for proficiency, which this generic skill does not demonstrate end to end. / 建议限定为复杂抽样加权估计和方差核查。分层或整群对方差的影响方向不能一概而论；按实际设计、FPC 及估计量处理。复制权重须依提供方方法、方差系数和缺失规则；Python 路径仍为 beta。未展示 PISA 能力合理值与复制权重的完整联合处理，不能直接作为 PISA 完整分析方案。

<a id="irt"></a>

## 2. irt-psychometrics-edu

**Source / 来源.** xjtulyc/awesome-rosetta-skills · [SKILL.md](https://github.com/xjtulyc/awesome-rosetta-skills/blob/6cffda43d7cd6c07c563e2f2e24a88a615bcf003/skills/20-education/irt-psychometrics-edu/SKILL.md) · [repository licence](https://github.com/xjtulyc/awesome-rosetta-skills/blob/6cffda43d7cd6c07c563e2f2e24a88a615bcf003/LICENSE) · [README](https://github.com/xjtulyc/awesome-rosetta-skills/blob/6cffda43d7cd6c07c563e2f2e24a88a615bcf003/README.md). Header version 1.0.0.

| Criterion / 标准 | Evidence / 依据 |
|---|---|
| 1 Traceable / 可溯源 | Original public file and owner verified. / 原始公开文件及维护方已核实。 |
| 2 Reusable / 可复用 | Binary response matrix and item parameters; examples for ICC/IIF, 2PL joint estimation and DIF. / 二值题项矩阵与项目参数，含特征曲线、信息函数、2PL 联合估计和 DIF 示例。 |
| 3 Concrete / 用途明确 | Educational assessment input; expected item parameters, information curves and DIF diagnostics. / 教育测验输入，预期产出项目参数、信息曲线与 DIF 诊断。 |
| 4 Checkable / 可核查 | Some elementary formulas are checkable, but the advertised Mantel–Haenszel estimator fails the table counterexample below. / 基础公式可核算，但声明的 MH 估计未通过下述列联表算术反例。 |
| 5 Distinct / 独立价值 | k056 (same source repository) includes Rasch in a wider learning analytics workflow; k057 is SEM. Dedicated 2PL/3PL curves and item diagnostics would extend coverage, subject to correction. / k056 同仓库条目在学习分析中涵盖 Rasch，k057 侧重 SEM。若修正，专门的 2PL/3PL 曲线和项目诊断有新增价值。 |

**Static finding / 静态发现.** In a single matching-score stratum, let reference have 50 correct and 50 incorrect, focal have 90 correct and 10 incorrect. The reference-versus-focal common odds ratio from the [NIST Mantel–Haenszel definition](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/mantel.htm) is (50 × 10)/(50 × 90) = 1/9. The code instead weights both reference cell counts by the focal total and omits the focal correct/incorrect split, giving 1.0 for this table. It can thus miss a strong DIF signal. The associated significance calculation also needs independent validation. Separately, the 2PL heading calls the procedure marginal MLE although the supplied function is joint gradient estimation, and the text does not supply a runnable Stocking–Lord equating procedure. For an explicitly supplied 2PL item with discrimination 2 and ability equal to difficulty, probability = 0.5 and item information = 1.0. That check can support a narrowly described curve example but does not validate calibration or DIF. / 单层匹配列联表中，参照组答对/答错各 50，目标组答对 90、答错 10。标准 MH 参照比目标优势比为 1/9，而代码分子分母只使用参照组答对/答错数与目标组总数，代入得到 1.0，可能遗漏明显的 DIF 信号。显著性计算亦需复核。2PL 标题称边际极大似然，实际示例为联合梯度估计；未找到可运行的 Stocking–Lord 等值步骤。已知 2PL 区分度为 2、能力等于难度时，作答概率 0.5、项目信息 1.0；这一单项核算只用于基础曲线检查。

**Access / 使用条件.** Header and root declare MIT. Documented hosts: Claude Code, Codex, Gemini CLI and Cursor. Python NumPy/SciPy/pandas/Matplotlib, optional R mirt/difR. No task-specific paid dependency is identified for synthetic local calculations, though packages and host inference have their own charges/requirements. Student response matrices and group membership can be sensitive; no remote analysis endpoint is specified, but host transfer/retention are unverified. / 技能头部及仓库均标注 MIT；声明四种宿主。依赖 Python 及可选 R 包。本地合成计算未见额外按量服务，宿主及安装费用另计。学生作答和群体标签有隐私风险，本技能未指定远程计算端点，宿主外传与留存未核实。

**Hold / 暂缓.** Revisit when a corrected MH odds ratio and significance method agree with an independent standard implementation (e.g. R difR or a correctly stratified table calculation), the calibration label and scale identification are clarified, and equating scope is supported. A separate, explicitly curve-only listing could be proposed for editorial approval if these issues remain. / 更正 MH 公式及显著性方法，与独立标准实现比较，澄清参数估计与量尺识别、等值范围后复核。若尚未修正，可另提仅限基础曲线演示的收录方案。

<a id="sem"></a>

## 3. alterlab-sem-psychometrics

**Source / 来源.** AlterLab-IEU · [SKILL.md](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/ef837de0630953922228d16e20f41ca160a8c187/skills/social-science-workflow/alterlab-sem-psychometrics/SKILL.md) · [fit and invariance](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/ef837de0630953922228d16e20f41ca160a8c187/skills/social-science-workflow/alterlab-sem-psychometrics/references/fit_and_invariance.md) · [omega helper source](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/ef837de0630953922228d16e20f41ca160a8c187/skills/social-science-workflow/alterlab-sem-psychometrics/scripts/omega.py) · [licence](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/ef837de0630953922228d16e20f41ca160a8c187/LICENSE) · [third-party notices](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/ef837de0630953922228d16e20f41ca160a8c187/THIRD_PARTY_NOTICES.md). Header version 1.0.2.

| Criterion / 标准 | Evidence / 依据 |
|---|---|
| 1 Traceable / 可溯源 | Original public file and helper source verified. / 原始公开技能及辅助源码已读取。 |
| 2 Reusable / 可复用 | CFA/EFA recipes and fit/reliability output structure; omega helper has input checks. / CFA/EFA 示例、拟合与信度输出框架，omega 辅助程序含输入检查。 |
| 3 Concrete / 用途明确 | Input a hypothetical one-factor model and standardised loadings; output fit report and model-based reliability. / 输入假设单因子模型及标准化载荷，输出拟合报告和模型信度。 |
| 4 Checkable / 可核查 | Three standardized loadings 0.8, 0.8, 0.8 with independent errors yield omega = 0.842105; reject an absolute loading above one in that formula. / 独立残差下三个标准化载荷均 0.8，omega 为 0.842105；绝对值大于 1 的载荷不应直接输入该公式。 |
| 5 Distinct / 独立价值 | k057 provides lavaan SEM; k058 reporting guidance includes invariance; k010 plans measurement. The proposed scope adds explicit Python reliability calculation and environment caveats. / k057 为 lavaan SEM，k058 报告指引涵盖不变性，k010 为测量设计。限定范围新增 Python 信度计算及依赖版本说明。 |

**Access / 使用条件.** MIT in header and root with the same third-party notice as survey analysis. Parent host documentation as above. Local semopy, factor_analyzer (documented scikit-learn/pandas version constraints), pingouin, optional girth or R psych/mirt. No additional API key declared; package acquisition and the host may require network or subscription. Scale responses, fitted covariance data and subgroup information can reach a hosted model; transfer destination and retention must be checked for the chosen host. / MIT 标注及第三方说明同上。依赖本地 semopy、factor_analyzer（有版本限制）、pingouin，可选 girth 或 R psych/mirt。未见该任务额外密钥要求，宿主及下载费用另核。量表、协方差和群体信息可能传给托管模型，具体接收者及留存取决于宿主。

**Scope / 限定用途.** Recommend CFA fit-report support and omega checks only for standardized single-factor loadings with independent residuals. The published [semopy multigroup implementation](https://semopy.com/docs/multigroup.html) fits groups separately; that alone cannot establish cross-group equality constraints. The skill describes the invariance sequence but gives no constrained multi-group implementation. Do not declare invariance or comparable latent means from separate fits. For that use, compare correctly constrained models, e.g. following the [lavaan multiple-groups tutorial](https://lavaan.ugent.be/tutorial/groups.html). Fit cutoffs are context-dependent and not automatic pass/fail criteria, especially with ordinal items. / 建议收录范围限 CFA 拟合报告辅助及符合单因子、标准化载荷、残差独立条件的 omega 核算。不变性章节仅给出流程，未给跨组等值约束的可执行实现；semopy 多组函数分别拟合各组，不能据此认定不变性或潜均值可比。另用正确约束模型核对；拟合阈值不作自动判定，序数题项须匹配估计方法。

<a id="grade"></a>

## 4. grade-sof

**Source / 来源.** HERRY423/BioCSSwitch · [SKILL.md](https://github.com/HERRY423/BioCSSwitch/blob/9f102278757bf1ee6cf7aeb73b476f562f6a9bca/packs/bio-audit/skills/grade-sof/SKILL.md) · [pack manifest](https://github.com/HERRY423/BioCSSwitch/blob/9f102278757bf1ee6cf7aeb73b476f562f6a9bca/packs/bio-audit/pack.json) · [GRADE server source](https://github.com/HERRY423/BioCSSwitch/blob/9f102278757bf1ee6cf7aeb73b476f562f6a9bca/packs/bio-audit/grade_server.py) · [upstream offline test source](https://github.com/HERRY423/BioCSSwitch/blob/9f102278757bf1ee6cf7aeb73b476f562f6a9bca/test/test_bio_offline.py) · [repository licence](https://github.com/HERRY423/BioCSSwitch/blob/9f102278757bf1ee6cf7aeb73b476f562f6a9bca/LICENSE) · [pack integration notes](https://github.com/HERRY423/BioCSSwitch/blob/9f102278757bf1ee6cf7aeb73b476f562f6a9bca/docs/packs.md).

| Criterion / 标准 | Evidence / 依据 |
|---|---|
| 1 Traceable / 可溯源 | Original public instructions, pack manifest and helper source read. / 已读取原始公开说明、清单及辅助源码。 |
| 2 Reusable / 可复用 | Structured outcome-level design, judgments and effect inputs to GRADE/SoF tools. / 按结局结构化输入研究设计、领域判断和效应量，调用 GRADE/SoF 工具。 |
| 3 Concrete / 用途明确 | Inputs synthetic evidence body with five domain judgments and reasons; output certainty assessment and SoF rows. / 输入合成证据体、五个领域判断及理由，输出确定性等级及汇总表。 |
| 4 Checkable / 可核查 | For a synthetic RCT body with all five domains addressed and one serious downgrade, high drops to moderate. Missing-domain behaviour described below is a material problem. / 合成 RCT 证据体五域均有判断、其中一域严重降级，High 应降为 Moderate；缺域默认处理构成实质问题。 |
| 5 Distinct / 独立价值 | k083 uses AMSTAR 2 to appraise review methods; k031/k080 pool effects; k076 mentions GRADE in a broader route. Dedicated outcome-level SoF adds a different output if the unresolved issue is addressed. / k083 评价综述方法，k031/k080 聚合效应，k076 在综合流程中提及 GRADE。本项结局层面的 SoF 有独立产出，但须先处理问题。 |

**Static finding / 静态发现.** The server's `grade_outcome` loop defaults each omitted domain to `not_serious` and an unrecognized rating to zero downgrade points. A synthetic RCT body with 500 participants and an empty domains object would therefore retain High in the inspected logic, without completed domain judgments. This is an inference from the code, not an observed run. [Cochrane Handbook Chapter 14](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-14) requires judging all five domains per outcome and documenting reasons. The code also warns about upgrades in the presence of downgrades but may still apply them; mixed study-design starting scores use an upstream heuristic that needs methodological validation. / 源码对缺省领域按无严重问题、无法识别的评级按零扣分处理。合成 500 人 RCT 证据体若不给任何领域判断，按所读逻辑可保留 High，未完成五域评价。此为源码推断，并非实测。Cochrane 手册第 14 章要求逐结局评价五域并说明理由。程序对降级后再升级会警告但仍可能计分，混合设计起始等级的启发式亦待方法学验证。

**Access / 使用条件.** Repository root declares MIT; no separate skill or pack licence was found at the checked paths. Record repository-level evidence only. Manifest lists Python 3, local MCP service, shared _lib, and bio-lit dependency. The grading server declares no environment key; evidence verification and other pack tools may query PubMed, Crossref and ClinicalTrials.gov with study identifiers. The parent project describes Claude Science integration with configurable external inference providers; associated fees, auth, endpoint, retention and independent host compatibility are not established. Do not use its virtual-login path as a prerequisite for this catalogue. A standalone supported MCP configuration or guidance-only route would need documentation. Never send unpublished manuscripts, participant records, credentials or patient data for review. / 根目录声明 MIT，所查路径未找到单独技能或 pack 许可，暂记仓库级依据。清单含 Python 3、本地 MCP、共享 _lib 和 bio-lit。评级服务本身未声明环境密钥，证据核验等可能向 PubMed、Crossref、ClinicalTrials.gov 发送研究标识；上游宿主集成可使用不同推理服务，费用、认证、数据接收及留存未核实，独立宿主兼容性待确认。不将其虚拟登录路径作为本目录使用前提；需有独立受支持的 MCP 配置或纯指南路线。仅用合成输入。

**Hold / 暂缓.** Require explicit handling of missing/unknown domain ratings, documented reasons, and a supported independent workflow; compare complete and incomplete synthetic cases against a human GRADE assessment. Keep evidence certainty separate from recommendation strength; education adaptations need context-specific judgments. / 要求缺失或未知领域评级不得默认为无严重问题，明确理由及独立可用流程，并将完整与缺失合成案例同人工 GRADE 判断比较。确定性与推荐强度须分开，教育场景需领域化判断。

## Next editorial action · 后续决定

For the proposed v1.7.0, seek approval for two scoped additions. Keep two held candidates in this record. The published catalogue remains at 87 skills in 44 repositories and ten worked examples until approved changes are merged. Do not assign IDs or change existing review dates in this review PR.

v1.7.0 建议先审批两项限定用途候选，另外两项保留暂缓记录。获批并合并前，目录仍为 87 项技能、44 个来源仓库、10 条练习。此审核 PR 不分配编号，不改既有审核日期。

## Maintainer decision · 维护者决定

22 December 2026 · [PR #10](https://github.com/Epistely/awesome-ai-research-skills/pull/10) merged. The maintainer approved the two scoped additions for the v1.7.0 PR on 22 December 2026. Assign [k088](README.md#k088) to survey weighted-estimate and variance checks, and [k089](README.md#k089) to CFA fit reporting and omega checks with the specified assumptions. The original review date and evidence level remain unchanged. These additions await merge of the catalogue PR. The other two candidates remain on hold and have no IDs.

2026 年 12 月 22 日 · PR #10 已合并，维护者批准两项限定用途进入 v1.7.0 PR。[k088](README.zh-CN.md#k088) 限加权估计与方差方法核查，[k089](README.zh-CN.md#k089) 限 CFA 拟合报告与指定假设下的 omega 核算。原审核日期和证据层级不变。目录 PR 合并前尚未发布；另外两项继续暂缓，不分配编号。

## Catalogue merge · 目录合并

22 December 2026 · [PR #12](https://github.com/Epistely/awesome-ai-research-skills/pull/12) merged. The v1.7.0 catalogue includes k088 and k089 only within the scopes above. The [IRT/DIF](#irt) and [GRADE/SoF](#grade) decisions remain on hold, with no catalogue IDs or entries. The review dates and documentation-only evidence level are unchanged.

2026 年 12 月 22 日 · PR #12 已合并，v1.7.0 仅在上述限定用途内收录 k088、k089。[IRT/DIF](#irt) 与 [GRADE/SoF](#grade) 保持暂缓，不分配编号，不进入目录。原审核日期和仅文档审核的证据层级不变。
