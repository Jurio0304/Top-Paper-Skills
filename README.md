<p align="center">
  <img src="assets/top-paper-skills-cover.png" alt="Top-Paper-Skills cover showing a researcher and an AI assistant turning ideas, experiments and figures into a paper on a floating island." width="880">
</p>

<h1 align="center">Top-Paper-Skills</h1>

<p align="center"><strong>I distilled a wide range of real workflows from writing research papers with AI into a set of plug-and-play skills.</strong></p>

<p align="center"><strong>English</strong> · <a href="README.zh-CN.md">简体中文</a> · <a href="#start-writing-at-any-stage">Writing stages</a> · <a href="#install-locally">Installation</a> · <a href="#updates">Updates</a> · <a href="#three-common-requests">Examples</a> · <a href="skills/top-paper/SKILL.md">Skill</a></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-28613c" alt="MIT License"></a>
  <a href="skills/top-paper/SKILL.md"><img src="https://img.shields.io/badge/Codex-Skill-245b78" alt="Codex Skill"></a>
  <a href="#install-locally"><img src="https://img.shields.io/badge/Claude_Code-Setup-b05b37" alt="Claude Code setup"></a>
  <a href="https://github.com/Jurio0304/Top-Paper-Skills/stargazers"><img src="https://img.shields.io/github/stars/Jurio0304/Top-Paper-Skills?style=social" alt="GitHub Stars"></a>
  <a href="https://github.com/Jurio0304/Top-Paper-Skills/forks"><img src="https://img.shields.io/github/forks/Jurio0304/Top-Paper-Skills?style=social" alt="GitHub Forks"></a>
</p>

---

## How do you turn a research project into a strong paper?

By the time the experiments are done, I usually have a working codebase, a stack of tables and dozens of plots. I could write half a page about every module. The introduction asks a harder question. **If I took away the method name and the headline score, what idea would I want another researcher to remember?**

I ask Codex to trace the same example through the closest existing approach and our implementation. Where do they make different decisions? What practical constraint makes that difference matter? Which experiment could challenge our explanation? The answers guide the opening of the paper, the path to highlight in the first diagram and the few plots worth keeping in the main text. That is where `$top-paper` starts with an existing project.

## Start writing at any stage

Install `top-paper` once. Start at the stage that answers your question. Ask for a single replacement sentence, a handoff to another writer or a complete draft.

| Stage | A question to bring | What you get |
|---|---|---|
| [01 · Research question](skills/top-paper/references/stages/01-question.md) | What remains after the closest prior work? | Verified comparisons, reusable assets and a reason to pursue or drop an idea |
| [02 · Experiments](skills/top-paper/references/stages/02-experiments.md) | Which control would change our conclusion? | Fixed conditions, rival explanations, work assignments and stopping criteria |
| [03 · Evidence](skills/top-paper/references/stages/03-evidence.md) | Which numbers and claims survive a check against the run? | Comparable rows, uncertainty definitions, counterexamples and supported wording |
| [04 · Handoff](skills/top-paper/references/stages/04-handoff.md) | Can a writer without the repository take over? | A portable section brief with actual facts, decisions and a next prompt |
| [05 · Story and layout](skills/top-paper/references/stages/05-story.md) | Which result deserves the first page? | Candidate explanations, a central insight and a plan for the paper |
| [06 · Draft](skills/top-paper/references/stages/06-draft.md) | How should the paper unfold? | English prose, optional paragraph-aligned Chinese or manuscript-ready LaTeX |
| [07 · Figures and appendix](skills/top-paper/references/stages/07-figures-appendix.md) | How can readers see the key operation and follow the experimental comparison? | Complete alternative designs for Figure 1, editable PowerPoint figures, data plots, supporting tables and derivations |
| [08 · Edit and merge](skills/top-paper/references/stages/08-edit.md) | What changes when we add a baseline or lose a page? | Scoped edits, updated comparisons, terminology and references |
| [09 · Independent review](skills/top-paper/references/stages/09-review.md) | Is the evidence hard to find or actually missing? | A fresh reading, a technical check and specific repairs ordered by impact |
| [10 · Delivery](skills/top-paper/references/stages/10-delivery.md) | Did the revision fulfill our commitments? | A version-specific check of the manuscript, supporting files and open work |

