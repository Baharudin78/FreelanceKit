# fk-objections — Objection Handling Playbook

## Purpose
Generate a playbook for handling common client objections specific to your niche, service type, or a particular prospect situation.

## Trigger
```
/fk objections <topic_or_niche>
/fk objections "mobile app development"
/fk objections "freelance pricing"
/fk objections --for <client_name>
```

## Execution Flow

1. Read `config/profile.yaml` for niche context
2. If `--for <client>` specified, load `PROSPECT-ANALYSIS.md` for tailored objections
3. Generate objection playbook based on topic/niche
4. Save to `OBJECTION-PLAYBOOK-[topic].md`

## Universal Freelancer Objections (Always Include)

### 1. "You're too expensive"
**What they mean:** "I don't understand the value yet" or "I have budget constraints"
**Response framework:**
- Acknowledge: "I understand budget is important"
- Reframe: Compare to cost of NOT solving the problem
- Break down: Show per-feature or per-month cost
- Offer tiers: "I have a Basic option that might fit better"
- Never: Immediately drop your price — it signals low confidence

### 2. "I need to think about it"
**What they mean:** "I'm not convinced" or "I need to talk to someone else"
**Response framework:**
- Ask: "Totally fair — is there a specific concern I can address?"
- Uncover: "Is there someone else who should be part of this conversation?"
- Set timeline: "When would be a good time to reconnect?"
- Never: Pressure them — it backfires with freelance clients

### 3. "We're talking to other freelancers"
**What they mean:** They're comparison shopping (normal and healthy)
**Response framework:**
- Stay confident: "That makes sense — you should find the best fit"
- Differentiate: Share what makes your approach unique
- Ask: "What criteria are most important in your decision?"
- Never: Badmouth competitors

### 4. "Can you start tomorrow / this week?"
**What they mean:** They're in a rush (could be good or red flag)
**Response framework:**
- Clarify urgency: "Is there a deadline driving this?"
- Set expectations: "I can start [date], here's what we can accomplish in the first week"
- Rush fee: If genuinely urgent, a 20-30% rush fee is standard
- Never: Promise unrealistic timelines to win the project

### 5. "My nephew / intern can do this"
**What they mean:** They don't understand the complexity
**Response framework:**
- Don't argue: "They might be able to! Here's what I bring differently..."
- Show complexity: Explain the non-obvious parts (architecture, scalability, security)
- Cost of failure: "What happens if it doesn't work the first time?"
- Never: Be condescending about the nephew

### 6. "Can you do it for equity / exposure / free?"
**What they mean:** They don't have budget (or don't value your work)
**Response framework:**
- Be direct but kind: "I appreciate the offer, but I work on paid projects"
- If startup: "I'd be happy to discuss a reduced rate with milestone bonuses"
- Never: Accept pure equity unless you genuinely believe in the business
- Red flag level: High — this client may be difficult throughout

### 7. "The last freelancer burned us"
**What they mean:** They have trust issues (and probably legitimate ones)
**Response framework:**
- Empathize: "That's frustrating, and I'm sorry that happened"
- Differentiate: "Here's how I prevent that: [milestone payments, weekly demos, clear SOW]"
- Offer safety: "Let's start with a small paid pilot project"
- Never: Promise you're "not like the others" — show it instead

### 8. "We want to own all the code / IP"
**What they mean:** Standard request, usually reasonable
**Response framework:**
- Default: "Absolutely — full IP transfer on final payment is standard in my contracts"
- Clarify: Distinguish between custom code (theirs) and your reusable tools/libraries (yours)
- Never: Give away IP before getting paid

### 9. "Can you guarantee results?"
**What they mean:** They want risk mitigation
**Response framework:**
- Be honest: "I can guarantee quality work and meeting specs — results depend on many factors"
- Offer proof: Portfolio, case studies, references
- Structure: "Milestone-based payments so you can evaluate at each stage"
- Never: Guarantee specific business outcomes you can't control

### 10. "Your timeline is too long"
**What they mean:** They want it faster (or don't understand the work involved)
**Response framework:**
- Explain: Brief breakdown of why each phase matters
- Options: "We could reduce scope to hit a shorter timeline"
- Trade-offs: "Faster is possible with [more budget / reduced features / phased delivery]"
- Never: Cut corners to meet unrealistic deadlines

## Output Format

```markdown
# Objection Handling Playbook: [Topic]

**Niche:** [from profile]
**Generated:** [date]

---

## Objection 1: "[objection]"
**What they really mean:** [interpretation]
**Best response:** [word-for-word script]
**Follow-up if they push back:** [escalation response]
**Red flag level:** Low / Medium / High

---

[Repeat for each objection]

---

## Quick Reference Card

| Objection | One-Line Response |
|-----------|------------------|
| Too expensive | "Let me show you the ROI breakdown" |
| Need to think | "What specific concern can I address?" |
| ... | ... |

---
*Generated by FreelanceKit*
```
