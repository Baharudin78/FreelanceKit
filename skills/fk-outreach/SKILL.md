# fk-outreach — Cold Outreach Sequence Generator

## Purpose
Generate personalized outreach messages for different channels (LinkedIn, Email, Upwork). Messages should feel human, specific, and never salesy/spammy.

## Trigger
```
/fk outreach <client_name> --channel <linkedin|email|upwork>
```

The argument `$ARGUMENTS` contains: client name and optional `--channel` flag.

---

## Execution Instructions

You MUST follow these steps in order.

---

### STEP 0 — Parse Arguments & Pre-flight

**Step 0.1: Read profile.**
Read `config/profile.yaml`. If it does NOT exist or is empty, STOP and show:
```
┌─────────────────────────────────────────────────┐
│  FREELANCEKIT — Profile Not Found               │
│                                                 │
│  Run: /fk setup                                 │
└─────────────────────────────────────────────────┘
```

**Step 0.2: Parse arguments from `$ARGUMENTS`.**
Extract:
- `client_name` — the first argument (required). Can be a company name in quotes or a single word.
- `--channel` flag — one of: `linkedin`, `email`, `upwork`. If missing, default to the FIRST entry in `profile.yaml → preferred_channels`.

If `client_name` is empty, STOP and show:
```
Usage: /fk outreach <client> --channel <linkedin|email|upwork>
Example: /fk outreach "Tokopedia" --channel linkedin
```

Store the parsed `client_name` and `channel` for use in later steps.

---

### STEP 1 — Gather Client Intelligence

**Step 1.1: Check for existing prospect analysis.**
Look for a `PROSPECT-ANALYSIS.md` file in the current working directory using Glob (`PROSPECT-ANALYSIS*.md`).

**If `PROSPECT-ANALYSIS.md` exists**, read it and extract:
- `company_name` — from "## Company Overview → Name"
- `industry` — from "## Company Overview → Industry"
- `tech_stack` — from "## Company Overview → Tech Stack"
- `contact_name` and `contact_role` — from "## Decision Makers" table, pick the FIRST person (not a team/careers entry)
- `hook` — from "## Recommended Outreach → Hook"
- `draft_message` — from "## Recommended Outreach → Draft Message"
- `why_good_fit` — bullet points from "## Why They're a Good Fit"
- `potential_projects` — from "## Potential Projects"
- `risk_factors` — from "## Risk Factors"
- `score` and `grade` — from "## Score Summary"

Verify the prospect analysis matches the requested `client_name` (fuzzy match — "Tokopedia" matches "Prospect Analysis: Tokopedia"). If it doesn't match, treat as if no analysis exists.

