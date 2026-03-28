#!/bin/bash
# FreelanceKit — Uninstaller
# Removes all FreelanceKit skills, agents, scripts, and templates

set -e

CLAUDE_DIR="$HOME/.claude"

echo ""
echo "╔══════════════════════════════════════════════╗"
echo "║  FreelanceKit — Uninstaller                  ║"
echo "╚══════════════════════════════════════════════╝"
echo ""

# Remove skills
echo "Removing skills..."
for skill in fk fk-prospect fk-proposal fk-outreach fk-pricing fk-followup fk-prep fk-scope fk-objections fk-competitors fk-contract fk-report; do
    if [ -f "$CLAUDE_DIR/commands/$skill.md" ]; then
        rm "$CLAUDE_DIR/commands/$skill.md"
        echo "  ✓ $skill"
    fi
done

# Remove agents
echo ""
echo "Removing agents..."
for agent in client-research project-match contact-finder outreach-draft; do
    if [ -f "$CLAUDE_DIR/agents/$agent.md" ]; then
        rm "$CLAUDE_DIR/agents/$agent.md"
        echo "  ✓ $agent"
    fi
done

# Remove scripts
echo ""
echo "Removing scripts..."
for script in analyze_client.py pricing_engine.py portfolio_matcher.py generate_pdf.py; do
    if [ -f "$CLAUDE_DIR/scripts/$script" ]; then
        rm "$CLAUDE_DIR/scripts/$script"
        echo "  ✓ $script"
    fi
done

# Remove templates
echo ""
echo "Removing templates..."
for template in proposal-template.md outreach-linkedin.md outreach-email.md outreach-upwork.md scope-of-work.md contract-basic.md; do
    if [ -f "$CLAUDE_DIR/templates/$template" ]; then
        rm "$CLAUDE_DIR/templates/$template"
        echo "  ✓ ${template%.md}"
    fi
done

echo ""
echo "✅ FreelanceKit uninstalled."
echo "   Note: ~/.claude/freelance-kit-config.yaml was NOT removed (your profile data)."
echo "   To remove it: rm ~/.claude/freelance-kit-config.yaml"
echo ""
