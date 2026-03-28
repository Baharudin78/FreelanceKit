#!/bin/bash
# FreelanceKit — Installer
# Installs skills, agents, scripts, and templates for Claude Code

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CLAUDE_DIR="$HOME/.claude"
COMMANDS_DIR="$CLAUDE_DIR/commands"

echo ""
echo "╔══════════════════════════════════════════════════════════╗"
echo "║  FreelanceKit — AI Sales Toolkit for Freelancers        ║"
echo "║  12 Skills · 4 Agents · 2 Scripts · Templates           ║"
echo "╚══════════════════════════════════════════════════════════╝"
echo ""

# Create directories
mkdir -p "$COMMANDS_DIR"
mkdir -p "$CLAUDE_DIR/agents"
mkdir -p "$CLAUDE_DIR/scripts"
mkdir -p "$CLAUDE_DIR/templates"

# Install main orchestrator
echo "Installing skills..."
cp "$SCRIPT_DIR/sales/SKILL.md" "$COMMANDS_DIR/fk.md"
echo "  ✓ fk (orchestrator)"

# Install sub-skills
for skill_dir in "$SCRIPT_DIR"/skills/*/; do
    skill_name=$(basename "$skill_dir")
    if [ -f "$skill_dir/SKILL.md" ]; then
        cp "$skill_dir/SKILL.md" "$COMMANDS_DIR/$skill_name.md"
        echo "  ✓ $skill_name"
    fi
done

# Install agents
echo ""
echo "Installing agents..."
for agent_file in "$SCRIPT_DIR"/agents/*.md; do
    if [ -f "$agent_file" ]; then
        agent_name=$(basename "$agent_file")
        cp "$agent_file" "$CLAUDE_DIR/agents/$agent_name"
        echo "  ✓ ${agent_name%.md}"
    fi
done

# Install scripts
echo ""
echo "Installing scripts..."
for script_file in "$SCRIPT_DIR"/scripts/*.py; do
    if [ -f "$script_file" ]; then
        script_name=$(basename "$script_file")
        cp "$script_file" "$CLAUDE_DIR/scripts/$script_name"
        chmod +x "$CLAUDE_DIR/scripts/$script_name"
        echo "  ✓ $script_name"
    fi
done

# Install templates
echo ""
echo "Installing templates..."
for template_file in "$SCRIPT_DIR"/templates/*.md; do
    if [ -f "$template_file" ]; then
        template_name=$(basename "$template_file")
        cp "$template_file" "$CLAUDE_DIR/templates/$template_name"
        echo "  ✓ ${template_name%.md}"
    fi
done

# Copy config if not exists
echo ""
echo "Setting up config..."
if [ ! -f "$CLAUDE_DIR/freelance-kit-config.yaml" ]; then
    cp "$SCRIPT_DIR/config/profile.yaml" "$CLAUDE_DIR/freelance-kit-config.yaml"
    echo "  ✓ profile.yaml (default — edit at ~/.claude/freelance-kit-config.yaml)"
else
    echo "  ⏭ profile.yaml already exists (skipped)"
fi

# Check Python dependencies
echo ""
echo "Checking dependencies..."
if command -v python3 &>/dev/null; then
    echo "  ✓ Python3 found"
    
    MISSING=""
    python3 -c "import reportlab" 2>/dev/null || MISSING="$MISSING reportlab"
    python3 -c "import bs4" 2>/dev/null || MISSING="$MISSING beautifulsoup4"
    python3 -c "import requests" 2>/dev/null || MISSING="$MISSING requests"
    python3 -c "import yaml" 2>/dev/null || MISSING="$MISSING pyyaml"
    python3 -c "import jinja2" 2>/dev/null || MISSING="$MISSING jinja2"
    
    if [ -n "$MISSING" ]; then
        echo "  ⚠ Missing Python packages:$MISSING"
        echo "  → Run: pip install$MISSING"
    else
        echo "  ✓ All Python packages installed"
    fi
else
    echo "  ⚠ Python3 not found (optional, needed for scripts)"
fi

echo ""
echo "╔══════════════════════════════════════════════════════════╗"
echo "║  ✅ Installation complete!                              ║"
echo "║                                                         ║"
echo "║  Quick start:                                           ║"
echo "║    1. Edit ~/.claude/freelance-kit-config.yaml          ║"
echo "║    2. Open Claude Code: claude                          ║"
echo "║    3. Try: /fk prospect https://example.com             ║"
echo "╚══════════════════════════════════════════════════════════╝"
echo ""
