# fk-competitors — Competitive Intelligence

## Purpose
Research competing freelancers or agencies that the client might also be evaluating. Know your competition to position yourself better.

## Trigger
```
/fk competitors <client_url_or_niche>
/fk competitors https://acme.com          # who else might they hire?
/fk competitors "android developers SEA"   # who's competing in your niche
```

## Execution Flow

1. Read `config/profile.yaml`
2. Research competitors based on input:
   - If URL: what kind of freelancers would this company look for?
   - If niche: who are the top competitors in this space?
3. Analyze 3-5 competitors
4. Position your differentiators
5. Save to `COMPETITIVE-INTEL-[topic].md`

## Analysis Per Competitor

For each competing freelancer/agency:

### Profile
- Name / brand
- Platform presence (Upwork, LinkedIn, personal site)
- Niche / specialization
- Approximate rate range (if discoverable)
- Team size (solo / small team / agency)

### Strengths
- What do they do well?
- Client reviews / testimonials highlights
- Portfolio highlights
- Unique selling points

### Weaknesses
- Common complaints in reviews
- Gaps in their service
- Slow delivery signals
- Limited tech stack

### Your Advantage Over Them
- What can you offer that they can't?
- Better tech stack match?
- More relevant experience?
- Better communication / timezone?
- More competitive pricing?

## Positioning Matrix

```
                    High Rate
                       │
    Premium Agency ────┼──── Specialist Expert
                       │          ★ YOU?
                       │
    General Agency ────┼──── Budget Freelancer
                       │
                    Low Rate
         ────────────────────────────
         Generalist              Specialist
```

## Output: `COMPETITIVE-INTEL-[topic].md`
