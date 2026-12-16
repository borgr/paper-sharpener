<p align="center">
  <img src="assets/logo.png" alt="Paper Sharpener" width="500">
</p>

> Agentic skills for [Claude Code](https://docs.anthropic.com/en/docs/claude-code) that help you write better academic papers — review simulation, writing improvement, and revision assistance.

These aren't just prompts. The skills are built on a comprehensive [academic writing guide](https://docs.google.com/document/d/14Wax8M5w8F_8miDlYJ9-I6wqpelxlXjCEUbkNzNMqqE/edit?usp=sharing) — a community-maintained document compiled by [Leshem Choshen](https://github.com/borgr) covering everything from sentence-level craft (stress control, nominalization, parallelism) to paper structure, figure design, LaTeX tips, and rebuttal strategy. The skills encode this knowledge into structured, interactive workflows.

---

## 🚀 Quick Start with Overleaf

Clone your Overleaf project locally via [git](https://www.overleaf.com/learn/how-to/Git_integration), `cd` into it, and start using the skills with Claude Code. Push changes back to Overleaf when you're done.

---

## 🛠 Skills

### 📝 Paper Review

Simulates a full multi-reviewer academic paper review. The paper is first checked against itself — numbers against their tables, comparisons for direction, citations for venue — then three independent reviewers, senior adjacent-area, mid-career same-subfield, and early-career same-subfield, generate reviews in parallel. You triage action items structural-first and apply revisions interactively, and the pass ends at a level you set rather than when you get tired.

> **Try:** *"review my paper"* · *"simulate reviewers"* · *"what would reviewers say"* · *"help me prepare for submission"*

### ✍️ Writing Assistant

Improves your academic writing at any granularity — from a single sentence to a full section. Analyzes text against writing principles (sentence strength, stress control, precision, parallelism, etc.) and proposes rewrites with cited reasoning. The tips are based on the [ever-growing guide](https://docs.google.com/document/d/14Wax8M5w8F_8miDlYJ9-I6wqpelxlXjCEUbkNzNMqqE/edit?usp=sharing).

> **Try:** *"improve this paragraph"* · *"rewrite this section"* · *"check my writing"* · *"make this sentence stronger"*

### 🧹 Deslop

Edits scientific and grant prose, mostly model-drafted, to remove what makes it read as hollow or machine-made: sentences that tell an expert nothing new, say a claim twice, use a metaphor in place of a mechanism, claim "every" without a count, name a placeholder instead of a choice, or promise nothing that could fail, and paragraphs that tick boxes at equal weight. Then it fixes wording tics, jargon and flow. It never invents a fact. Anything a fix would need becomes a question for you. The rules were tuned against pre-2023 human papers and tested blind, and the test set ships with the skill (`skills/deslop/eval/`). Invoke it explicitly with `/deslop`.

> **Try:** *"/deslop this abstract"* · *"/deslop the aims section"*

### 📨 Recommendation Letter

Writes, revises and retargets recommendation and evaluation letters: admission, fellowships, postdoc and faculty jobs, tenure and external review. It works top-down, the way committees read: genre and call first, then the verdict and how believable its rank is, then the evidence, then what dilutes it, then sentences. Each finding says what is wrong, why it matters to the reader (with the evidence behind it), and a suggested rewrite; typos are fixed directly and listed. The tips come from letter-writing guides, committee testimony, and empirical studies of letters and their outcomes, critiques included.

> **Try:** *"improve this recommendation letter"* · *"write a letter for my student from these notes"* · *"adapt this letter for the Rothschild call"* · *"I don't know this student well, should I write?"*

---

## 📦 Installation

<details>
<summary><b>Plugin install (recommended)</b></summary>
<br>

The repository is its own plugin marketplace. Add it once, install from it, and every skill
is available in every project:

```sh
claude plugin marketplace add borgr/paper-sharpener
claude plugin install paper-sharpener@paper-sharpener
```

</details>

<details>
<summary><b>Global install — all projects</b></summary>
<br>

Claude Code looks for `~/.claude/skills/<skill-name>/SKILL.md`, one level deep, so link the
individual skill directories rather than cloning the repository over that path:

```sh
git clone git@github.com:borgr/paper-sharpener.git ~/paper-sharpener
ln -s ~/paper-sharpener/skills/paper-review ~/.claude/skills/paper-review
ln -s ~/paper-sharpener/skills/writing-assistant ~/.claude/skills/writing-assistant
ln -s ~/paper-sharpener/skills/recommendation-letter ~/.claude/skills/recommendation-letter
ln -s ~/paper-sharpener/skills/deslop ~/.claude/skills/deslop
```

Symlinks rather than copies, so `git pull` in the clone updates the installed skills.

</details>

<details>
<summary><b>Per-project install</b></summary>
<br>

Same shape, under a specific paper repo's `.claude/skills/`:

```sh
cd your-paper-repo
git clone git@github.com:borgr/paper-sharpener.git /tmp/paper-sharpener
ln -s /tmp/paper-sharpener/skills/paper-review .claude/skills/paper-review
```

The skills will only be available in that project.

</details>

---

## 🎨 Customizing

The skills are just Markdown files — you can tweak them by talking to Claude Code. For example:

- *"add a reviewer persona focused on statistical rigor"*
- *"make the writing assistant ignore passive voice"*
- *"let this pass go down to word level, not just structural"*

Each paper repo also gets its own memory automatically. The skills remember your decisions (rejected review items, conventions, editing preferences) across sessions, stored in your paper's `.claude/` directory.

---

## 🤝 Contributing

This is an evergrowing project — contributions welcome! [CONTRIBUTING.md](CONTRIBUTING.md) covers what an entry needs and what does not belong in an agent-facing guide.

- **Improve an existing skill** — Edit the `SKILL.md` or reference files under `skills/<skill-name>/` and open a PR
- **Add a new skill** — Create a new directory under `skills/` with a `SKILL.md` file (use the existing skills as a template)
- **Improve the writing guide** — the guide is one file, `skills/paper-review/references/writing-guide.md`; `skills/writing-assistant/references/writing-guide.md` is a symlink to it, so edit either path and both skills see it. If you copy a single skill directory out of the repo, resolve that symlink or the copy will have no guide.

<details>
<summary><b>💡 Skills we'd love to see</b></summary>
<br>

| Skill | Description |
|-------|-------------|
| **Rebuttal assistant** | Help draft responses to reviewer comments, using the rebuttal strategies from the writing guide |
| **Figure & table auditor** | Dedicated pass for graphics quality, caption clarity, color accessibility, and consistency |
| **Research question debater** | Challenge and sharpen your research question, framing, and scope before you start writing |

</details>

---

## 🙏 Credits

The writing tips were mostly written by [Leshem Choshen](https://github.com/borgr), with the help of the community.
The skill adaptations were done by [Yotam Perlitz](https://github.com/ype).
The improvements are now up to all of us — used it? Adapted it? Aid others.

---
More tools and guides by Leshem Choshen: [tools](https://borgr.github.io/tools/) · [guides](https://borgr.github.io/guides/) · [homepage](https://borgr.github.io/)