## My experience writing three papers with AI

Once the methods and initial results were in place, I spent **about two and a half weeks to a month** on writing and figures for each paper. I asked the assistant with access to the project to organize the equations, results, figures and limitations by section. With that [writing brief](skills/top-paper/assets/handoff.md), I could pick up the draft in a new conversation without having to explain the project again.

| Paper | Approximate time | Work covered |
|---|---:|---|
| Paper 1 | 19 days | Starting with a draft and a results table, we checked citations, redrew the method diagram, wrote the appendix and exported the paper and supplement as PDFs. |
| Paper 2 | 17 days | We turned an outline into English sections with Chinese versions for review, completed the derivations and training details, and updated the figures. |
| Paper 3 | 32 days | Starting with the first analysis plots, we refined the method description, selected figures for the paper and appendix, checked them at the final column width and updated the training supplement. |

Each estimate spans the first and last archived milestones described in the row. Earlier research, method development and long experiments took additional time.

## Install locally

### Option 1 · Ask your AI assistant to install it

Open your paper workspace in Codex or Claude Code and paste this prompt.

> Install the `skills/top-paper` folder from https://github.com/Jurio0304/Top-Paper-Skills in this workspace for the client I’m using. Keep any existing installation intact. Tell me where the skill is installed and show me one example of how to use it.

### Option 2 · Install manually

From the paper workspace root, clone the project if you do not already have a local copy.

```sh
git clone https://github.com/Jurio0304/Top-Paper-Skills.git
```

Install the entire `skills/top-paper/` subfolder, including its references and assets. Run this from the **paper workspace root**. If the project lives elsewhere, set `src` to its absolute skill path.

- **Codex** uses the destination below. Start a new session and invoke `$top-paper`.
- **Claude Code** uses `dest=".claude/skills/top-paper"`. Start a new session and invoke `/top-paper`.

```sh
src="$PWD/Top-Paper-Skills/skills/top-paper"
dest=".agents/skills/top-paper"

if [ ! -f "$src/SKILL.md" ]; then
  printf 'Check the skill source at %s\n' "$src"
elif [ -e "$dest" ] || [ -L "$dest" ]; then
  printf 'Keeping the existing installation at %s\n' "$dest"
else
  mkdir -p "$(dirname "$dest")" && ln -s "$src" "$dest"
fi
```

The command preserves an existing installation. If symbolic links are unavailable, copy the whole skill directory into the corresponding skills folder, keeping existing files intact. For a regular chat, provide the [entry point](skills/top-paper/SKILL.md), the relevant stage guide and the material for that task.

## Updates

