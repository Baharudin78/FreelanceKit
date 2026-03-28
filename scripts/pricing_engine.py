#!/usr/bin/env python3
"""
pricing_engine.py — Calculate project pricing with phase breakdown.

Usage:
    python3 scripts/pricing_engine.py --scope "mobile app 15 screens" --timeline "2 months" --config config/profile.yaml

Output:
    JSON with pricing breakdown, tiers, and payment schedule.
"""

import sys
import json
import argparse
import re

try:
    import yaml
except ImportError:
    print(json.dumps({"error": "Missing pyyaml. Run: pip install pyyaml"}))
    sys.exit(1)


# Hour estimates by project type keywords
PROJECT_ESTIMATES = {
    # Mobile
    "mobile app": {"base_hours": 200, "per_screen": 8},
    "android app": {"base_hours": 180, "per_screen": 8},
    "ios app": {"base_hours": 180, "per_screen": 8},
    "flutter app": {"base_hours": 160, "per_screen": 7},
    "kmp app": {"base_hours": 200, "per_screen": 9},
    
    # Web
    "web app": {"base_hours": 180, "per_screen": 6},
    "website": {"base_hours": 80, "per_screen": 4},
    "landing page": {"base_hours": 30, "per_screen": 3},
    "dashboard": {"base_hours": 160, "per_screen": 8},
    "ecommerce": {"base_hours": 250, "per_screen": 7},
    
    # Design
    "ui design": {"base_hours": 60, "per_screen": 3},
    "ux design": {"base_hours": 80, "per_screen": 4},
    "branding": {"base_hours": 40, "per_screen": 0},
    "logo": {"base_hours": 20, "per_screen": 0},
    
    # Other
    "api": {"base_hours": 100, "per_screen": 0},
    "backend": {"base_hours": 120, "per_screen": 0},
    "consulting": {"base_hours": 20, "per_screen": 0},
}

# Phase distribution
PHASES = {
    "Discovery & Planning": 0.10,
    "Design / Architecture": 0.15,
    "Core Development": 0.45,
    "Testing & QA": 0.15,
    "Deployment & Handoff": 0.10,
}

BUFFER_PERCENT = 0.15

# Tier multipliers
TIERS = {
    "Basic": {
        "multiplier": 1.0,
        "includes": "Core scope, 1 revision round, email support"
    },
    "Standard": {
        "multiplier": 1.25,
        "includes": "Full scope, 2 revision rounds, 30-day support, priority Slack"
    },
    "Premium": {
        "multiplier": 1.5,
        "includes": "Full scope, unlimited revisions, 90-day support, priority Slack, weekly calls"
    }
}


def detect_project_type(scope):
    """Detect project type from scope description."""
    scope_lower = scope.lower()
    
    for project_type, estimates in PROJECT_ESTIMATES.items():
        if project_type in scope_lower:
            return project_type, estimates
    
    # Default
    return "custom project", {"base_hours": 120, "per_screen": 5}


def extract_screen_count(scope):
    """Extract number of screens/pages from scope description."""
    patterns = [
        r'(\d+)\s*screens?',
        r'(\d+)\s*pages?',
        r'(\d+)\s*views?',
        r'(\d+)\s*sections?',
    ]
    
    for pattern in patterns:
        match = re.search(pattern, scope.lower())
        if match:
            return int(match.group(1))
    
    return 0


