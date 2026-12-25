# ![见地 · Insight Research Skills](assets/insight.svg)

<p align="center"><a href="#安装">安装</a> · <a href="PRINCIPLES.md">研究准则</a> · <a href="templates/项目页.md">项目页模板</a> · <a href="README.en.md">English</a></p>

这是我做机器学习研究时用的七个 Skills，支持 Claude Code 和 Codex。

| Skill | 用途 |
| --- | --- |
| [科研探索](skills/research-exploration/SKILL.md) | 对照已有文献和自己的实验结果，找出还没解释的现象。 |
| [故事与实验](skills/story-and-experiments/SKILL.md) | 同一个现象有几种解释时，列出各自的预测，设计能区分它们的实验。 |
| [模拟审稿](skills/mock-review/SKILL.md) | 动笔前，拿提纲和实验主表做一次预审，看看还缺哪些证据，补实验要多久。 |
| [论文写作](skills/paper-writing/SKILL.md) | 参照同领域的好论文起草和改稿，核对数据和引用。 |
| [论文图表](skills/paper-figures/SKILL.md) | 设计图表，撰写图注，按实际刊印尺寸检查标注是否清晰。 |
| [回复审稿人](skills/rebuttal/SKILL.md) | 分清哪些问题需要补实验，哪些需要澄清，逐条起草回复。 |
| [参谋与读者](skills/advisors-and-readers/SKILL.md) | 请另一个模型提供思路，或只给它看初稿，看它如何概括论文的发现。 |

[项目页](templates/项目页.md)有一栏留给研究者自己填：实验前，写明自己倾向哪种解释、什么结果会让自己改主意。实验做完，把结果记在原先的判断下面。

## 安装

macOS 或 Linux，需 Git 和 Python 3。

```bash
git clone https://github.com/CaoGongce02/insight-research-skills.git
cd insight-research-skills
```

| 客户端 | 全部安装 | 调用示例（新会话） |
| --- | --- | --- |
| Claude Code | `python3 install.py claude` | `/story-and-experiments` |
| Codex | `python3 install.py codex` | `$story-and-experiments` |

[安装脚本](install.py)创建符号链接，请保留仓库目录。遇到同名文件或目录时，安装会停止，不会覆盖。

<details>
<summary>单独安装、更新与卸载</summary>

以 Codex 为例。Claude Code 用户将 `codex` 换成 `claude`。

```bash
python3 install.py codex story-and-experiments  # 只安装「故事与实验」
python3 install.py codex --dry-run              # 预览安装路径
git pull --ff-only                              # 更新
python3 install.py codex --unlink               # 只移除指向本仓库的链接
```

</details>

<details>
<summary>在课题中使用研究准则和项目页</summary>

把[研究准则](PRINCIPLES.md)和[项目页模板](templates/项目页.md)复制到课题根目录，按需修改。Claude Code 用户把[这两行](templates/CLAUDE.md)加入 `CLAUDE.md`；Codex 用户在 `AGENTS.md` 里写「先读 PRINCIPLES.md 和 项目页.md」。

</details>

模拟审稿仅用于自己的研究。请勿将评审原文或保密材料发给外部模型。详见[研究准则](PRINCIPLES.md)。

## 写在最后

我从 2025 年下半年开始用 Claude Code 做科研。2026 年 6 月底建的自用 Skills 仓库，到 12 月 23 日有了 507 次提交。

大体上是从简到繁，再从繁到简。起初 AI 哪儿做得不好，我就往里添一条。后来模型一更新，许多事不用教了。还有些规矩，AI 倒是记住了，我自己先改了主意。

模型越强，我倒越倾向于在 Skills 里只写些世界观和方法论层面的东西。至于具体怎么做，不妨让它自己拿主意。

毕竟，倘若一年前的我十分成功地使人工智能与自己对齐了，并且在此后的一年里始终维持着这种对齐，那么今天的我恐怕要花上相当大的力气，才能摆脱一年前的自己。

欢迎大家按自己对科研的理解来改，也欢迎[提意见](https://github.com/CaoGongce02/insight-research-skills/issues)。我尤其想听听，哪一条帮了你的忙，哪一条反倒碍事。

我们还会继续迭代。我希望最后留下来的，都是些即便不用 AI，做研究时也值得问自己的问题。

---

[参与改进](CONTRIBUTING.md) · [引用](CITATION.cff) · [Apache-2.0](LICENSE) · 致谢 [Anthropic](https://code.claude.com/docs/en/skills)、[OpenAI](https://developers.openai.com/codex/skills/) 的 Skills 文档及开源社区。模拟审稿参考的研究见[这里](skills/mock-review/SKILL.md)。
