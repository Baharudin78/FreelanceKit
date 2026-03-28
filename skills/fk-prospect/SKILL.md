# fk-prospect — Full Prospect Audit

## Purpose
Analyze a potential client's website and produce a comprehensive prospect analysis with a composite score (0-100). This is the flagship command that launches 4 parallel agents.

## Trigger
```
/fk prospect <url>
```

The argument `$ARGUMENTS` contains the URL to analyze.

## Execution Instructions

You MUST follow these 3 phases in order. Do NOT skip any phase.

---

### PHASE 0 — Pre-flight Checks

**Step 0.1: Validate profile exists.**
Try to read `config/profile.yaml`. If the file does NOT exist or is empty, STOP immediately and show:

```
┌─────────────────────────────────────────────────┐
│  FREELANCEKIT — Profile Not Found               │
│                                                 │
│  You need to set up your profile first.         │
│  Run: /fk setup                                 │
│                                                 │
│  This creates config/profile.yaml with your     │
│  skills, rate, and contact info so FreelanceKit │
│  can personalize prospect analysis for you.     │
└─────────────────────────────────────────────────┘
```
Do NOT proceed to Phase 1.

**Step 0.2: Validate URL argument.**
Check that `$ARGUMENTS` contains a URL. If it's empty or clearly not a URL (no dot, no domain), STOP and show:
```
Usage: /fk prospect <url>
Example: /fk prospect https://acme.com
```

---

### PHASE 1 — Discovery (do this first, sequentially)

**Step 1.1:** Read the freelancer profile:
```
Read file: config/profile.yaml
```
Store the profile data (name, title, niche, skills, hourly_rate, portfolio_highlights, communication_style) — you will pass this to every agent.

**Step 1.2:** Run the website scraper. Execute this exact command:
```bash
python3 scripts/analyze_client.py <url>
```
Where `<url>` is the URL from `$ARGUMENTS`. This outputs JSON with: company name, meta tags, tech_stack, emails, social_links, team_members, job_postings, subpages, signals, estimated_budget_range, and scrape_quality.

Handle the result based on `"status"` and `"scrape_quality"`:

| status | scrape_quality | Action |
|--------|----------------|--------|
| `"success"` | `"full"` | Proceed normally with all data |
| `"success"` | `"minimal"` or `"homepage_only"` | Proceed, but tell agents to rely more on WebSearch for deeper research since the scraper got limited data (common with SPAs/JS-heavy sites) |
| `"partial"` | `"url_only"` | Homepage unreachable — proceed with WebSearch-only mode. Tell agents to use WebSearch extensively since we only have the URL and domain name |
| `"error"` | — | URL is completely invalid. Show error message to user and STOP |

**Step 1.3:** Also fetch the actual website with WebFetch to get richer content the scraper may miss (full page text, navigation, about/careers pages if the scraper found subpage URLs). This is especially important when `scrape_quality` is `"minimal"` or `"homepage_only"`.

Store all scraped data — you will pass it to the agents.

---

### PHASE 2 — Parallel Analysis (4 agents simultaneously)

Launch ALL 4 agents below IN PARALLEL using the Agent tool. Each agent gets the scraped data + freelancer profile as context. Do NOT run them one by one — launch all 4 in a single response.

**Agent 1: Client Research** (Weight: 30%)
```
Prompt the agent with:
- Role: Business research analyst
- The full scraped JSON data from analyze_client.py
- The full page content from WebFetch
- The freelancer profile from config/profile.yaml
- Instructions from agents/client-research.md
- MUST return: Company name, industry, size, location, founded year
- MUST return scores: Budget Signals (0-25), Growth Indicators (0-25), Industry Alignment (0-25), Tech Stack Fit (0-25)
- MUST return: CLIENT FIT SCORE as a single number out of 100
- Use WebSearch to research the company further (funding rounds, news, LinkedIn page, hiring)
```

**Agent 2: Project Match** (Weight: 25%)
```
Prompt the agent with:
- Role: Project-skill matching specialist
- The full scraped JSON data
- The full page content from WebFetch
- The freelancer profile (especially skills and portfolio_highlights)
- Instructions from agents/project-match.md
- MUST return scores: Job Postings Match (0-30), Tech Stack Gaps (0-25), Complexity Fit (0-25), Portfolio Relevance (0-20)
- MUST return: 3 potential project ideas
- MUST return: PROJECT MATCH SCORE as a single number out of 100
- Use WebSearch to find their job postings, tech blog, or GitHub
```

