#!/bin/bash
# Documentation Cleanup Script
# Removes consolidated source files, keeping only SSOT documents

set -e  # Exit on error

GITHUB_DIR="/root/Projects/Vordr/.github"

echo "🧹 Documentation Cleanup - Removing Consolidated Files"
echo "======================================================"
echo ""

# Files consolidated into MULTI_AGENT.md
echo "📁 Removing files consolidated into MULTI_AGENT.md..."
rm -f "$GITHUB_DIR/MULTI_AGENT_SUMMARY.md" && echo "  ✅ Deleted MULTI_AGENT_SUMMARY.md"
rm -f "$GITHUB_DIR/MULTI_AGENT_README.md" && echo "  ✅ Deleted MULTI_AGENT_README.md"
rm -f "$GITHUB_DIR/MULTI_AGENT_WORKFLOW.md" && echo "  ✅ Deleted MULTI_AGENT_WORKFLOW.md"
rm -f "$GITHUB_DIR/DEMO_MULTI_AGENT.md" && echo "  ✅ Deleted DEMO_MULTI_AGENT.md"

echo ""

# Files consolidated into META_EXPERT.md
echo "📁 Removing files consolidated into META_EXPERT.md..."
rm -f "$GITHUB_DIR/META_EXPERT_GUIDE.md" && echo "  ✅ Deleted META_EXPERT_GUIDE.md"
rm -f "$GITHUB_DIR/META_EXPERT_EXAMPLES.md" && echo "  ✅ Deleted META_EXPERT_EXAMPLES.md"
rm -f "$GITHUB_DIR/META_EXPERT_INTEGRATION.md" && echo "  ✅ Deleted META_EXPERT_INTEGRATION.md"

echo ""
echo "✅ Cleanup Complete!"
echo ""
echo "📊 Summary:"
echo "  - 7 consolidated source files removed"
echo "  - 2 SSOT documents retained (MULTI_AGENT.md, META_EXPERT.md)"
echo "  - Documentation now follows Single Source of Truth principle"
echo ""
echo "🎯 Remaining files in .github/:"
ls -1 "$GITHUB_DIR"/*.md 2>/dev/null | wc -l | xargs echo "  Total .md files:"
