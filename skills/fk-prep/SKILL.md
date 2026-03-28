# fk-prep — Meeting Preparation Brief

## Purpose
Generate a comprehensive meeting prep document before a client call. Gives you talking points, discovery questions, objection responses, and a one-page cheat sheet.

## Trigger
```
/fk prep <url_or_client_name> [--type <discovery|pitch|negotiation|kickoff>]
```

Default type: `discovery` (first call with prospect)

## Execution Flow

1. Read `config/profile.yaml`
2. Check for `PROSPECT-ANALYSIS.md` — use all data if available
3. If URL provided and no prior analysis, run quick research
4. Generate meeting brief based on type
5. Save to `MEETING-PREP-[name].md`

## Meeting Brief Structure

### Header
- Company name, URL
- Meeting type (discovery/pitch/negotiation/kickoff)
- Attendee(s) if known (from contact-finder data)
- Date/time placeholder

### Company Snapshot (1 paragraph)
- What they do, industry, size
- Recent news or milestones
- Their likely pain points

### Attendee Profiles
For each known attendee:
- Name, role, LinkedIn
- What they care about (based on role)
- Communication style hints (if available from social media)

### Talking Points (5-7 points)
Based on meeting type:
- **Discovery:** Questions to understand their needs
- **Pitch:** Key value props matched to their pain points
- **Negotiation:** Your anchors, walk-away points, alternatives
- **Kickoff:** Timeline, communication plan, first deliverable

### Discovery Questions (10 questions)
Organized by category:
1. **Current State** — "What are you using today for [X]?"
2. **Pain Points** — "What's the biggest frustration with [current solution]?"
3. **Goals** — "If this project is successful, what does that look like in 6 months?"
4. **Budget** — "Do you have a budget range in mind?" (ask naturally, not first)
5. **Timeline** — "When would you ideally want this live?"
6. **Decision Process** — "Who else is involved in this decision?"
7. **Competition** — "Are you evaluating other freelancers/agencies?"
8. **Technical** — "Do you have any technical requirements or constraints?"
9. **Past Experience** — "Have you worked with freelancers before? How was that?"
10. **Next Steps** — "If we're a good fit, what would the next step look like?"

### Objection Cheat Sheet (5 common)
| Objection | Response |
|-----------|----------|
| "Too expensive" | [prepared response] |
| "Need to think about it" | [prepared response] |
| "We're talking to others" | [prepared response] |
| "Timeline is too long" | [prepared response] |
| "Can you do it cheaper?" | [prepared response] |

### One-Page Cheat Sheet
A condensed reference card:
```
┌─────────────────────────────────────┐
│  CHEAT SHEET — [Company Name]       │
│                                     │
│  They do: [one-liner]               │
│  They need: [your assessment]       │
│  Your angle: [hook]                 │
│  Ask for: [desired outcome]         │
│  Watch out for: [risk/concern]      │
│  Their budget: [signal]             │
│  Decision maker: [name]             │
│  Follow-up: [next step plan]        │
└─────────────────────────────────────┘
```

## Output: `MEETING-PREP-[name].md`

## Terminal Summary
```
┌─────────────────────────────────────────────────┐
│  FREELANCEKIT — Meeting Prep                    │
│                                                 │
│  Client:       [name]                           │
│  Type:         [discovery/pitch/etc]            │
│  Attendees:    [count] profiled                 │
│  Talk Points:  [count] prepared                 │
│  Questions:    10 ready                         │
│  Objections:   5 with responses                 │
│                                                 │
│  Output: MEETING-PREP-[name].md                 │
└─────────────────────────────────────────────────┘
```