def parse_timeline(timeline_str):
    """Parse timeline string into weeks."""
    timeline_lower = timeline_str.lower()
    
    week_match = re.search(r'(\d+)\s*weeks?', timeline_lower)
    month_match = re.search(r'(\d+)\s*months?', timeline_lower)
    day_match = re.search(r'(\d+)\s*days?', timeline_lower)
    
    if month_match:
        return int(month_match.group(1)) * 4
    elif week_match:
        return int(week_match.group(1))
    elif day_match:
        return max(1, int(day_match.group(1)) // 7)
    
    return 8  # Default 8 weeks


MAX_HOURS_PER_WEEK = 40  # Sustainable full-time ceiling


def calculate_pricing(scope, timeline, hourly_rate, currency):
    """Calculate complete pricing breakdown."""

    project_type, estimates = detect_project_type(scope)
    screen_count = extract_screen_count(scope)
    weeks = parse_timeline(timeline)

    # Calculate total hours
    base = estimates["base_hours"]
    screen_hours = screen_count * estimates["per_screen"]
    subtotal_hours = base + screen_hours
    buffer_hours = int(subtotal_hours * BUFFER_PERCENT)
    total_hours = subtotal_hours + buffer_hours

    # Phase breakdown
    phases = {}
    for phase_name, pct in PHASES.items():
        hours = int(subtotal_hours * pct)
        phases[phase_name] = {
            "hours": hours,
            "cost": hours * hourly_rate,
            "percentage": f"{int(pct * 100)}%"
        }

    phases["Buffer"] = {
        "hours": buffer_hours,
        "cost": buffer_hours * hourly_rate,
        "percentage": f"{int(BUFFER_PERCENT * 100)}%"
    }

    # Tier pricing
    base_total = total_hours * hourly_rate
    tiers = {}
    for tier_name, tier_info in TIERS.items():
        tier_total = int(base_total * tier_info["multiplier"])
        tiers[tier_name] = {
            "total": tier_total,
            "formatted": f"{currency} {tier_total:,}",
            "includes": tier_info["includes"],
            "multiplier": f"{tier_info['multiplier']}x"
        }

    # Payment schedule based on Standard (recommended) tier
    standard_total = tiers["Standard"]["total"]
    payment_schedule = [
        {"milestone": "Project Kickoff", "percentage": "30%", "amount": int(standard_total * 0.30)},
        {"milestone": "Mid-Project Review", "percentage": "30%", "amount": int(standard_total * 0.30)},
        {"milestone": "Final Delivery", "percentage": "30%", "amount": int(standard_total * 0.30)},
        {"milestone": "Acceptance (14 days)", "percentage": "10%", "amount": int(standard_total * 0.10)},
    ]

    hours_per_week = round(total_hours / max(weeks, 1), 1)

    # Feasibility check — warn if timeline is too tight
    feasibility = "ok"
    suggested_weeks = weeks
    if hours_per_week > MAX_HOURS_PER_WEEK:
        feasibility = "tight"
        suggested_weeks = max(weeks, -(-total_hours // MAX_HOURS_PER_WEEK))  # ceil division

    return {
        "project_type": project_type,
        "scope": scope,
        "timeline": timeline,
        "timeline_weeks": weeks,
        "hourly_rate": hourly_rate,
        "currency": currency,
        "hours": {
            "base": base,
            "screens": screen_hours,
            "screen_count": screen_count,
            "subtotal": subtotal_hours,
            "buffer": buffer_hours,
            "total": total_hours,
        },
        "phases": phases,
        "base_total": base_total,
        "base_total_formatted": f"{currency} {base_total:,}",
        "tiers": tiers,
        "payment_schedule": payment_schedule,
        "hours_per_week": hours_per_week,
        "feasibility": {
            "status": feasibility,
            "max_hours_per_week": MAX_HOURS_PER_WEEK,
            "suggested_weeks": suggested_weeks,
            "suggested_timeline": f"~{(suggested_weeks + 3) // 4} months" if suggested_weeks >= 4 else f"{suggested_weeks} weeks",
        },
    }


def calculate_hourly_card(hourly_rate, currency, skills):
    """Generate an hourly rate card."""
    return {
        "mode": "hourly",
        "currency": currency,
        "hourly_rate": hourly_rate,
        "daily_rate": hourly_rate * 8,
        "weekly_rate": hourly_rate * 40,
        "formatted": {
            "hourly": f"{currency} {hourly_rate}",
            "daily": f"{currency} {hourly_rate * 8:,}",
            "weekly": f"{currency} {hourly_rate * 40:,}",
        },
        "skills": skills,
        "minimum_engagement": "8 hours",
    }


def calculate_retainer(hourly_rate, currency):
    """Generate monthly retainer pricing options."""
    options = {
        "Part-time (10 hrs/wk)": {"hours_week": 10, "discount": 0.05},
        "Half-time (20 hrs/wk)": {"hours_week": 20, "discount": 0.10},
        "Full-time (40 hrs/wk)": {"hours_week": 40, "discount": 0.15},
    }
    retainers = {}
    for name, opt in options.items():
        effective_rate = hourly_rate * (1 - opt["discount"])
        monthly_hours = opt["hours_week"] * 4
        monthly_cost = int(effective_rate * monthly_hours)
        retainers[name] = {
            "hours_per_week": opt["hours_week"],
            "hours_per_month": monthly_hours,
            "effective_rate": round(effective_rate, 2),
            "discount": f"{int(opt['discount'] * 100)}%",
            "monthly_cost": monthly_cost,
            "formatted": f"{currency} {monthly_cost:,}/month",
        }
    return {
        "mode": "retainer",
        "currency": currency,
        "base_hourly_rate": hourly_rate,
        "options": retainers,
        "terms": "Billed on 1st of each month. Net-15 payment. 30-day cancellation notice.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="FreelanceKit Pricing Engine")
    parser.add_argument("--scope", help="Project scope description")
    parser.add_argument("--timeline", help="Project timeline (e.g., '2 months')")
    parser.add_argument("--config", default="config/profile.yaml", help="Path to profile.yaml")
    parser.add_argument("--hourly", action="store_true", help="Show hourly rate card")
    parser.add_argument("--retainer", action="store_true", help="Show retainer pricing")

    args = parser.parse_args()

    # Load profile
    hourly_rate = 50
    currency = "USD"
    skills = []

    try:
        with open(args.config, "r") as f:
            profile = yaml.safe_load(f)
            hourly_rate = profile.get("hourly_rate", 50)
            currency = profile.get("currency", "USD")
            skills = profile.get("skills", [])
    except FileNotFoundError:
        pass  # Use defaults

    if args.hourly:
        result = calculate_hourly_card(hourly_rate, currency, skills)
    elif args.retainer:
        result = calculate_retainer(hourly_rate, currency)
    elif args.scope and args.timeline:
        result = calculate_pricing(args.scope, args.timeline, hourly_rate, currency)
    else:
        result = {"error": "Usage: --scope '...' --timeline '...' | --hourly | --retainer", "status": "error"}
        sys.exit(1)

    print(json.dumps(result, indent=2, ensure_ascii=False))
