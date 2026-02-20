# Skill Name: Scheduler Watcher (Periodic Monitor)

## Purpose
Provides periodic system monitoring and dashboard updates independent of file processing. This skill maintains real-time visibility into system state by regularly scanning directories, counting files, and updating the dashboard with current statistics.

## Trigger
**Automatic Trigger:**
- Runs continuously with 2-minute intervals
- Executes scan immediately on startup

**Manual Trigger:**
```bash
cd Scripts
python scheduler_watcher.py
```

## Inputs
- **Vault Path:** Root directory of AI Employee system
- **Monitored Directories:** Inbox, Needs_Action, Done
- **Scan Interval:** 2 minutes (fixed)

## Processing Logic

### Step 1: Directory Scanning
- Scans Inbox directory
- Scans Needs_Action directory
- Scans Done directory
- Filters out metadata files and hidden files

### Step 2: File Counting
- Counts non-metadata files in each directory
- Excludes `.meta.md` files from count
- Excludes hidden files (starting with `.`)
- Handles errors gracefully (returns 0 on failure)

### Step 3: Status Logging
- Logs status summary to daily log file
- Records file counts for each directory
- Lists all files currently in Needs_Action
- Notes if Needs_Action is empty

### Step 4: Dashboard Update
- Appends status block to Dashboard.md
- Records current file counts
- Adds timestamp
- Marks update as "Scheduler Update"

### Step 5: Scheduling
- Uses Python schedule library
- Runs every 2 minutes
- Continues indefinitely until stopped

## Outputs

### Primary Outputs
1. **Dashboard Entry:** Status block appended to `Dashboard.md`
2. **Log Entry:** Detailed scan results in `Logs/scheduler_YYYYMMDD.log`

### Dashboard Status Block Format
```markdown
---

## System Status (Scheduler Update)
- **Inbox Files:** 3
- **Pending Tasks:** 5
- **Completed Tasks:** 12
- **Last Updated:** 2026-02-20 14:30:00
```

### Log Output Format
```
[timestamp] === Scheduled scan started ===
[timestamp] Status Summary:
[timestamp]   - Inbox: 3 files
[timestamp]   - Needs_Action: 5 files
[timestamp]   - Done: 12 files
[timestamp] Files in Needs_Action:
[timestamp]   - task1.txt
[timestamp]   - task2.txt
[timestamp] === Scheduled scan completed ===
```

## External Dependencies
- **Python Libraries:**
  - schedule (periodic execution)
  - pathlib, datetime, time, os
- **File System Access:** Read access to directories, write access to Dashboard and Logs
- **No API Keys Required**

## Safety & Human Oversight
- **No Approval Required:** Read-only monitoring, non-destructive
- **No File Modification:** Only reads and counts files
- **Dashboard Only:** Only writes to Dashboard.md and logs
- **Audit Trail:** All scans logged with timestamps
- **Stoppable:** Can be interrupted with Ctrl+C

## Integration

### Upstream Dependencies
- None (independent monitoring)

### Downstream Integrations
- **Dashboard.md:** Primary output destination
- **Human Operators:** Provides visibility into system state
- **Monitoring Systems:** Log files can be monitored externally

### Coordination
- **Independent Operation:** Can run standalone
- **Parallel to Silver Scheduler:** Can run alongside or be replaced by Silver Scheduler
- **Non-Interfering:** Does not modify files or interfere with other skills

### Relationship to Silver Scheduler
- **Silver Scheduler includes this functionality** in its dashboard update phase
- **Can run independently** if Silver Scheduler is not used
- **Redundant if Silver Scheduler is running** (both update dashboard)
- **Useful for manual mode** when running components individually

### Workflow Integration
```
Every 2 minutes:
    Scan directories
        ↓
    Count files
        ↓
    Log status
        ↓
    Update Dashboard
```

## Use Cases

### Scenario 1: Manual Component Mode
- Running individual scripts manually
- Need periodic dashboard updates
- Run scheduler_watcher.py for monitoring

### Scenario 2: Silver Scheduler Mode
- Running silver_scheduler.py (recommended)
- Dashboard updates included in cycle
- No need to run scheduler_watcher.py separately

### Scenario 3: Monitoring Only
- Not processing files actively
- Want to monitor system state
- Run scheduler_watcher.py for visibility

## Performance Metrics
- **Scan Time:** <1 second per scan
- **Interval:** 2 minutes (fixed)
- **Resource Usage:** Minimal (<10MB memory, <1% CPU)
- **Uptime:** Runs continuously until stopped

---

**Skill Type:** System Monitor
**Status:** Active (Bronze & Silver Tier)
**Execution Mode:** Continuous Scheduled Loop
**Note:** Functionality included in Silver Scheduler; can run independently if needed
