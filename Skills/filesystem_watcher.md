# Skill Name: Filesystem Watcher

## Purpose
Continuously monitors the Inbox directory for new files and automatically processes them into the AI Employee workflow. This skill serves as the primary entry point for file-based tasks, ensuring no incoming work is missed.

## Trigger
**Automatic Trigger:**
- Runs continuously in background mode
- Scans Inbox directory every 5 seconds
- Detects any new files that haven't been processed yet

**Manual Trigger:**
```bash
cd Scripts
python filesystem_watcher.py
```

## Inputs
- **Source Directory:** `Inbox/` folder
- **File Types:** All file types (text, binary, documents, images, etc.)
- **Exclusions:** Hidden files (starting with `.`) and metadata files (`.meta.md`)

## Processing Logic

### Step 1: Detection
- Scans Inbox directory every 5 seconds
- Identifies new files not in the processed files set
- Ignores hidden files and metadata files

### Step 2: File Transfer
- Copies detected file from Inbox to Needs_Action
- Preserves original file metadata (timestamps, permissions)
- Original file remains in Inbox for reference

### Step 3: Metadata Generation
- Creates `.meta.md` file alongside the processed file
- Records file information: name, size, timestamps, location
- Initializes processing status fields
- Adds placeholder for processing notes

### Step 4: Plan Creation
- Generates basic `PLAN_[filename].md` in Plans folder
- Includes file analysis and processing steps
- Provides structured workflow phases

### Step 5: Dashboard Update
- Appends status update to Dashboard.md
- Records file counts and timestamp
- Logs processing activity

### Step 6: State Tracking
- Marks file as processed in memory set
- Prevents duplicate processing
- Maintains processing history

## Outputs

### Primary Outputs
1. **Processed File:** Copy in `Needs_Action/[filename]`
2. **Metadata File:** `Needs_Action/[filename].meta.md`
3. **Basic Plan:** `Plans/PLAN_[filename].md`
4. **Dashboard Entry:** Appended status block in `Dashboard.md`
5. **Log Entry:** Timestamped record in `Logs/watcher_YYYYMMDD.log`

### File Flow
```
Inbox/file.txt
    ↓ (detected)
Needs_Action/file.txt (copied)
Needs_Action/file.txt.meta.md (created)
Plans/PLAN_file.txt.md (created)
Dashboard.md (updated)
Logs/watcher_20260220.log (logged)
```

## External Dependencies
- **Python Libraries:** `pathlib`, `shutil`, `datetime`, `time`
- **File System Access:** Read access to Inbox, write access to Needs_Action, Plans, Logs
- **No API Keys Required**

## Safety & Human Oversight
- **No Approval Required:** This skill operates autonomously
- **Non-Destructive:** Original files remain in Inbox
- **Error Handling:** Individual file failures don't stop the watcher
- **Audit Trail:** All actions logged with timestamps
- **Graceful Degradation:** Continues running even if individual operations fail

## Integration

### Upstream Dependencies
- None (entry point skill)

### Downstream Integrations
- **Reasoning Workflow Skill:** Processes files in Needs_Action
- **Human Approval Skill:** Scans files for sensitive content
- **Scheduler Skill:** Coordinates periodic execution
- **Dashboard:** Provides real-time status updates

### Coordination
- Works independently but coordinates with Silver Scheduler
- Can run standalone or as part of orchestrated workflow
- Triggers downstream processing by populating Needs_Action folder

---

**Skill Type:** Autonomous Background Process
**Status:** Active (Bronze & Silver Tier)
**Execution Mode:** Continuous Loop
**Performance:** ~1 second per file, minimal CPU usage
