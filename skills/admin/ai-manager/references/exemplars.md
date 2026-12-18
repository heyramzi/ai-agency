# Exemplars: ai-manager

Open before the first draft of a skill, agent or instruction file, and when judging one. The
entries are public work with a number on it. None comes from our own data.

## Anthropic's public skills repo (Anthropic, 2025 to 2026)

- Source: https://github.com/anthropics/skills (checked 18 Dec 2026)
- Result: 209,300 GitHub stars, per the repo page and `gh api repos/anthropics/skills`
- Why it worked: each skill is a folder with one `SKILL.md`, and the long detail sits in files
  the body links to. 19 skills under `skills/` (`pdf`, `docx`, `mcp-builder`, `skill-creator`),
  each named for one job.
- Steal: the body of the draft is a router that links its references, and no single skill
  covers two jobs that could each carry their own description.

## skill-creator's description tuning (Anthropic, 2026)

- Source: https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills (checked 18 Dec 2026), code at https://github.com/anthropics/skills/tree/main/skills/skill-creator
- Result: "improved triggering on 5 out of 6 public skills" after skill-creator rewrote their
  descriptions against sample prompts, per the post. Their PDF skill's weak spot (non-fillable
  forms) was found by an eval, then fixed.
- Why it worked: the description was tested against prompts that should and shouldn't fire it,
  and the edits cut false positives and false negatives together.
- Steal: the draft's description has a list of prompts that must fire it and a list that must
  not, and each skill that sets a bar names the eval that holds it.

## AGENTS.md versus skills, measured (Vercel, Jan 2026)

- Source: https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals (checked 18 Dec 2026)
- Result: a compressed 8KB docs index inside `AGENTS.md` hit a 100% pass rate. Skills topped
  out at 79%, and the baseline with no docs scored 53%. In 56% of cases the skill was never
  invoked (self-reported by Vercel).
- Why it worked: facts the agent needs on every task sat in always-loaded context, so there was
  no decision to load them.
- Steal: a rule the agent needs on every run goes in the instruction file, and the skill body
  holds only what's needed on some runs. The draft says in a line why it isn't a rule.

## The AGENTS.md format (OpenAI, Google and others, 2025)

- Source: https://agents.md (checked 18 Dec 2026), repo https://github.com/agentsmd/agents.md
- Result: "used by over 60k open-source projects" per the site, 26,105 stars on the repo.
- Why it worked: one predictable filename every agent reads, holding setup commands, code style
  and test commands. It stays apart from the README, so human docs stay short.
- Steal: the instruction file opens with the commands to build, test and lint, and nothing in
  it is written for a human reader.

## Superpowers (obra, 2025 to 2026)

- Source: https://github.com/obra/superpowers, and its skill-writing skill at https://github.com/obra/superpowers/tree/main/skills/writing-skills (checked 18 Dec 2026)
- Result: 340,234 GitHub stars, per `gh api repos/obra/superpowers`. A one-person account
  project, created Oct 2025.
- Why it worked: 15 small skills, each a step of one method (`brainstorming`, `writing-plans`,
  `systematic-debugging`, `verification-before-completion`), plus a `tests/` folder in the repo
  and a skill that teaches writing skills.
- Steal: each skill in the draft is one step of a named process, and the repo holds a test
  that runs it.

## Skills for Real Engineers (Matt Pocock, 2026)

- Source: https://github.com/mattpocock/skills, scope file at https://github.com/mattpocock/skills/blob/main/SCOPE.md (checked 18 Dec 2026)
- Result: 351,714 GitHub stars, per `gh api repos/mattpocock/skills`. A one-person account
  project, created Feb 2026, "straight from my .agents directory".
- Why it worked: the skills were already in daily use before they were published. The repo also
  ships a `SCOPE.md`, an `.out-of-scope` folder, a `GLOSSARY.md` and a `CHANGELOG.md`, so
  contributors see what the set refuses to do.
- Steal: the new skill comes from work done twice, and the repo or folder says what it won't
  cover.
