#!/usr/bin/env python3
"""
Standardize tools configuration in all chatmodes based on TOOLS_CONFIG.md
"""

import os
import re
import yaml
from pathlib import Path

# Tool set definitions
TOOL_SETS = {
    'essential': [
        'edit', 'search', 'new', 'runCommands', 'executePrompt', 
        'think', 'usages', 'vscodeAPI'
    ],
    'archon': ['archon/*'],
    'development': [
        'runNotebooks', 'runTasks', 'problems', 'changes', 'testFailure'
    ],
    'python': [
        'ms-python.python/getPythonEnvironmentInfo',
        'ms-python.python/getPythonExecutableCommand',
        'ms-python.python/installPythonPackage', 
        'ms-python.python/configurePythonEnvironment'
    ],
    'github': [
        'github/github-mcp-server/*',
        'github.vscode-pull-request-github/copilotCodingAgent',
        'github.vscode-pull-request-github/activePullRequest',
        'github.vscode-pull-request-github/openPullRequest'
    ],
    'web': [
        'openSimpleBrowser', 'fetch', 'githubRepo',
        'ms-vscode.vscode-websearchforcopilot/websearch', 'extensions'
    ]
}

# Chatmode to tool set mapping
CHATMODE_TOOLS = {
    'project-manager.chatmode.md': ['essential', 'archon', 'github'],
    '3d-modeling-expert.chatmode.md': ['essential', 'archon', 'development', 'python', 'github', 'web'],
    'testing-simulation-expert.chatmode.md': ['essential', 'archon', 'development', 'python', 'github', 'web'],
    'robotics-expert.chatmode.md': ['essential', 'archon', 'development', 'python', 'github', 'web'],
    'meta-expert.chatmode.md': ['essential', 'archon', 'development', 'python', 'github', 'web']
}

def get_tools_for_chatmode(chatmode_file):
    """Get the tools list for a given chatmode file"""
    tool_sets = CHATMODE_TOOLS.get(chatmode_file, ['essential'])
    tools = []
    
    for tool_set in tool_sets:
        tools.extend(TOOL_SETS[tool_set])
    
    # Remove duplicates while preserving order
    seen = set()
    unique_tools = []
    for tool in tools:
        if tool not in seen:
            seen.add(tool)
            unique_tools.append(tool)
    
    return unique_tools

def update_chatmode_tools(chatmode_path):
    """Update tools in a chatmode file"""
    with open(chatmode_path, 'r') as f:
        content = f.read()
    
    # Extract chatmode filename
    chatmode_file = os.path.basename(chatmode_path)
    
    # Get standardized tools
    tools = get_tools_for_chatmode(chatmode_file)
    tools_str = str(tools).replace("'", "'")  # Use single quotes
    
    # Replace tools line in frontmatter
    pattern = r"^tools:\s*\[.*?\]"
    replacement = f"tools: {tools_str}"
    
    updated_content = re.sub(pattern, replacement, content, flags=re.MULTILINE | re.DOTALL)
    
    if updated_content != content:
        with open(chatmode_path, 'w') as f:
            f.write(updated_content)
        print(f"✅ Updated {chatmode_file}")
        return True
    else:
        print(f"⏸️  No changes needed for {chatmode_file}")
        return False

def main():
    """Update all chatmode files"""
    chatmodes_dir = Path("/root/Projects/Vordr/.github/chatmodes")
    
    if not chatmodes_dir.exists():
        print(f"❌ Chatmodes directory not found: {chatmodes_dir}")
        return
    
    updated_count = 0
    
    for chatmode_file in chatmodes_dir.glob("*.chatmode.md"):
        if update_chatmode_tools(chatmode_file):
            updated_count += 1
    
    print(f"\n📊 Summary: Updated {updated_count} chatmode(s)")
    
    # Create tool validation metadata for Archon
    validation_metadata = {
        "tool_sets": TOOL_SETS,
        "chatmode_mappings": CHATMODE_TOOLS,
        "last_updated": "2025-10-17T20:45:00Z"
    }
    
    validation_path = chatmodes_dir / "_tools_validation.json"
    import json
    with open(validation_path, 'w') as f:
        json.dump(validation_metadata, f, indent=2)
    
    print(f"✅ Created tool validation metadata: {validation_path}")

if __name__ == "__main__":
    main()