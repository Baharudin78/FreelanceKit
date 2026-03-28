# fk-proposal — Project Proposal Generator

## Purpose
Generate a professional, ready-to-send project proposal customized for a specific client. Uses data from prior `/fk prospect` analysis if available.

## Trigger
```
/fk proposal <client_name> [--type <project_type>]
```

Options:
- `--type`: mobile-app, web-app, design, consulting, retainer (default: auto-detect)

## Execution Flow

1. Read `config/profile.yaml` for freelancer info
2. Check if `PROSPECT-ANALYSIS.md` exists for this client (use data if available)
3. If no prior analysis, ask user for: project description, estimated scope, timeline
4. Run `scripts/pricing_engine.py` for pricing breakdown
5. Generate proposal from `templates/proposal-template.md`
6. Save to `CLIENT-PROPOSAL-[name].md`
7. Optionally generate PDF via `scripts/generate_pdf.py`

## Proposal Structure

The proposal MUST include these 10 sections:

### 1. Cover / Header
- Freelancer name, title, contact
- Client company name
- Date and proposal validity (30 days)

### 2. Executive Summary
- 2-3 sentences: what you'll build and why it matters to THEM
- Reference their specific pain points (from prospect analysis or user input)

### 3. Understanding the Problem
- Show you understand their business challenge
- Reference their industry, competitors, or market position
- Demonstrate research (not generic fluff)

### 4. Proposed Solution
- High-level approach
- Key features / deliverables
- Technology stack and why it's the right choice

### 5. Scope of Work
- Phased breakdown (Discovery → Design → Development → Testing → Launch)
- Clear deliverables per phase
- What's IN scope and what's OUT of scope

### 6. Timeline
- Visual timeline with milestones
- Realistic estimates with buffer
- Key checkpoints / review meetings

### 7. Pricing
- Use output from `pricing_engine.py`
- Show breakdown by phase
- Include payment schedule (e.g., 30% upfront, 40% midpoint, 30% completion)
- Optional: offer 2-3 pricing tiers (Basic / Standard / Premium)

### 8. Why Me / Why Us
- Relevant portfolio projects
- Skills that directly match their needs
- Brief testimonial or result (if available in profile)

### 9. Next Steps
- Clear call to action
- "Reply to this email" or "Book a call: [link]"
- Timeline to start after agreement

### 10. Terms
- Payment terms
- Revision policy
- IP ownership
- Confidentiality

## Output Format

```markdown
# Project Proposal: [Project Name]

**Prepared for:** [Client Name]
**Prepared by:** [Freelancer Name] — [Title]
**Date:** [date]
**Valid until:** [date + 30 days]

---

[All 10 sections as described above]

---

*This proposal is confidential and intended for [Client Name] only.*
```

## Terminal Summary

```
┌─────────────────────────────────────────────────┐
│  FREELANCEKIT — Proposal Generated              │
│                                                 │
│  Client:   [name]                               │
│  Type:     [project type]                       │
│  Estimate: [total price]                        │
│  Timeline: [estimated duration]                 │
│                                                 │
│  Output: CLIENT-PROPOSAL-[name].md              │
│  Next:   /fk outreach "[name]" --attach         │
└─────────────────────────────────────────────────┘
```
