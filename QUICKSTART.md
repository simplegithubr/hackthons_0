# AI Employee Vault - Quick Start

## Installation
```bash
pip install -r requirements.txt
```

## Quick Test

### Test 1: Filesystem Watcher with Plan Generation
```bash
# Terminal 1: Start the watcher
cd Scripts
python filesystem_watcher.py

# Terminal 2: Create a test file
cd ..
echo "Test content" > Inbox/test_file.txt

# Expected results:
# - File moved to Needs_Action/
# - Metadata created: Needs_Action/test_file.txt.meta.md
# - Plan created: Plans/PLAN_test_file.txt.md
# - Dashboard.md updated with new status
```

### Test 2: Reasoning Workflow
```bash
cd Scripts
python reasoning_workflow.py

# Expected results:
# - Analyzes all files in Needs_Action/
# - Creates REASONING_PLAN_*.md files in Plans/
# - Logs analysis in Logs/reasoning_*.log
```

### Test 3: Scheduler Watcher
```bash
cd Scripts
python scheduler_watcher.py

# Expected results:
# - Scans every 2 minutes
# - Logs status to Logs/scheduler_*.log
# - Updates Dashboard.md periodically
```

## MCP Setup (Optional)

1. Copy template to Claude Code config:
```bash
# Windows
copy mcp_config_template.json %USERPROFILE%\.config\claude-code\mcp.json

# Mac/Linux
cp mcp_config_template.json ~/.config/claude-code/mcp.json
```

2. Edit the paths in mcp.json to match your system

3. Restart Claude Code

## What's New

✅ Automatic plan generation when files enter Needs_Action
✅ Dashboard auto-updates with file counts and timestamps
✅ Scheduler runs every 2 minutes for monitoring
✅ Intelligent reasoning workflow analyzes files
✅ MCP configuration template for Claude Code integration
✅ Email server placeholder (dry-run mode only)

## All Scripts

| Script | Purpose | When to Use |
|--------|---------|-------------|
| `filesystem_watcher.py` | Real-time Inbox monitoring | Continuous file processing |
| `scheduler_watcher.py` | Periodic status checks | Background monitoring |
| `reasoning_workflow.py` | Intelligent analysis | On-demand deep analysis |
| `email_server_mock.js` | Email placeholder | MCP integration (dry-run) |

## Logs Location
All logs are in `Logs/` with date-stamped filenames.

## Need Help?
See `UPGRADE_GUIDE.md` for detailed documentation.
