# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Is

FreelanceKit is an AI sales toolkit that runs as Claude Code custom skills (`/fk` commands). It helps freelancers research prospects, generate proposals, craft outreach, calculate pricing, and manage their pipeline. It is **not** a traditional application — there is no build step, test suite, or compilation.

## Setup & Installation

```bash
chmod +x install.sh && ./install.sh    # Copies skills/agents/scripts/templates to ~/.claude/
pip install -r requirements.txt         # Optional: reportlab, beautifulsoup4, requests, pyyaml, jinja2
```

The installer copies files to `~/.claude/commands/`, `~/.claude/agents/`, `~/.claude/scripts/`, and `~/.claude/templates/`. After changes to skill files, re-run `install.sh` to update the installed copies.

User config lives at `~/.claude/freelance-kit-config.yaml` (copied from `config/profile.yaml` on first install).

## Testing Changes

There are no automated tests. To verify changes:
- Python scripts: `python3 scripts/analyze_client.py <url>` or `python3 scripts/pricing_engine.py --scope "..." --timeline "..." --config config/profile.yaml`
- Skills: re-run `install.sh`, then invoke the skill (e.g., `/fk prospect <url>`)

## Architecture

### Execution Model
The `/fk` command routes through the orchestrator (`sales/SKILL.md`) to sub-skills in `skills/fk-*/SKILL.md`. The flagship `/fk prospect` command runs 3 sequential phases: Discovery (scrape via Python) → 4 parallel agents → Synthesis (scoring + output).

### Key Components
- **`sales/SKILL.md`** — Main orchestrator and command router. All `/fk` commands route through here.
- **`skills/fk-*/SKILL.md`** — 11 sub-skills, each a self-contained prompt defining one command's behavior.
- **`agents/*.md`** — 4 parallel analysis agents used by `fk-prospect`: client-research (30% weight), project-match (25%), contact-finder (20%), outreach-draft (25%).
- **`scripts/analyze_client.py`** — Web scraper that outputs JSON (company data, tech stack, emails, team members, job postings, signals).
- **`scripts/pricing_engine.py`** — Calculates project pricing with phase breakdown, 3 tiers (1x/1.25x/1.5x multipliers), and milestone payment schedule. Reads hourly rate from profile YAML.
- **`config/profile.yaml`** — Freelancer profile (skills, rate, portfolio). Loaded at the start of every command to personalize outputs.
- **`templates/`** — Markdown templates for outreach (LinkedIn, email) and proposals.

### Cross-Skill Data Flow
Skills read each other's outputs. `fk-prospect` produces `PROSPECT-ANALYSIS.md`, which is consumed by `fk-outreach`, `fk-prep`, and `fk-proposal`. All generated outputs use UPPERCASE filenames and are gitignored.

### Scoring System (Prospect)
Composite score 0-100 from 4 weighted dimensions. Grades: A+ (90-100), A (75-89), B (60-74), C (40-59), D (0-39).

## Conventions
- All skill definitions follow the same structure: Purpose, Trigger, Execution Flow, Output Format, Terminal Summary.
- Output files are UPPERCASE Markdown (e.g., `PROSPECT-ANALYSIS.md`, `PRICING-*.md`) saved to CWD.
- Terminal output ends with a box-drawing summary showing status, output file, and next suggested action.
- The CLAUDE-CODE-GUIDE.md contains development workflow guidance written in Indonesian (Bahasa).
- Adding a new skill: create `skills/fk-newskill/SKILL.md`, add routing entry in `sales/SKILL.md`, re-run `install.sh`.
