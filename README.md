# FreelanceKit — AI Sales Toolkit for Freelancers & Agencies

> **Your AI-powered sales assistant, running inside Claude Code.**
> Research clients, generate proposals, craft outreach, calculate pricing,
> and manage your freelance pipeline — all from the terminal.

---

## What This Does

Type a command in Claude Code and get instant, actionable sales tools:

```
> /fk prospect https://startup-xyz.com

Analyzing startup-xyz.com...
  ✓ Client Research       — Fit Score: 78/100
  ✓ Project Match         — 92% skill match
  ✓ Contact Finder        — 2 decision makers found
  ✓ Outreach Draft        — LinkedIn message ready

┌─────────────────────────────────────────────────┐
│  FREELANCEKIT — Prospect Analysis               │
│                                                 │
│  Score:   ████████████████████░░░░  79/100       │
│  Grade:   A — Strong Prospect                   │
│  Match:   Kotlin/KMP (92% match)                │
│  Contact: [CTO] via LinkedIn                    │
│                                                 │
│  Output: PROSPECT-ANALYSIS.md                   │
│  Next:   /fk outreach "Startup XYZ"             │
└─────────────────────────────────────────────────┘
```

---

## Quick Start

```bash
git clone https://github.com/yourusername/freelance-kit.git
cd freelance-kit
chmod +x install.sh && ./install.sh

# Optional: PDF reports & enhanced scraping
pip install -r requirements.txt

# Edit your profile
nano ~/.claude/freelance-kit-config.yaml

# Start using
claude
> /fk prospect https://example.com
```

---

## Commands

| Command | Description | Output |
|---------|-------------|--------|
| `/fk setup` | Interactive profile setup | `config/profile.yaml` |
| `/fk prospect <url>` | Full prospect audit (4 parallel agents) | `PROSPECT-ANALYSIS.md` |
| `/fk proposal <client>` | Project proposal generator | `CLIENT-PROPOSAL-[name].md` |
| `/fk outreach <client> --channel <ch>` | Cold outreach sequence | `OUTREACH-[name].md` |
| `/fk followup <client>` | Follow-up message sequence | `FOLLOWUP-[name].md` |
| `/fk pricing --scope "..." --timeline "..."` | Pricing calculator | `PRICING-[slug].md` |
| `/fk prep <url>` | Meeting preparation brief | `MEETING-PREP-[name].md` |
| `/fk scope <client>` | Scope of Work document | `SCOPE-OF-WORK-[name].md` |
| `/fk objections <topic>` | Objection handling playbook | `OBJECTION-PLAYBOOK.md` |
| `/fk competitors <url>` | Competitive intelligence | `COMPETITIVE-INTEL.md` |
| `/fk contract <client>` | Contract/agreement generator | `CONTRACT-[name].md` |
| `/fk report` | Pipeline report | `PIPELINE-REPORT.md` |

---

## How It Works

```
                    ┌────────────────────┐
                    │    /fk prospect     │
                    │   (Orchestrator)    │
                    └─────────┬──────────┘
                              │
               ┌──────────────┼──────────────┐
               ▼              ▼              ▼
        ┌────────────┐ ┌────────────┐ ┌────────────┐
        │  Phase 1   │ │  Phase 2   │ │  Phase 3   │
        │ Discovery  │ │ 4 Agents   │ │ Synthesis  │
        │            │ │ Parallel   │ │            │
        │ Scrape     │ │            │ │ Aggregate  │
        │ website    │ │ Research   │ │ Score 0-100│
        │ Extract    │ │ Match      │ │ Grade A-D  │
        │ data       │ │ Contacts   │ │ Action plan│
        └────────────┘ │ Outreach   │ └────────────┘
                       └────────────┘
```

### Prospect Scoring

| Dimension | Weight | What It Measures |
|-----------|--------|-----------------|
| Client Fit | 30% | Company size, industry, budget signals |
| Project Match | 25% | Skill alignment, tech stack match |
| Contact Access | 20% | Decision makers found, channels available |
| Outreach Ready | 25% | Hook quality, personalization anchors |

### Grades
| Score | Grade | Action |
|-------|-------|--------|
| 90-100 | A+ | 🔥 Hot Lead — reach out TODAY |
| 75-89 | A | ✅ Strong — prioritize this week |
| 60-74 | B | 📊 Good Lead — worth pursuing |
| 40-59 | C | 🔄 Lukewarm — nurture |
| 0-39 | D | ⏸️ Poor Fit — skip |

---

## Requirements

| Requirement | Status | Notes |
|-------------|--------|-------|
| Claude Code | Required | [Install](https://docs.anthropic.com/en/docs/claude-code) |
| Python 3.8+ | Optional | For scripts & PDF |
| reportlab | Optional | PDF generation |
| beautifulsoup4 | Optional | Enhanced scraping |
| requests | Optional | HTTP fetching |
| pyyaml | Optional | Config parsing |
| jinja2 | Optional | Template rendering |

---

## Project Structure

```
freelance-kit/
├── sales/SKILL.md              ← Orchestrator
├── skills/                     ← 11 sub-skills
├── agents/                     ← 4 parallel agents
├── scripts/                    ← Python utilities
├── templates/                  ← Output templates
├── config/profile.yaml         ← Your profile
├── examples/                   ← Example outputs
├── CLAUDE-CODE-GUIDE.md        ← Development guide
├── install.sh / uninstall.sh   ← Setup scripts
└── requirements.txt            ← Python deps
```

---

## License

MIT

---

*Built for freelancers who'd rather code than cold call.*
