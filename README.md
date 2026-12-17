# Academic Report Agent Skills

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Writing a good academic report is hard enough without having to remind an AI, in every new conversation, that it needs to check its sources, question its own conclusions and actually answer the assignment.

I put together these skills to solve that problem. They cover the work that goes into a report, from figuring out what the lecturer is asking to checking whether the final conclusion is justified by the evidence. They work with essays, research reports and case studies in any discipline.

[Use with ChatGPT](#use-with-chatgpt-web) · [Install in your agent](#install-in-an-agent) · [Download all files](https://github.com/MN-company/academic-report-agent-skills/archive/refs/heads/main.zip)

## Version 2 • What would move this draft up a band?

Attach the current assignment, marking table and your work. Try this:

> I am aiming for 80. Compare the relevant band with the one below it. Show me which passage already meets the higher description, where my reasoning falls short and which revision would matter most. Separate the marker’s words from your advice. Ask me to defend my conclusion.

The five skills adapt to the task. No course profiles, preset word budgets or universal grade thresholds. If the rubric is missing, you get a provisional critique. Check what assistance your institution allows before sharing work.

[Comparison protocol and limitations](tests/README.md)

## Quick start

Already using an agent that supports skills? Install with Node.js:

```sh
npx skills add MN-company/academic-report-agent-skills
```

Using ChatGPT web or prefer not to touch the terminal? Copy the prompt below instead.

## Start here: one prompt

Open your AI assistant and paste this. You do not need to know what a skill is or use a terminal.

```text
Set up Academic Report Agent Skills for me from this public repository:
https://github.com/MN-company/academic-report-agent-skills

If you can install native agent skills, read the repository and install
the five modular skills under skills/ using your supported installation
method. Preserve the reference files. Do not overwrite my existing skills
without asking. Verify what was installed and tell me how to invoke it.

If you are ChatGPT web or another chat-only assistant, open and read the
complete all-in-one skill here:
https://raw.githubusercontent.com/MN-company/academic-report-agent-skills/main/chatgpt/academic-report/SKILL.md

Use that file as your working instructions for this conversation.
If you cannot access it, ask me to download and attach the file.
Do not claim installation or full access unless you have verified it.

Start by asking for any missing assignment brief, marking rubric and
institutional AI-use rules. Help me plan, research, write, reference and
critically review my work. Challenge unsupported assumptions, distinguish
evidence from interpretation, and never invent a source or guarantee
a grade. Apply my institution's referencing rules.
```

Already have an assignment brief? Attach it with the prompt. Already have a draft? Attach that too and ask for a critical review instead.

## Use with ChatGPT web

**No terminal, no coding and no separate account required.**

### For one conversation

1. Open [ChatGPT](https://chatgpt.com/).
2. Paste the prompt above.
3. Attach your assignment brief or draft.

If ChatGPT cannot read the GitHub link, [download the all-in-one SKILL.md](https://raw.githubusercontent.com/MN-company/academic-report-agent-skills/main/chatgpt/academic-report/SKILL.md) (save the file if your browser opens it as text) and attach it to the conversation. The file contains all five workflows and their reference material, so you only need one upload.

### For a whole semester

Create a ChatGPT Project, add the same all-in-one file to its sources, then paste this into the Project instructions:

```text
Use the uploaded Academic Report skill (SKILL.md) as the working
method for academic tasks in this project. Apply its relevant modules
before planning, researching, drafting, referencing or reviewing.
Follow each assignment's actual brief, rubric and AI-use rules.
Flag unsupported claims and unresolved evidence gaps.
If the skill file is unavailable, tell me before proceeding.
```

Keep your briefs, notes and drafts in the project. You can start new conversations there without uploading the skill every time. See [ChatGPT Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).

### If your account has native Skills

Use Plugins → Skills → Add → Create with chat. Attach the all-in-one file and ask ChatGPT to create a skill from it, preserving the instructions. Review and complete the installation in ChatGPT. You can also use its upload option if your workspace supports the file format.

Native Skills availability depends on your plan and workspace settings; a normal chat or Project uses the file as context and does not install an account-wide skill. See [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

## Install in an agent

For Codex, Claude Code, Cursor and other supported local agents, the prompt at the top asks the agent to handle setup. If you prefer a command, use the [skills CLI](https://github.com/vercel-labs/skills) with Node.js:

```sh
npx skills add MN-company/academic-report-agent-skills
```

Choose your agent and the five modular skills when prompted. The all-in-one `academic-report` edition may also appear; choose it alone if you prefer one combined skill rather than installing both versions. Review the installation scope before confirming.

Alternatively, clone the repo and copy the five folders under `skills/` into your agent's supported skills directory. Keep the references next to their SKILL.md.

```sh
git clone https://github.com/MN-company/academic-report-agent-skills.git
```

Once installed, try:

```text
Use academic-report-orchestrator and its companion skills to review
my assignment brief and help me build a defensible research plan.
```

No API key or background service is needed by these skills. The external installer has its own requirements and permissions.

## What the five skills actually do

| Skill | When it helps |
|---|---|
| [Academic Report Orchestrator](skills/academic-report-orchestrator/SKILL.md) | You have a brief and need to work out what to investigate, how to structure the report and what evidence you need. |
| [Critical Evidence Analysis](skills/critical-evidence-analysis/SKILL.md) | You have sources or a hypothesis and want to know whether the evidence is any good. |
| [Academic Report Writing](skills/academic-report-writing/SKILL.md) | Your draft is too descriptive, paragraphs do not connect, or the introduction and conclusion do not quite match. |
| [H-FARM Harvard Referencing](skills/hfarm-harvard-referencing/SKILL.md) | Your assignment uses H-FARM College's Harvard conventions. Otherwise, follow your own institution's referencing guide. |
| [Academic Report Review](skills/academic-report-review/SKILL.md) | You want a second pass that identifies real problems with the argument, sources and rubric coverage, rather than just fixing grammar. |

The modules work together, but you can use any of them independently.

## Try it on your own work

Ask the assistant to:

- Check whether a proposed topic is feasible given the brief and available evidence.
- Find the weakest assumption in an argument and explain what would challenge it.
- Identify where a draft describes a theory without applying or evaluating it.
- Check every citation against the reference list, including the appendices.
- Review a conclusion against the actual question and identify any claims the body has not established.

The goal is to make the reasoning easier to inspect. A skill cannot make unavailable sources reliable, replace your judgement or promise a particular grade. Follow your institution's rules about AI assistance and disclosure.

## Where the rules come from

The project draws on seven academic writing resources, including University of Chichester guidance on critical thinking, critical writing, introductions, conclusions and essay structure, and H-FARM College's Harvard Style Guide.

The workflows, evidence ledger, audit criteria and tests are independent adaptations. The original teaching materials are not redistributed. This is not an official product of either institution.

[Source map](SOURCE-MAP.md) · [Behavioural acceptance tests](TEST-CASES.md) · [All-in-one skill](chatgpt/academic-report/SKILL.md)

## Status and contributions

The five modular skills and the combined edition are published. The test scenarios describe expected behaviour; cross-agent testing and native ChatGPT installation have not yet been independently verified. If you find a bad citation rule, an installation issue or a prompt that produces poor reasoning, [open an issue](https://github.com/MN-company/academic-report-agent-skills/issues).

## License

[MIT](LICENSE) for original project contributions. See [NOTICE.md](NOTICE.md) for source acknowledgements and third-party rights. The original academic handouts are not included.
