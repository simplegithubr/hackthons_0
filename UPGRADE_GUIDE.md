# AI Employee Vault - System Upgrade Documentation

## Overview
The AI Employee Vault has been upgraded with automated plan generation, dashboard updates, scheduling, and intelligent reasoning capabilities.

## New Features

### 1. Automatic Plan Generation
When files appear in `Needs_Action/`, the system automatically creates plan files in `Plans/` with the format `PLAN_<filename>.md`.

### 2. Dashboard Auto-Updates
The system automatically updates `Dashboard.md` with:
- File counts (Inbox, Needs_Action, Done)
- Timestamps
- System status

### 3. Scheduler Watcher
Runs every 2 minutes to monitor the system and update status.

### 4. Intelligent Reasoning Workflow
Analyzes files and generates intelligent processing plans based on:
- File type detection
- Content analysis
- Priority assessment
- Recommended actions

### 5. MCP Email Server (Placeholder)
Configuration template for Claude Code MCP integration (dry-run mode only).

---

## Installation & Setup

### Prerequisites
```bash
pip install schedule
```

### File Structure
```
AI_Employee_Vault/
├── Inbox/              # Drop files here
├── Needs_Action/       # Files awaiting processing
├── Done/               # Completed files
├── Plans/              # Generated plan files
├── Logs/               # System logs
├── Scripts/
│   ├── filesystem_watcher.py      # Main watcher (upgraded)
│   ├── scheduler_watcher.py       # Periodic scanner (NEW)
│   ├── reasoning_workflow.py      # Intelligent planning (NEW)
│   └── email_server_mock.js       # Email placeholder (NEW)
└── Dashboard.md        # Auto-updated dashboard
```

---

## Usage

### Option 1: Filesystem Watcher (Continuous)
Monitors `Inbox/` continuously and processes files immediately.

```bash
cd Scripts
python filesystem_watcher.py
```

**Features:**
- Detects new files in Inbox
- Moves to Needs_Action
- Creates metadata files
- Generates plan files automatically
- Updates dashboard

**When to use:** Run this when you want real-time file processing.

---

### Option 2: Scheduler Watcher (Periodic)
Scans `Needs_Action/` every 2 minutes and logs status.

```bash
cd Scripts
python scheduler_watcher.py
```

**Features:**
- Runs every 2 minutes
- Counts files in all directories
- Logs status summaries
- Updates dashboard periodically

**When to use:** Run this for periodic monitoring without continuous watching.

---

### Option 3: Reasoning Workflow (On-Demand)
Analyzes files in `Needs_Action/` and generates intelligent plans.

```bash
cd Scripts
python reasoning_workflow.py
```

**Features:**
- Analyzes file types and content
- Generates reasoning-based plans
- Assesses priority levels
- Provides recommended actions

**When to use:** Run this when you want AI-powered analysis of pending tasks.

---

## Workflow Examples

### Example 1: New File Processing
1. Drop `report.txt` into `Inbox/`
2. Filesystem watcher detects it
3. Moves to `Needs_Action/report.txt`
4. Creates `Needs_Action/report.txt.meta.md`
5. Generates `Plans/PLAN_report.txt.md`
6. Updates `Dashboard.md`

### Example 2: Intelligent Analysis
1. Files accumulate in `Needs_Action/`
2. Run `python reasoning_workflow.py`
3. System analyzes each file
4. Generates `Plans/REASONING_PLAN_<filename>.md` with:
   - File type detection
   - Content analysis
   - Priority assessment
   - Recommended actions

### Example 3: Scheduled Monitoring
1. Start `python scheduler_watcher.py`
2. Every 2 minutes:
   - Scans all directories
   - Logs file counts
   - Updates dashboard
   - Lists pending files

---

## MCP Configuration (Claude Code)

### Setup Instructions

