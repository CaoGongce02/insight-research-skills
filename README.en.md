# ![Insight Research Skills · 见地](assets/insight.svg)

<p align="center"><a href="#install">Install</a> · <a href="PRINCIPLES.en.md">Research principles</a> · <a href="templates/PROJECT.md">Project template</a> · <a href="README.md">简体中文</a></p>

These are the seven skills I use for machine learning research with Claude Code and Codex. The skill instructions are in Chinese.

| Skill | What it does |
| --- | --- |
| [research-exploration](skills/research-exploration/SKILL.md) | Compare past experiments with the literature to find results that still need an explanation. |
| [story-and-experiments](skills/story-and-experiments/SKILL.md) | Work out what each explanation predicts and design an experiment to tell them apart. |
| [mock-review](skills/mock-review/SKILL.md) | Review the outline and main results table before drafting. Identify missing evidence and estimate how long the extra experiments would take. |
| [paper-writing](skills/paper-writing/SKILL.md) | Draft and revise a paper using strong papers in the field as references. Check the numbers and citations. |
| [paper-figures](skills/paper-figures/SKILL.md) | Design figures and tables, write captions and check legibility at publication size. |
| [rebuttal](skills/rebuttal/SKILL.md) | Separate questions that need a new experiment from those that need clarification, then draft a point-by-point reply. |
| [advisors-and-readers](skills/advisors-and-readers/SKILL.md) | Ask another model for alternative explanations, or give it just the draft and see what it takes to be the main finding. |

I left a space in the [project template](templates/PROJECT.md) for the researcher to record which explanation they favour and what would change their mind. Keep that prediction and record the results separately.

## Install

Requires Git and Python 3 on macOS or Linux.

```bash
git clone https://github.com/CaoGongce02/insight-research-skills.git
cd insight-research-skills
```

| Client | Install all seven skills | Example in a new session |
| --- | --- | --- |
| Claude Code | `python3 install.py claude` | `/story-and-experiments` |
| Codex | `python3 install.py codex` | `$story-and-experiments` |

[The installer](install.py) creates symbolic links, so keep the repository where it is. If a name is already in use, the installer stops without overwriting anything.

<details>
<summary>Install one skill, update or uninstall</summary>

For Claude Code, replace `codex` with `claude`.

```bash
python3 install.py codex story-and-experiments  # install one skill
python3 install.py codex --dry-run              # preview the links
git pull --ff-only                              # update
python3 install.py codex --unlink               # remove only links to this checkout
```

</details>

<details>
<summary>Use the research principles and project template</summary>

Copy the [principles](PRINCIPLES.en.md) and [project template](templates/PROJECT.md) to your project root and adapt them as needed. For Claude Code, add `@./PRINCIPLES.en.md` and `@./PROJECT.md` on separate lines in `CLAUDE.md`. For Codex, ask it in `AGENTS.md` to read those files first.

</details>

Use mock review only for your own work. Do not send peer reviews or confidential material to external models. See the [research principles](PRINCIPLES.en.md).

## A personal note

I started using Claude Code for research in the second half of 2025. By December 23, 2026, the private skills repository I’d started in late June had 507 commits.

The instructions grew longer, then shorter. At first, whenever the model got something wrong, I added a rule. A model update would take care of some of those problems. In other cases the AI had remembered the rule perfectly well. I’d changed my mind.

The better the models get, the more inclined I am to write down just what I think is worth doing in research and how I go about it. I’m happy to leave the details to the model.

After all, had I been very successful a year ago in aligning AI with myself, and had I kept it perfectly aligned ever since, I’d now have quite a job getting free of the person I was a year ago.

Feel free to adapt these skills to the way you do research. I’d love to [hear from you](https://github.com/CaoGongce02/insight-research-skills/issues), especially about which instructions helped and which got in the way.

We’ll keep revising them. In the end, I hope we’re left with questions we’d still ask ourselves if we did research without AI.

---

[Contribute](CONTRIBUTING.md) · [Cite](CITATION.cff) · [Apache-2.0](LICENSE) · With thanks to the open-source community and the skills guides from [Anthropic](https://code.claude.com/docs/en/skills) and [OpenAI](https://developers.openai.com/codex/skills/). Research behind mock review is cited in [the skill](skills/mock-review/SKILL.md).
