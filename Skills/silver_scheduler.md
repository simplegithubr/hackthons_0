# Skill Name: Silver Scheduler (Master Orchestrator)

## Purpose
Serves as the master orchestrator that coordinates all AI Employee components into a unified, automated system. This skill runs complete processing cycles that integrate filesystem monitoring, intelligent reasoning, human approval scanning, and dashboard updates into a seamless workflow.

## Trigger
**Automatic Trigger:**
- Runs continuously with configurable cycle interval (default: 2 minutes)
- Executes complete processing cycle on schedule

**Manual Trigger:**
```bash
cd Scripts
python silver_scheduler.py
```

## Inputs
- **Vault Path:** Root directory of AI Employee system
- **Cycle Interval:** Time between complete processing cycles (default: 2 minutes)
- **Component Configuration:** Settings for each coordinated skill

## Processing Logic

### Step 1: Initialization
- Initializes all component skills:
  - Filesystem Watcher
  - Reasoning Workflow
  - Human Approval Workflow
- Sets up logging infrastructure
- Configures scheduling system

### Step 2: Complete Processing Cycle
Runs 4 coordinated steps in sequence:

#### Phase 1: Filesystem Scan
- Calls Filesystem Watcher's scan_inbox() method
- Detects new files in Inbox
- Copies files to Needs_Action
- Generates metadata and basic plans

#### Phase 2: Reasoning Workflow
- Calls Reasoning Workflow's process_needs_action() method
- Analyzes all files in Needs_Action
- Generates intelligent processing plans
- Assigns priorities and recommendations

#### Phase 3: Approval Scan
- Calls Human Approval Workflow's scan_needs_action() method
- Scans for sensitive content
- Routes flagged files to Needs_Approval
- Creates approval notices

#### Phase 4: Dashboard Update
- Calls Filesystem Watcher's update_dashboard() method
- Updates Dashboard.md with current statistics
- Records timestamp and file counts

### Step 3: Scheduling
- Uses Python schedule library
- Runs complete cycle every N minutes
- Executes immediately on startup
- Continues indefinitely until stopped

### Step 4: Error Handling
- Catches errors in individual components
- Logs failures without stopping scheduler
- Continues to next cycle even if one fails
- Provides graceful degradation

## Outputs

### Primary Outputs
1. **Coordinated Execution:** All skills run in proper sequence
2. **Master Log:** `Logs/silver_scheduler_YYYYMMDD.log`
3. **Component Logs:** Each skill generates its own log
4. **System State:** Updated vault with processed files

### Log Structure
```
[timestamp] Silver Scheduler initialized
[timestamp] STARTING COMPLETE PROCESSING CYCLE
[timestamp] === Running filesystem scan ===
[timestamp] Filesystem scan completed
[timestamp] === Running reasoning workflow ===
[timestamp] Reasoning workflow completed
[timestamp] === Running approval scan ===
[timestamp] Approval scan completed
[timestamp] === Updating dashboard ===
[timestamp] Dashboard update completed
[timestamp] PROCESSING CYCLE COMPLETED
```

### Cycle Performance
- Complete cycle: 2-5 seconds (depending on file count)
- Runs every 2 minutes by default
- Minimal CPU usage between cycles
- Scales with number of files

## External Dependencies
- **Python Libraries:**
  - schedule (periodic task execution)
  - pathlib, datetime, time, os
- **Component Skills:**
  - Filesystem Watcher Skill
  - Reasoning Workflow Skill
  - Human Approval Workflow Skill
- **File System Access:** Full read/write access to vault
- **No API Keys Required**

## Safety & Human Oversight
- **No Approval Required:** Orchestration is non-destructive
- **Component Safety:** Inherits safety features from all coordinated skills
- **Graceful Failure:** Individual component failures don't crash scheduler
- **Audit Trail:** Master log plus component logs provide complete audit
- **Stoppable:** Can be interrupted with Ctrl+C at any time
- **Transparent:** All actions logged in real-time

### Human Control Points
- Start/stop scheduler manually
- Adjust cycle interval
- Monitor logs for issues
- Review Needs_Approval folder for flagged files

## Integration

### Upstream Dependencies
- None (top-level orchestrator)

### Downstream Integrations
- **Filesystem Watcher Skill:** Coordinates file detection
- **Reasoning Workflow Skill:** Coordinates intelligent analysis
- **Human Approval Skill:** Coordinates security scanning
- **Dashboard:** Coordinates status updates

### Coordination Strategy
```
Silver Scheduler (Master)
    ├─→ Filesystem Watcher (detect & copy files)
    ├─→ Reasoning Workflow (analyze & plan)
    ├─→ Human Approval (scan & flag)
    └─→ Dashboard Update (status reporting)
```

### Workflow Integration
This skill implements the complete Silver Tier workflow:
```
Every 2 minutes:
1. Scan Inbox → Copy to Needs_Action
2. Analyze files → Generate intelligent plans
3. Scan for sensitive content → Flag for approval
4. Update Dashboard → Record system state
```

### Alternative Execution Modes
- **Orchestrated Mode:** Run silver_scheduler.py (recommended)
- **Manual Mode:** Run each component script individually
- **Hybrid Mode:** Run some components manually, others via scheduler

## Performance Metrics
- **Cycle Time:** 2-5 seconds per complete cycle
- **Interval:** 2 minutes between cycles (configurable)
- **Throughput:** Can process 10-20 files per cycle
- **Resource Usage:** <50MB memory, <5% CPU during processing
- **Uptime:** Runs continuously until manually stopped

---

**Skill Type:** Master Orchestrator
**Status:** Active (Silver Tier)
**Execution Mode:** Continuous Scheduled Loop
**Critical:** This is the recommended way to run the Silver Tier system
**Replaces:** Running individual scripts manually