1. **Locate your Claude Code config directory:**
   - Windows: `%USERPROFILE%\.config\claude-code\`
   - Mac/Linux: `~/.config/claude-code/`

2. **Copy the template:**
   ```bash
   cp mcp_config_template.json ~/.config/claude-code/mcp.json
   ```

3. **Edit paths in mcp.json:**
   - Update the filesystem path to your vault location
   - Update the email server path if needed

### Configuration Details

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "YOUR_VAULT_PATH"],
      "description": "Filesystem access for AI Employee Vault"
    },
    "email-server-placeholder": {
      "command": "node",
      "args": ["YOUR_VAULT_PATH/Scripts/email_server_mock.js"],
      "env": {
        "DRY_RUN": "true",
        "LOG_ONLY": "true"
      },
      "description": "Email server placeholder (dry-run mode only)"
    }
  }
}
```

**Important:** The email server is a placeholder and runs in dry-run mode only. No real emails will be sent.

---

## Log Files

All scripts generate log files in `Logs/`:

- `watcher_YYYYMMDD.log` - Filesystem watcher logs
- `scheduler_YYYYMMDD.log` - Scheduler watcher logs
- `reasoning_YYYYMMDD.log` - Reasoning workflow logs
- `email_mock_YYYYMMDD.log` - Email server logs (if running)

---

## Plan File Formats

### Standard Plan (from filesystem_watcher.py)
```markdown
# Task: Process <filename>

## File Analysis
- Filename, location, timestamp
- Content preview

## Processing Plan
### Step 1: Review content
### Step 2: Decide action
### Step 3: Move to Done

## Notes
*Generated by AI Employee*
```

### Reasoning Plan (from reasoning_workflow.py)
```markdown
# Intelligent Processing Plan: <filename>

## File Analysis
- Type, size, priority

## AI Reasoning
- Analysis conclusions
- Detected patterns

## Recommended Actions
1. Specific action items

## Processing Workflow
- Phase-by-phase breakdown

## Notes
*Generated by AI Employee Reasoning Workflow*
```

---

## Dashboard Updates

The dashboard is automatically updated with status blocks:

```markdown
## System Status (Auto-Updated)
- **Inbox Files:** X
- **Pending Tasks:** Y
- **Completed Tasks:** Z
- **Last Updated:** YYYY-MM-DD HH:MM:SS
```

---

## Troubleshooting

### Issue: "schedule module not found"
**Solution:** Install the schedule library
```bash
pip install schedule
```

### Issue: Plans not being generated
**Solution:** Check that:
- `Plans/` directory exists
- Filesystem watcher is running
- Files are being moved to `Needs_Action/`

### Issue: Dashboard not updating
**Solution:** Check that:
- `Dashboard.md` exists and is writable
- Scripts have write permissions
- No file locks on Dashboard.md

### Issue: Email server not starting
**Solution:**
- Ensure Node.js is installed
- This is a mock server - it only logs, doesn't send emails
- Check `Logs/email_mock_*.log` for status

---

## Running Multiple Scripts

You can run multiple scripts simultaneously:

**Terminal 1:**
```bash
python filesystem_watcher.py
```

**Terminal 2:**
```bash
python scheduler_watcher.py
```

**Terminal 3 (as needed):**
```bash
python reasoning_workflow.py
```

---

## Safety Notes

- All existing functionality is preserved
- Scripts create directories if they don't exist
- Metadata files are never processed (`.meta.md` files are skipped)
- Hidden files (starting with `.`) are ignored
- Email server is dry-run only - no real emails sent

---

## Next Steps

1. Install dependencies: `pip install schedule`
2. Test filesystem watcher: Drop a file in `Inbox/`
3. Check generated plan in `Plans/`
4. Review dashboard updates
5. Run reasoning workflow for intelligent analysis
6. Configure MCP if using Claude Code

---

## Support

For issues or questions:
- Check log files in `Logs/`
- Review this documentation
- Verify file permissions
- Ensure all directories exist

---

*Last Updated: 2026-02-14*
*AI Employee Vault v2.0*