**If `PROSPECT-ANALYSIS.md` does NOT exist** (or doesn't match), ask the user these questions using the AskUserQuestion tool — ask ALL at once in a single question, not one by one:
```
I don't have a prospect analysis for [client_name]. I need some info to personalize the outreach:

1. What does [client_name] do? (industry, product, size)
2. Who should I reach out to? (name and role of decision maker)
3. What's the angle? (why are you reaching out — what can you help them with?)
4. Anything specific to reference? (recent news, blog post, job posting, product launch)
```

Store the answers as your client intelligence data.

**Step 1.2: Research for personalization anchors.**
Regardless of whether prospect analysis exists, use WebSearch to find 2-3 FRESH, SPECIFIC things to reference:
- Recent blog posts, product launches, or news (last 3 months)
- Job postings that signal needs matching the freelancer's skills
- Conference talks, open source projects, or social media activity by the contact person

These anchors make messages feel current and personal. Do NOT skip this step — it is the difference between a template and a real message.

---

### STEP 2 — Generate Outreach Sequence

Read the appropriate template file for reference:
- LinkedIn: `templates/outreach-linkedin.md`
- Email: `templates/outreach-email.md`

Then generate the full sequence following the rules below. The templates show STRUCTURE only — your actual messages must be fully personalized with real data, not placeholder variables.

#### Outreach Philosophy (apply to ALL messages)

**DO:**
- Lead with THEIR problem, not your resume
- Reference something SPECIFIC (a blog post title, a job listing detail, a product feature, a news headline) — name it explicitly
- Keep messages short (LinkedIn: 300 chars max for Message 1, Email: 150 words max per email)
- Include ONE clear ask per message
- Sound like a human texting a colleague, not a template
- Use the freelancer's `communication_style` from profile.yaml to set tone

**DON'T:**
- Start with "I'm a [title] with X years of experience..."
- Use buzzwords: "synergy", "leverage", "game-changer", "cutting-edge"
- Send walls of text
- Attach portfolio in first message
- Use fake urgency ("limited availability", "only this week")
- Use generic compliments ("I love what you're doing", "impressive company")

---

### Channel: LinkedIn (3 messages)

Generate a 3-message LinkedIn sequence:

**Message 1 — Connection Request Note (Day 1)**
- HARD LIMIT: 300 characters including spaces
- Reference ONE specific thing about the contact or company (a blog post they wrote, a job posting, a product launch)
- NO pitch, NO "I'm a developer" — just a genuine reason to connect
- Sign off with freelancer's first name
- This message must make them think "this person actually knows what we're doing"

**Message 2 — Value-First Follow-up (Day 3)**
- Sent AFTER they accept the connection
- Share something genuinely useful: an insight about their tech stack, a relevant observation about their product, a resource
- Briefly mention what you do (1 sentence max) but frame it as context, not a pitch
- Keep under 500 characters
- Tone: helpful peer, not salesperson

**Message 3 — The Ask (Day 7)**
- Reference your previous messages ("Since we talked about...")
- Propose a SPECIFIC collaboration idea tied to their actual needs (use potential projects from prospect analysis if available)
- Clear CTA: "Would a 15-min call make sense?" or similar low-commitment ask
- Include an easy out: "No pressure either way"
- Keep under 600 characters

---

### Channel: Email (5 emails)

Generate a 5-email sequence:

**Email 1 — The Hook (Day 1)**
- Subject line: specific, curiosity-driven, NO clickbait, under 50 chars
- Body: 3-4 sentences MAX
- Pattern: Observation → Connection → Soft ask
- Example pattern: "Noticed [specific thing about them]. [Brief relevant insight]. Would love to chat about [specific idea]."

**Email 2 — Value Add (Day 3)**
- Subject: "Re: [previous subject]" (looks like a thread)
- Share something genuinely useful: a quick insight, a mini-audit observation, a relevant trend
- Show expertise without being preachy
- End with: "Hit reply if this resonates" or similar soft CTA

**Email 3 — Social Proof (Day 7)**
- Subject: references a similar client/project outcome
- Tell a brief story about a RELEVANT past project from the freelancer's portfolio_highlights
- Include a specific number or outcome if possible
- Connect it to the prospect's situation: "Their situation reminded me of..."
- Restate the ask

**Email 4 — Breakup Tease (Day 14)**
- Subject: "Should I stop reaching out?" or "Quick question"
- Ultra-short: "I know you're busy, so I'll keep this to 30 seconds"
- ONE final compelling reason (the strongest unused angle)
- Easy out: "No worries if the timing isn't right"

**Email 5 — Graceful Close (Day 21)**
- Subject: "Closing the loop"
- 2 sentences ONLY
- "Should I close the file on this, or is there a better time?"
- Leave the door open gracefully

---

### STEP 3 — Write Output File

**Step 3.1: Determine filename.**
Format: `OUTREACH-[NAME]-[CHANNEL].md` where:
- `[NAME]` = client name, UPPERCASE, spaces replaced with hyphens
- `[CHANNEL]` = channel name, UPPERCASE
- Example: `OUTREACH-TOKOPEDIA-LINKEDIN.md`

**Step 3.2: Write the file in this EXACT format:**

```markdown
# Outreach Sequence: [Company Name]

**Channel:** [LinkedIn/Email]
**Target Contact:** [Contact Name] — [Role]
**Company:** [Company Name] — [Industry]
**Generated:** [YYYY-MM-DD]
**Based on:** [PROSPECT-ANALYSIS.md / User-provided info]

---

## Personalization Anchors
_Specific things referenced in this sequence — verify these are still current before sending._

1. [Anchor 1 — e.g., "Tokopedia's 3 cross-platform initiatives pushed to FY2026 (GoTo Q4 2025 earnings)"]
2. [Anchor 2 — e.g., "Rico Harisin's role leading front-end engineering"]
3. [Anchor 3 — e.g., "Tokopedia Engineering blog post on Android codebase monitoring"]

---

## Message 1 — [Title] (Day 1)
[For email: **Subject:** subject line here]

[message content — fully written, ready to copy-paste and send]

**Char count:** [X]/300 [for LinkedIn msg 1 only]

---

## Message 2 — [Title] (Day 3)
[For email: **Subject:** subject line here]

[message content]

---

## Message 3 — [Title] (Day 7)
[For email: **Subject:** subject line here]

[message content]

---

[If email channel, continue with Message 4 and 5]

## Sending Strategy
- **Best day to send Message 1:** [Tuesday-Thursday recommended]
- **Best time:** [9-11 AM in contact's timezone]
- **If no response after sequence:** Wait 30 days, then try alternate channel ([suggest the next preferred channel from profile])
- **If they respond at any stage:** STOP the sequence immediately and have a real conversation

---

## Tracking Checklist
- [ ] Message 1 sent — Date: ___
- [ ] Response received? Y/N
[repeat for each message in sequence]
- [ ] Call scheduled? Y/N — Date: ___
- [ ] Outcome: ___

---
*Generated by FreelanceKit — AI Sales Toolkit for Freelancers*
```

---

### STEP 4 — Terminal Summary

After saving the file, show:

```
┌─────────────────────────────────────────────────┐
│  FREELANCEKIT — Outreach Sequence               │
│                                                 │
│  Client:   [company name]                       │
│  Channel:  [channel]                            │
│  Contact:  [name] — [role]                      │
│  Messages: [3 for LinkedIn / 5 for Email]       │
│  Hook:     [first anchor, truncated to 45ch]    │
│                                                 │
│  Output: OUTREACH-[NAME]-[CHANNEL].md           │
│  Next:   /fk followup "[company]"               │
└─────────────────────────────────────────────────┘
```
