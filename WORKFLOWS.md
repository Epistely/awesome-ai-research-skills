# Research workflows in practice

**Epistely · v1.5.0**　[English](WORKFLOWS.md) · [简体中文](WORKFLOWS.zh-CN.md) · [Directory](README.md) · [Access](ACCESS.md)

**Start with WF06.** Use pen and paper or an approved assistant. Copy just the practice block. Work out the result independently before opening the answer. Then vary one condition and check whether the conclusion changes.

Epistely wrote these fictional exercises. They need no installation, external registration or extra API calls. A host may still charge for use. The three skills per workflow are suggested steps. They have not been tested as a chain. Directory IDs are links, not executable commands.

<a id="start"></a>

## Choose a task

| Exercise | Deliverable |
|---|---|
| [WF01 · From an interest to an answerable question](#wf01) | One-page question sheet |
| [WF02 · Reports versus studies in a systematic review](#wf02) | Screening log and study linkage table |
| [WF03 · Cross-checking a meta-analysis](#wf03) | Effect ledger and pooled estimate |
| [WF04 · Developing an education questionnaire](#wf04) | Item blueprint, scoring key and pilot plan |
| [WF05 · A psychology reaction-time experiment](#wf05) | Trial schedule, timing check and exclusion rules |
| [WF06 · Evaluating a school outreach activity](#wf06) | Participant flow, descriptive results and a school brief |
| [WF07 · Interviews and reflexive thematic analysis](#wf07) | Quotation trail and reflexive memo |
| [WF08 · Preflight for PISA-style data](#wf08) | Weight checks, per-PV estimates and outstanding requirements |
| [WF09 · Reproducing one reported statistic](#wf09) | Minimal reproduction log and discrepancy decision |
| [WF10 · Manuscript writing and submission checks](#wf10) | Results paragraph, claim ledger and submission checklist |

## Using installed skills

1. Open the skill name for its task and upstream instructions. Open its ID for a check. Review access conditions before allowing file access, network calls or writes.
2. In a compatible host select the installed skill and fill in the template. Pass only reviewed outputs forward. If the skill is unavailable, record the exercise as manual.
3. Before using real data, revisit the population, unit of analysis, method, missingness and permissions. Replace all practice values.

```text
Perform only {step}. Use the installed {full skill name} on {approved input}.
Return {deliverable}, evidence, calculations, uncertainties and decisions for human review.
If unavailable, say it did not run. Do not connect, upload, submit or overwrite originals without permission.
```

<a id="wf01"></a>

## WF01 · From an interest to an answerable question

**Output**　One-page question sheet

1. [scientific-brainstorming](README.md#k001) · [k001](REVIEW.md#k001)　List two explanations
2. [hypothesis-generation](README.md#k002) · [k002](REVIEW.md#k002)　derive observable predictions
3. [preregistration](README.md#k011) · [k011](REVIEW.md#k011)　draft commitments for author review

**Access and data**　No registry needed for drafting. Remove school names and project IDs. Review disclosure before registration.

```text
Fictional study. Year 7 pupils attend a university lab day. The same science interest scale is administered before and one day later, with no comparison group. Give one answerable question, primary outcome and paired analysis plan, plus two rival explanations and the data needed to distinguish them. Draft only. Do not register.
```

<details>
<summary>Reveal the worked answer and checks</summary>

Ask how much the mean interest score changed by the next day among matched pupils. Use follow-up minus baseline. Report matched N, mean change and an interval. Novelty and sustained interest could both produce a rise. A later wave could test persistence.

**Human check**　Stop the paired analysis if records cannot be linked. A further wave alone cannot identify the causal effect.

**Change one condition**　Change the question to whether the event caused improvement. Require a comparison design and identification assumptions.

</details>

[↑ Back to tasks](#start)

<a id="wf02"></a>

## WF02 · Reports versus studies in a systematic review

**Output**　Screening log and study linkage table

1. [systematic-review-prisma](README.md#k015) · [k015](REVIEW.md#k015)　Define eligibility
2. [systematic-screening](README.md#k016) · [k016](REVIEW.md#k016)　deduplicate and screen reports
3. [literature-review](README.md#k017) · [k017](REVIEW.md#k017)　link reports using supplied material only

**Access and data**　No live search here. Real databases may require subscriptions. Check full-text rights. Use k017 for a closed corpus.

```text
Use only these fictional records. Include controlled science outreach studies of interest in pupils aged 12–16. R1 is eligible trial A, age 13. R2 duplicates R1 exactly. R3 is a distinct eligible follow-up report of A. R4 is an adult trial excluded by title. R5 is eligible trial B, age 15. All requested texts were obtained. Return each disposition and counts for screening, full-text assessment, included reports and distinct studies.
```

<details>
<summary>Reveal the worked answer and checks</summary>

Five records → remove R2 → screen four → exclude R4 → assess and include three reports. Link R1 and R3 to A and R5 to B. Two independent studies.

**Human check**　Cross-check registration, site, sample and dates. Shared authorship alone is insufficient. Archive search strings, dates, exports and adjudication for the live review.

**Change one condition**　Make R3 another exact copy of R1. Expect two reports and two studies.

</details>

[PRISMA 2020](https://www.prisma-statement.org/prisma-2020-flow-diagram) · [Cochrane §4](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04)　[↑ Back to tasks](#start)

<a id="wf03"></a>

## WF03 · Cross-checking a meta-analysis

**Output**　Effect ledger and pooled estimate

1. [pdf](README.md#k018) · [k018](REVIEW.md#k018)　Verify headers and units
2. [meta-analysis-r](README.md#k031) · [k031](REVIEW.md#k031)　plan pooling in R
3. [meta-analysis](README.md#k080) · [k080](REVIEW.md#k080)　independently recompute weights and interval

**Access and data**　Arithmetic suffices. Live k031 and k080 runs require R and Python respectively. Share only necessary aggregates.

```text
Fictional table. Independent studies A and B report mean differences 0.20 and 0.60 with SEs 0.10 and 0.20. Scale, time and direction match. Under a common-effect inverse-variance model show weights, pooled estimate, SE and normal 95% interval. Show arithmetic. Do not claim to have run R.
```

<details>
<summary>Reveal the worked answer and checks</summary>

Weights 1/SE² are 100 and 25. Estimate (100×0.20+25×0.60)/125 = 0.28. SE = √(1/125) ≈ 0.08944. Interval ≈ [0.105, 0.455].

**Human check**　Check SE versus SD. Stop independent pooling if samples overlap. Justify the model against the estimand and effect assumptions.

**Change one condition**　Change B’s SE to 0.10. Equal weights give 0.40.

</details>

[Cochrane §10.3](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10)　[↑ Back to tasks](#start)

<a id="wf04"></a>

## WF04 · Developing an education questionnaire

**Output**　Item blueprint, scoring key and pilot plan

1. [alterlab-survey-design](README.md#k010) · [k010](REVIEW.md#k010)　Define constructs
2. [survey-designer](README.md#k007) · [k007](REVIEW.md#k007)　revise items and plan cognitive interviews
3. [medical-stat-structural-eq](README.md#k057) · [k057](REVIEW.md#k057)　specify a candidate measurement model

**Access and data**　No proprietary scale needed here. Verify translation and usage rights for existing measures. k057 uses R/lavaan with medical examples.

```text
Practice item: “I enjoy science and I am good at experiments.” Separate interest and self-efficacy into two single-focus items and suggest a cognitive probe. Another item says “I have no interest in science activities.” Reverse a response of 2 on a 1–5 scale. Can these items alone validate two factors?
```

<details>
<summary>Reveal the worked answer and checks</summary>

Examples are “I enjoy exploring science questions” and “I feel confident completing the assigned experiment independently.” Probe which experiment came to mind. Reverse score 6−2=4. Expand each item pool and check identification first.

**Human check**　These are draft items. Examine content coverage, response processes, piloting, independent validation and group comparability.

**Change one condition**　A missing response must remain missing after reversal.

</details>

[↑ Back to tasks](#start)

<a id="wf05"></a>

## WF05 · A psychology reaction-time experiment

**Output**　Trial schedule, timing check and exclusion rules

1. [experimental-design](README.md#k004) · [k004](REVIEW.md#k004)　Balance conditions
2. [psychopy-experiment](README.md#k061) · [k061](REVIEW.md#k061)　design a PsychoPy timing check
3. [preregistration](README.md#k011) · [k011](REVIEW.md#k011)　document quality rules in advance

**Access and data**　Plan on paper. Live testing needs PsychoPy and display hardware. Use dummy IDs.

```text
Fictional pilot. A 60 Hz display should show a target for 100 ms. Conditions A and B each occur four times. Give two complementary orders, nominal frames, timing log fields and a draft dropped-frame rule. Do not assume calibration.
```

<details>
<summary>Reveal the worked answer and checks</summary>

Try ABBA BAAB and BAAB ABBA. Nominal count = 100×60/1000 = 6 frames. Log trial, condition, actual flips, frame intervals, key and reaction time. Flag and retain anomalous trials.

**Human check**　Inspect refresh and interval logs on the target hardware. Fix thresholds and sensitivity checks before collecting data. The exercise does not verify physical duration.

**Change one condition**　At 75 Hz the target is 7.5 frames. One fixed integer-frame presentation cannot match it exactly.

</details>

[PsychoPy](https://psychopy.org/general/timing/millisecondPrecision.html)　[↑ Back to tasks](#start)

<a id="wf06"></a>

## WF06 · Evaluating a school outreach activity

**Output**　Participant flow, descriptive results and a school brief

1. [data-cleaning-pipeline](README.md#k059) · [k059](REVIEW.md#k059)　Check matching keys
2. [statistical-analysis](README.md#k025) · [k025](REVIEW.md#k025)　compute paired change
3. [science-communication](README.md#k073) · [k073](REVIEW.md#k073)　write feedback for the school

**Access and data**　No online calculation needed. Process real pupil records only in an approved environment. Check small-group disclosure before sharing.

```text
Synthetic single-group activity, interest scored 1–5. Pre/post pairs are A(2,4), B(3,3), C(5,missing), D(2,3). Give matched N, attrition, matched means, mean change and one sentence for teachers. Discuss causality.
```

<details>
<summary>Reveal the worked answer and checks</summary>

Four at baseline, three pairs, 25% attrition. Matched means 7/3 and 10/3. Changes 2, 0 and 1 average +1. “Among the three pupils who completed both surveys, average interest rose by one point.”

**Human check**　Do not subtract the full baseline mean of 3 from the matched post-test mean. The dropout had a high baseline. Selection, maturation and repeated testing remain plausible.

**Change one condition**　Remove the matching key. Report separate distributions and avoid claims about individual change.

</details>

[↑ Back to tasks](#start)

<a id="wf07"></a>

## WF07 · Interviews and reflexive thematic analysis

**Output**　Quotation trail and reflexive memo

1. [qualitative-inquiry](README.md#k006) · [k006](REVIEW.md#k006)　Inspect interview context
2. [thematic-analysis](README.md#k071) · [k071](REVIEW.md#k071)　develop tentative themes
3. [qualitative-research-coding-skill](README.md#k063) · [k063](REVIEW.md#k063)　trace interpretations to excerpts

**Access and data**　Fictional text suffices. Distinctive events or roles can identify speakers. Reuse terms for k063 remain unclear.

```text
Fictional pupil extracts. A “I liked adjusting the instrument myself.” B “I was afraid of pressing the wrong button, so my classmate did it.” C “I only tried after the teacher said I could try again.” Use reflexive thematic analysis. Return initial codes, one provisional theme, a rival reading and a reflexive note. Keep IDs. Do not invent quotes.
```

<details>
<summary>Reveal the worked answer and checks</summary>

A enjoys control. B defers to avoid mistakes. C tries after reassurance. A tentative theme is “The cost of trying shapes who participates.” Prior familiarity could also matter. Reflect on assumptions that hands-on work always helps.

**Human check**　Three extracts cannot establish saturation. Revisit quotations and contrasting cases. Separate participant language from interpretation. Use k063 only for the audit trail.

**Change one condition**　Remove C. Permission to retry is no longer directly evidenced.

</details>

[Braun & Clarke](https://www.thematicanalysis.net/doing-reflexive-ta/)　[↑ Back to tasks](#start)

<a id="wf08"></a>

## WF08 · Preflight for PISA-style data

**Output**　Weight checks, per-PV estimates and outstanding requirements

1. [data-cleaning-pipeline](README.md#k059) · [k059](REVIEW.md#k059)　Check variables and weights
2. [statistical-analysis](README.md#k025) · [k025](REVIEW.md#k025)　calculate a point estimate
3. [stats-reporting-audit](README.md#k051) · [k051](REVIEW.md#k051)　audit conditions for inference

**Access and data**　Arithmetic only here. A real study needs suitable survey software. No end-to-end PISA skill is verified in this directory. Do not upload real microdata for this exercise.

```text
Toy data only. Two pupils have (weight,PV1,PV2) of (1,400,420) and (3,500,480). Compute each weighted mean and combine. What must be withheld without replicate weights and cycle documentation? Do not invent real variable names or standard errors.
```

<details>
<summary>Reveal the worked answer and checks</summary>

PV1 gives (400+3×500)/4=475. PV2 gives (420+3×480)/4=465. Combined estimate 470. Withhold SEs, confidence intervals and significance tests.

**Human check**　For real data verify all PVs, final and replicate weights, and variance factors for the cycle. Run the same model per PV. Combine sampling and imputation variance following the official procedure. Do not generalise shortcuts from this mean to regression.

**Change one condition**　If both weights are 1 the combined mean is 450.

</details>

[OECD PISA](https://www.oecd.org/en/about/programmes/pisa/how-to-prepare-and-analyse-the-pisa-database.html)　[↑ Back to tasks](#start)

<a id="wf09"></a>

## WF09 · Reproducing one reported statistic

**Output**　Minimal reproduction log and discrepancy decision

1. [reproducibility-audit](README.md#k023) · [k023](REVIEW.md#k023)　Freeze target and revision
2. [data-cleaning-pipeline](README.md#k059) · [k059](REVIEW.md#k059)　reconstruct the sample
3. [stats-reporting-audit](README.md#k051) · [k051](REVIEW.md#k051)　compare estimates at the reported precision

**Access and data**　No download needed. Review third-party scripts before isolated execution and check restricted-data permissions.

```text
Synthetic package v1. Table 2 reports a complete-case mean of 0.31 at two decimals. Values are 0.300, 0.328 and missing. Report denominator, exclusions, raw mean, display value and decision. State whether author code was actually run.
```

<details>
<summary>Reveal the worked answer and checks</summary>

Three rows, one excluded, denominator two. 0.628/2=0.314, displayed as 0.31. This statistic agrees at the reported precision. No author code is supplied and the full analysis remains unverified.

**Human check**　For a live reproduction record file versions, environment, seed, command and failures. Check denominators, filters and precision first.

**Change one condition**　Coding the missing entry as zero gives about 0.2093 and should fail.

</details>

[↑ Back to tasks](#start)

<a id="wf10"></a>

## WF10 · Manuscript writing and submission checks

**Output**　Results paragraph, claim ledger and submission checklist

1. [science-research-writing](README.md#k046) · [k046](REVIEW.md#k046)　Draft from the table
2. [stats-reporting-audit](README.md#k051) · [k051](REVIEW.md#k051)　audit denominators and claims
3. [sci-ssci-polishing](README.md#k048) · [k048](REVIEW.md#k048)　polish and compare again

**Access and data**　Use only the fictional table. Check venue rules using public information. Keep unpublished drafts out of external services without permission.

```text
Fictional Table 1. Cross-sectional survey, 240 recruited, 198 complete records. Pearson r between science interest and career aspirations is .32. Draft claim “Outreach significantly improved career choices for all pupils.” Write one defensible results sentence, list removed claims and identify submission checks. Do not add p values, citations or submit anything.
```

<details>
<summary>Reveal the worked answer and checks</summary>

Among the 198 pupils with complete data, science interest was positively correlated with career aspirations (r = .32). Remove causal attribution, significance, actual career choice and generalisation to all pupils.

**Human check**　Trace each claim to Table 1. Check missing data, intervals, anonymous attachments, ethics, author approval and current venue rules.

**Change one condition**　Change r to −.32. The direction must reverse while the analysis N stays 198.

</details>

[↑ Back to tasks](#start)

## Review record

Copy once per run. Retain failures and discrepancies. Keep restricted data out of public issues.

```text
Workflow / date / reviewer
Mode (manual, assistant, installed skill)
Host / model / skill name and version or commit
Input provenance and authorisation
Expected result and independent calculation
Observed output and evidence location
Result after changing one condition
Verdict (pass, revise, insufficient information, not run) and reason
Approved handoff
```