[Latest stable release](https://github.com/Jurio0304/Top-Paper-Skills/releases/latest) · [Changelog](skills/top-paper/CHANGELOG.md) · [Upgrade guide](skills/top-paper/references/updates.md)

**Already installed?** Paste this into your assistant in the workspace where you use the skill. Older installations need this first upgrade to receive in-session reminders.

> Check my installed `top-paper` against the latest stable release of https://github.com/Jurio0304/Top-Paper-Skills. Follow the repository’s upgrade guide to update it if a newer release is available. Preserve my local edits and links, flag any conflicts before replacing files, and summarize what changed.

**Get notified on GitHub.** On the [repository page](https://github.com/Jurio0304/Top-Paper-Skills), choose **Watch → Custom → Releases**. This works even if you have an older copy or rarely use the skill.

**Get a reminder while you work.** From v1.0.0, the assistant checks GitHub when you use the skill, at most once every seven days, and mentions each newer release once. This requires Python 3 and permission to run commands and access GitHub. It sends no paper or workspace content. Offline work continues quietly. Updates require your request.

Set `PAPER_SKILLS_NO_UPDATE_CHECK=1` to turn off automatic checks. For an immediate check without installing, run `python3 -B scripts/check_update.py --check` from the installed `top-paper` directory.

## Three common requests

Use `$top-paper` in Codex or `/top-paper` in Claude Code. The second example uses Codex’s built-in `imagegen`.

### 1. Plan a paper from a research project

> $top-paper Read my project, summarize the motivation and main contributions, and give me a step-by-step writing plan with a paper outline.

### 2. Design Figure 1 for your method

> $top-paper Read my project, work with me on what Figure 1 should explain and how it should look, then draw a few complete versions of the method diagram and recommend one for the paper.

Codex checks your central claim against the code, active configuration and results. It suggests what readers should notice first and discusses your visual preferences and any open questions with you.

By default, Codex searches the [paper figure gallery](https://topconf-paper-figure-gallery.cn/) for similar mechanisms in your field and others. It checks the figures against the original papers and shows them to you. You can skip references or pick a few (ideally up to three) for layout, the depiction of a key operation or color.

Once the composition is clear, you can compare two or three [multicolor palettes](skills/top-paper/assets/method-palettes.png) in the same discussion. The [palette guide](skills/top-paper/references/method-palettes.md) links to the original figures and public libraries. Recoloring preserves the layout, matrices and scientific detail. Discussion stays in your language. All image prompts, including edits and retries, use English only.

Once you agree on the design and the materials are ready, each design subagent works in a fresh context to develop its own composition, write the prompt and draw a complete Figure 1 with `imagegen`. You get **three alternatives** by default and can request a different number. Back in the main conversation, Codex reviews each version for scientific accuracy and visual appeal, explains its recommendation and can rebuild your choice as an editable PowerPoint slide.

[Method figure workflow](skills/top-paper/references/method-figures.md) · [Choosing references and discussing the design](skills/top-paper/references/method-figure-styles.md) · [Editable PowerPoint example](examples/learning-with-depth/README.md)

### 3. Run a simulated review

> $top-paper Launch three independent subagents to review my paper for novelty, technical correctness and experimental evidence, one focus per reviewer. Summarize their findings and rank the revisions by priority.

[Chinese prompt collection](skills/top-paper/references/prompts.zh-CN.md) · [Simulated reader exercise](examples/forms/05-review.md) · [Behavioral checks](evals/README.md)

## Reusable templates

[Motivation and first figure](skills/top-paper/assets/story-sheet.md) · [Example requests for method figures (Chinese)](skills/top-paper/assets/figure-prompts.md) · [Experiment brief](skills/top-paper/assets/experiment-brief.md) · [Evidence ledger](skills/top-paper/assets/evidence-ledger.md) · [Writing handoff](skills/top-paper/assets/handoff.md) · [Reader brief](skills/top-paper/assets/reader-brief.md) · [Delivery record](skills/top-paper/assets/delivery.md)

## When real reviews arrive

Pass the submitted version, original questions, current rules and relevant evidence to [Rebuttal-Skills](skills/top-paper/references/stages/10-delivery.md) with `$rebuttal`. Bring the actual responses and commitments back to stage 10. Both skills work independently. Keep simulations internal and check requirements against the applicable venue instructions.

## Further examples and sources

[Six anonymized cases](skills/top-paper/references/cases.md) cover mechanism claims, comparison design and terminology. [A fictional paper](examples/forms/README.md) follows a handoff, a new baseline and a simulated review. We drew on [CCFA-Skills](https://github.com/mikubaka88/CCFA-Skills), [ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep), [CCF-A-Skills](https://github.com/kay-kuo/CCF-A-Skills) and other research workflows. [Specific references and what they informed](SOURCES.md)

## Star History

<a href="https://www.star-history.com/#Jurio0304/Top-Paper-Skills&amp;Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=Jurio0304/Top-Paper-Skills&amp;type=Date&amp;theme=dark">
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=Jurio0304/Top-Paper-Skills&amp;type=Date">
    <img alt="GitHub stars over time for Top-Paper-Skills" src="https://api.star-history.com/svg?repos=Jurio0304/Top-Paper-Skills&amp;type=Date">
  </picture>
</a>
