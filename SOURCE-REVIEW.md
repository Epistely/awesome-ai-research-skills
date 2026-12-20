# Source and licence review · 来源与许可复核

2026-12-20 · [Directory](README.md) · [中文目录](README.zh-CN.md) · [Access](ACCESS.md) · [使用条件](ACCESS.zh-CN.md)

We reviewed ten entries at the revisions linked below. The seven original source repositories remain in the catalogue. No upstream code was run or bundled. / 本次复核 10 项，以下链接固定到核查版本。保留原有 7 个来源仓库，未运行或打包上游代码。

<a id="notebook"></a>

## k021 · Historical notebook templates / 历史笔记本模板

[k021 · openai](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/jupyter-notebook/SKILL.md)

The [deprecation notice](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/README.md) directs readers to OpenAI Plugins. The original `jupyter-notebook` still has its own [Apache-2.0 file](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/jupyter-notebook/LICENSE.txt). We pinned the historical instructions for reproducibility.

For a current alternative, see [Data Analytics](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/data-analytics/README.md) and [jupyter-notebooks](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/data-analytics/skills/jupyter-notebooks/SKILL.md). The [plugin manifest](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/data-analytics/.codex-plugin/plugin.json) lists version 0.2.8 as Proprietary. We found no explicit one-to-one migration statement. The alternative is outside the 87 entries. Do not transfer the historical licence to it.

OpenAI 已将旧仓库标为弃用，建议改查插件库。k021 固定到仍可读取的旧版说明，其目录附 Apache-2.0 许可。现行 Data Analytics 插件中的复数名技能可用于相似任务，插件清单标注 Proprietary。未核实两者存在一对一迁移关系，故不替换原条目，也不沿用旧许可。替代方案不计入目录数量。

<a id="unknown"></a>

## Link only · 仅保留链接

We inspected each SKILL.md, the root README and common licence paths at the root and along the skill path. Checks included LICENSE, LICENSE.md, LICENSE.txt, LICENCE, COPYING and NOTICE, plus searches for “license” and “copyright”. These checks cannot rule out separate grants. / 查阅技能说明、根目录介绍、根目录至技能所在目录的常见许可文件，并检索许可及版权关键词。未查到明确依据仍可能存在另行授权。

| Skill / 技能 | Repository evidence / 仓库依据 | Open question / 待确认 |
|---|---|---|
| [k022](https://github.com/jeremy-allen/claude-skills/blob/f3a6573966bae0e239f5250592035f6064bd69a4/developing-packages-r/SKILL.md) | [jeremy-allen](https://github.com/jeremy-allen/claude-skills/blob/f3a6573966bae0e239f5250592035f6064bd69a4/README.md) | Terms for the R package instructions / R 包开发说明的许可 |
| [k063](https://github.com/Hronrad/qualitative-research-coding-skill/blob/57bb2e4a3ad712559b29cb210341366448546800/SKILL.md) | [Hronrad](https://github.com/Hronrad/qualitative-research-coding-skill/blob/57bb2e4a3ad712559b29cb210341366448546800/README.md) | Scope for instructions and helper scripts / 编码说明与辅助脚本的许可范围 |
| [k069](https://github.com/yjm110517/jamovi-analysis/blob/84f0158f7b9bffc8f3af391b42343465d14b3f15/SKILL.md) | [yjm110517](https://github.com/yjm110517/jamovi-analysis/blob/84f0158f7b9bffc8f3af391b42343465d14b3f15/README.md) | Terms for the wrappers independently of jamovi / 须单独核实封装脚本的许可，不能套用 jamovi 条款 |
| [k079](https://github.com/chelsea-homann/siop_2026_llm_master_tutorial/blob/28e864354271afc951553642e579a247dba6ded3/boundaries/lpa-boundaries/SKILL.md) | [chelsea-homann](https://github.com/chelsea-homann/siop_2026_llm_master_tutorial/blob/28e864354271afc951553642e579a247dba6ded3/README.md) | README refers to a licence file we could not locate / 介绍提及许可文件，核查路径中未找到 |

Keep the four links and original summaries. Before bundling, obtain a dated licence or permission covering the specific files. [GitHub guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository). / 四项仅保留链接与自撰摘要，打包前需取得明确覆盖相关文件的许可依据。

<a id="daaf"></a>

## DAAF · Repository terms / 仓库级许可

[k060 · DAAF-Contribution-Community](https://github.com/DAAF-Contribution-Community/daaf/blob/99ac264e893419a8ea8202bd1c70fa3b456d44b0/.claude/skills/education-data-source-meps/SKILL.md) · [k072 · DAAF-Contribution-Community](https://github.com/DAAF-Contribution-Community/daaf/blob/99ac264e893419a8ea8202bd1c70fa3b456d44b0/.claude/skills/synthetic-data-workflow/SKILL.md) · [k073 · DAAF-Contribution-Community](https://github.com/DAAF-Contribution-Community/daaf/blob/99ac264e893419a8ea8202bd1c70fa3b456d44b0/.claude/skills/science-communication/SKILL.md)

The [README](https://github.com/DAAF-Contribution-Community/daaf/blob/99ac264e893419a8ea8202bd1c70fa3b456d44b0/README.md) and [citation metadata](https://github.com/DAAF-Contribution-Community/daaf/blob/99ac264e893419a8ea8202bd1c70fa3b456d44b0/CITATION.cff) declare LGPL-3.0-or-later. [COPYING.LESSER](https://github.com/DAAF-Contribution-Community/daaf/blob/99ac264e893419a8ea8202bd1c70fa3b456d44b0/COPYING.LESSER) incorporates the [GPLv3 text](https://github.com/DAAF-Contribution-Community/daaf/blob/99ac264e893419a8ea8202bd1c70fa3b456d44b0/LICENSE) with additional permissions. Record the project declaration at repository level. Check individual components before reuse.

项目说明与引用元数据均声明 LGPL-3.0-or-later。COPYING.LESSER 说明其纳入 GPLv3 条款并附加许可，因此两份文本并列不能据此推断可任选许可。三项均仅记录仓库级依据，复用前另查组件。

<a id="nc"></a>

## Noncommercial terms · 非商业限制

[k075 · scdenney](https://github.com/scdenney/open-science-skills/blob/9048a976bf56a5a245a9eb846a697b71d5447475/codex/text-classification/SKILL.md) · [k085 · scdenney](https://github.com/scdenney/open-science-skills/blob/9048a976bf56a5a245a9eb846a697b71d5447475/codex/cross-national-design/SKILL.md)

The [repository licence](https://github.com/scdenney/open-science-skills/blob/9048a976bf56a5a245a9eb846a697b71d5447475/LICENSE) specifies [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Retain the repository-level flag for both skills. Check attribution, change notices and intended use separately from any model or dataset terms.

仓库许可为 CC BY-NC 4.0，两项保留仓库级非商业标记。署名、修改说明与用途须逐项核对，模型和数据集条款另查。

[Submit a correction / 提交更正](CONTRIBUTING.md) with the ID, source revision and applicable terms. / 请附编号、上游版本与适用条款。
