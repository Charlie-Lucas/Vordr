#!/bin/bash
set -e

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${BLUE}🚀 Multi-Agent Workflow Setup${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

# Step 1: Create .vscode directory if needed
echo -e "${YELLOW}📁 Setting up VS Code configuration...${NC}"
mkdir -p .vscode

# Step 2: Configure VS Code settings
cat > .vscode/settings.json <<EOF
{
  "chat.promptFiles": true,
  "chat.mode.default": "project-manager",
  "files.associations": {
    "*.prompt.md": "markdown",
    "*.chatmode.md": "markdown"
  },
  "markdown.validate.enabled": false,
  "editor.wordWrap": "on"
}
EOF
echo -e "${GREEN}✅ VS Code settings configured${NC}"

# Step 3: Verify Archon MCP connection
echo ""
echo -e "${YELLOW}🔌 Checking Archon MCP connection...${NC}"
if curl -s http://localhost:8051/health > /dev/null 2>&1; then
    echo -e "${GREEN}✅ Archon MCP is running${NC}"
else
    echo -e "${RED}⚠️  Archon MCP is not running${NC}"
    echo -e "${YELLOW}   Start it with: docker compose up -d archon-mcp${NC}"
fi

# Step 4: Verify prompt files structure
echo ""
echo -e "${YELLOW}📋 Verifying prompt files structure...${NC}"
PROMPT_COUNT=$(find .github/prompts -name "*.prompt.md" 2>/dev/null | wc -l)
CHATMODE_COUNT=$(find .github/chatmodes -name "*.chatmode.md" 2>/dev/null | wc -l)

echo -e "${GREEN}✅ Found ${PROMPT_COUNT} prompt files${NC}"
echo -e "${GREEN}✅ Found ${CHATMODE_COUNT} chatmodes${NC}"

# Step 5: Create quick reference
echo ""
echo -e "${YELLOW}📖 Creating quick reference...${NC}"
cat > .vscode/QUICK_REFERENCE.md <<EOF
# 🚀 Multi-Agent Workflow Quick Reference

## Essential Commands

\`\`\`bash
# List available tasks
/list-tasks

# Execute current task (auto-routes to chatmode)
/execute-task

# Start a specific task
/start-task

# Complete current task
/complete-task
\`\`\`

## Chatmodes Available

- \`@project-manager\` - Task coordination and planning
- \`@3d-modeling-expert\` - Parametric CAD and URDF
- \`@testing-simulation-expert\` - Testing and validation
- \`@robotics-expert\` - Robot simulation
- \`@documentation-expert\` - Technical writing
- \`@git-expert\` - Git workflow and commits
- \`@meta-expert\` - Configuration and optimization

## Quick Start (5 minutes)

1. Read: [.github/prompts/QUICKSTART.md](.github/prompts/QUICKSTART.md)
2. Try: \`/list-tasks\`
3. Pick a task and run: \`/execute-task\`
4. Follow the prompts!

## Full Documentation

- [System Overview](.github/prompts/README.md)
- [Architecture](.github/prompts/ARCHITECTURE.md)
- [Performance Analysis](.github/WORKFLOW_PERFORMANCE_ANALYSIS.md)

## Troubleshooting

**Prompts not showing up?**
- Check \`chat.promptFiles\` is enabled in settings
- Reload VS Code window

**Archon MCP not connecting?**
- Run: \`docker compose up -d archon-mcp\`
- Check: \`curl http://localhost:8051/health\`

**Need help?**
- See [Troubleshooting Guide](.github/prompts/QUICKSTART.md#troubleshooting)
EOF
echo -e "${GREEN}✅ Quick reference created at .vscode/QUICK_REFERENCE.md${NC}"

# Step 6: Summary
echo ""
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}🎉 Setup Complete!${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""
echo -e "${YELLOW}Next steps:${NC}"
echo -e "  1. Reload VS Code window (Ctrl+Shift+P → Reload Window)"
echo -e "  2. Open Copilot Chat"
echo -e "  3. Type: ${GREEN}/list-tasks${NC}"
echo -e "  4. Pick a task and type: ${GREEN}/execute-task${NC}"
echo ""
echo -e "${BLUE}📖 Quick Reference: .vscode/QUICK_REFERENCE.md${NC}"
echo -e "${BLUE}📚 Full Docs: .github/prompts/README.md${NC}"
echo ""
echo -e "${GREEN}Happy coding! 🚀${NC}"
echo ""
