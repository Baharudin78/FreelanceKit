# fk-report — Pipeline Report Generator

## Purpose
Generate a summary report of all prospects analyzed, proposals sent, and pipeline status. Aggregates data from all prior FreelanceKit outputs in the current directory.

## Trigger
```
/fk report [--format <md|pdf>]
```

## Execution Flow

1. Scan current directory for all FreelanceKit outputs:
   - `PROSPECT-ANALYSIS*.md` → prospects analyzed
   - `CLIENT-PROPOSAL*.md` → proposals sent
   - `OUTREACH-*.md` → outreach sequences created
   - `FOLLOWUP-*.md` → follow-ups generated
   - `PRICING-*.md` → pricing calculated
2. Parse each file for key data points (score, grade, client name, status)
3. Aggregate into pipeline report
4. Save to `PIPELINE-REPORT.md`
5. If `--format pdf`: run `scripts/generate_pdf.py`

## Report Structure

### Pipeline Summary
```
┌─────────────────────────────────────────────────────────┐
│  FREELANCEKIT — Pipeline Report                         │
│  Generated: [date]                                      │
│                                                         │
│  Total Prospects:  [count]                              │
│  Proposals Sent:   [count]                              │
│  Avg Score:        [avg]/100                            │
│  Top Prospect:     [name] — [score]                     │
│  Est. Pipeline:    [currency] [total potential value]    │
└─────────────────────────────────────────────────────────┘
```

### Prospect Table
| # | Company | Score | Grade | Status | Est. Value | Next Action |
|---|---------|-------|-------|--------|------------|-------------|
| 1 | [name] | 85 | A | Proposal Sent | $X,XXX | Follow up Day 3 |
| 2 | [name] | 72 | B | Researched | $X,XXX | Send outreach |

### Pipeline by Stage
```
Researched:    ████████  [count]
Contacted:     █████     [count]
Proposal Sent: ███       [count]
Negotiating:   ██        [count]
Won:           █         [count]
Lost:          █         [count]
```

### Recommendations
- Top 3 prospects to prioritize
- Prospects to drop (Grade D)
- Suggested next actions for each active prospect

## Output: `PIPELINE-REPORT.md` or `PIPELINE-REPORT-[date].pdf`