**Agent 3: Contact Finder** (Weight: 20%)
```
Prompt the agent with:
- Role: Contact intelligence specialist
- The full scraped JSON data (especially team_members, emails, social_links)
- The freelancer preferred channels from config/profile.yaml
- Instructions from agents/contact-finder.md
- MUST return: Table of decision makers found (name, role, channel, URL, confidence)
- MUST return: Best contact path with reason
- MUST return scores: Decision Maker ID (0-35), Channel Availability (0-30), Warm Paths (0-20), Approachability (0-15)
- MUST return: CONTACT ACCESS SCORE as a single number out of 100
- Use WebSearch to find decision makers on LinkedIn
```

**Agent 4: Outreach Draft** (Weight: 25%)
```
Prompt the agent with:
- Role: Cold outreach copywriter for freelancers
- The full scraped JSON data
- The full page content from WebFetch
- The freelancer profile (especially communication_style and portfolio)
- Instructions from agents/outreach-draft.md
- MUST return: Best hook, personalization anchors
- MUST return: Draft first message (ready to send, channel-appropriate)
- MUST return: Alternative angles
- MUST return scores: Hook Quality (0-30), Personalization (0-25), Channel Fit (0-25), CTA Clarity (0-20)
- MUST return: OUTREACH READINESS SCORE as a single number out of 100
- Message must reference something SPECIFIC about the client, not generic
```

---

### PHASE 3 — Synthesis (after all agents return)

**Step 3.1:** Collect all 4 agent results and extract their scores:
- Client Fit Score (from Agent 1) → weight 0.30
- Project Match Score (from Agent 2) → weight 0.25
- Contact Access Score (from Agent 3) → weight 0.20
- Outreach Readiness Score (from Agent 4) → weight 0.25

**Step 3.2:** Calculate composite score:
```
Total = (Client Fit × 0.30) + (Project Match × 0.25) + (Contact Access × 0.20) + (Outreach Ready × 0.25)
```

**Step 3.3:** Assign grade:
```
90-100 → A+  🔥 Hot Lead — reach out TODAY
75-89  → A   ✅ Strong Prospect — prioritize this week
60-74  → B   📊 Good Lead — worth pursuing
40-59  → C   🔄 Lukewarm — nurture, keep on radar
 0-39  → D   ⏸️ Poor Fit — skip or revisit later
```

**Step 3.4:** Write the output file `PROSPECT-ANALYSIS.md` using this EXACT format:

```markdown
# Prospect Analysis: [Company Name]

**Date:** [today's date YYYY-MM-DD]
**URL:** [the analyzed url]
**Analyzed by:** FreelanceKit v1.0

---

## Score Summary

| Dimension | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Client Fit | XX/100 | 30% | XX.X |
| Project Match | XX/100 | 25% | XX.X |
| Contact Access | XX/100 | 20% | XX.X |
| Outreach Ready | XX/100 | 25% | XX.X |
| **TOTAL** | | | **XX.X/100** |

**Grade: [grade]** — [emoji] [action recommendation]

---

## Company Overview
- **Name:** [company name]
- **Industry:** [industry/vertical]
- **Size:** [estimated team size]
- **Location:** [HQ location]
- **Website:** [url]
- **Tech Stack:** [detected technologies, comma-separated]
- **Est. Budget Range:** [from analyze_client.py estimated_budget_range.label, e.g. "$5K – $50K"]

## Why They're a Good Fit
- [reason 1 — specific to this client + freelancer skill match]
- [reason 2]
- [reason 3]

## Potential Projects
[From Agent 2's project ideas — 2-3 specific project proposals]

1. **[Project Name]** — [description of what you'd build and why they need it]
2. **[Project Name]** — [description]
3. **[Project Name]** — [description]

## Decision Makers
[From Agent 3's contact table]

| Name | Role | Channel | Profile URL |
|------|------|---------|-------------|
| [name] | [title] | [channel] | [url] |

## Recommended Outreach
**Best Channel:** [linkedin/email/other]
**Hook:** [the specific angle for first message]
**Draft Message:**
> [From Agent 4 — the ready-to-send first message, personalized]

## Risk Factors
[2-4 bullet points about concerns: budget uncertainty, long sales cycle, etc.]

---
*Generated by FreelanceKit — AI Sales Toolkit for Freelancers*
```

**Step 3.5:** After saving the file, print this terminal summary:

```
┌─────────────────────────────────────────────────┐
│  FREELANCEKIT — Prospect Analysis               │
│                                                 │
│  Company:  [name]                               │
│  Score:    [progress bar]  XX/100               │
│  Grade:    [grade] — [action]                   │
│  Match:    [top matching skill]                 │
│  Contact:  [best decision maker + channel]      │
│                                                 │
│  Output: PROSPECT-ANALYSIS.md                   │
│  Next:   /fk outreach "[company]"               │
└─────────────────────────────────────────────────┘
```

For the progress bar, use filled blocks (█) and empty blocks (░) proportional to the score out of 100, scaled to 20 characters width. Example for score 79: `████████████████░░░░`
