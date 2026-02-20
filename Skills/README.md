# AI Employee Agent Skills - Complete Index

## Overview
This directory contains professional documentation for all Agent Skills in the AI Employee Vault system. Each skill represents a specific capability or workflow component that contributes to the autonomous operation of the AI Employee.

---

## Silver Tier Agent Skills (7 Total)

### 1. Filesystem Watcher
**File:** `filesystem_watcher.md`
**Type:** Autonomous Background Process
**Status:** Active (Bronze & Silver Tier)

Primary entry point for file-based tasks. Continuously monitors Inbox directory and automatically processes new files into the workflow.

**Key Features:**
- 5-second polling interval
- Automatic file transfer to Needs_Action
- Metadata generation
- Basic plan creation
- Dashboard updates

---

### 2. Reasoning Workflow
**File:** `reasoning_workflow.md`
**Type:** Intelligent Analysis Engine
**Status:** Active (Silver Tier)

Provides AI-powered analysis of files with intelligent reasoning, priority assessment, and recommended actions.

**Key Features:**
- File type classification
- Content analysis
- Priority assignment (High/Normal/Low)
- Intelligent plan generation
- Keyword detection (TODO, FIXME, urgent)

---

### 3. Human Approval Workflow
**File:** `human_approval_workflow.md`
**Type:** Security & Safety Enforcement
**Status:** Active (Silver Tier)

Critical security skill that detects sensitive content and enforces mandatory human review for flagged files.

**Key Features:**
- Sensitive keyword detection
- Filename and content scanning
- File type analysis (.key, .pem, etc.)
- Automatic routing to Needs_Approval
- Approval notice generation

---

### 4. Gmail Watcher
**File:** `gmail_watcher.md`
**Type:** External Integration (Email)
**Status:** Ready (Silver Tier) - Requires OAuth Configuration

Monitors Gmail inbox and converts emails into actionable tasks within the AI Employee system.

**Key Features:**
- Gmail API integration
- OAuth 2.0 authentication
- Email-to-task conversion
- Attachment handling
- Automatic email marking

**Setup Required:** Gmail API credentials and OAuth flow completion

---

### 5. LinkedIn Poster
**File:** `linkedin_poster.md`
**Type:** External Integration (Social Media)
**Status:** Ready (Silver Tier) - Requires API Configuration

Generates and posts business updates to LinkedIn for sales lead generation and brand awareness.

**Key Features:**
- Automatic post generation
- Multiple post templates
- Rate limiting (anti-spam)
- Dry run mode
- Custom post support

**Setup Required:** LinkedIn Developer App and OAuth access token

---

### 6. Silver Scheduler (Master Orchestrator)
**File:** `silver_scheduler.md`
**Type:** Master Orchestrator
**Status:** Active (Silver Tier)

Coordinates all AI Employee components into a unified, automated system with complete processing cycles.

**Key Features:**
- 4-phase processing cycle
- Component coordination
- 2-minute intervals (configurable)
- Error handling and graceful degradation
- Master logging

**Recommended:** This is the primary way to run the Silver Tier system

---

### 7. Scheduler Watcher (Periodic Monitor)
**File:** `scheduler_watcher.md`
**Type:** System Monitor
**Status:** Active (Bronze & Silver Tier)

Provides periodic system monitoring and dashboard updates independent of file processing.

**Key Features:**
- Directory scanning
- File counting
- Dashboard updates
- Status logging
- 2-minute intervals

**Note:** Functionality included in Silver Scheduler; can run independently if needed

---

## Skill Categories

### Entry Point Skills
- **Filesystem Watcher:** File-based task intake
- **Gmail Watcher:** Email-based task intake

### Processing Skills
- **Reasoning Workflow:** Intelligent analysis and planning
- **Human Approval Workflow:** Security and safety enforcement

### Output Skills
- **LinkedIn Poster:** Social media posting and lead generation

### Orchestration Skills
- **Silver Scheduler:** Master coordinator (recommended)
- **Scheduler Watcher:** Independent monitoring

---

## Execution Modes

### Mode 1: Orchestrated (Recommended)
```bash
cd Scripts
python silver_scheduler.py
```
Runs complete Silver Tier system with all components coordinated.

### Mode 2: Manual Components
```bash
# Terminal 1
python filesystem_watcher.py

# Terminal 2
python reasoning_workflow.py

# Terminal 3
python human_approval_workflow.py

# Terminal 4
python scheduler_watcher.py
```
Run each component independently for debugging or testing.

### Mode 3: On-Demand
```bash
# Run specific skills as needed
python reasoning_workflow.py
python human_approval_workflow.py
python linkedin_poster.py "Custom post text"
```

---

## Skill Dependencies

### No Dependencies (Entry Points)
- Filesystem Watcher
- Gmail Watcher (external: Gmail API)

### Depends on Entry Points
- Reasoning Workflow (reads from Needs_Action)
- Human Approval Workflow (reads from Needs_Action)

### Orchestration Layer
- Silver Scheduler (coordinates all skills)
- Scheduler Watcher (independent monitoring)

### Optional/External
- LinkedIn Poster (reads from Needs_Action, posts to LinkedIn)

---

## Configuration Requirements

### No Configuration Required
- Filesystem Watcher
- Reasoning Workflow
- Human Approval Workflow
- Scheduler Watcher
- Silver Scheduler

### Configuration Required
- **Gmail Watcher:** credentials.json, token.json (OAuth)
- **LinkedIn Poster:** .env with LINKEDIN_ACCESS_TOKEN and LINKEDIN_PERSON_URN

---

## Safety & Approval Matrix

| Skill | Requires Approval | Safety Level | Destructive |
|-------|------------------|--------------|-------------|
| Filesystem Watcher | No | Safe | No (copies files) |
| Reasoning Workflow | No | Safe | No (read-only) |
| Human Approval Workflow | **Enforces Approval** | Critical | No |
| Gmail Watcher | No | Safe | No (read-only) |
| LinkedIn Poster | Recommended | Medium | No (but public) |
| Silver Scheduler | No | Safe | No (orchestration) |
| Scheduler Watcher | No | Safe | No (monitoring) |

---

## Performance Characteristics

| Skill | Processing Time | Resource Usage | Scalability |
|-------|----------------|----------------|-------------|
| Filesystem Watcher | ~1s per file | Minimal | Excellent |
| Reasoning Workflow | ~0.5s per file | Low | Excellent |
| Human Approval Workflow | ~0.3s per file | Low | Excellent |
| Gmail Watcher | ~2-5s per check | Low | Good |
| LinkedIn Poster | ~2-3s per post | Low | Rate-limited |
| Silver Scheduler | 2-5s per cycle | Medium | Good |
| Scheduler Watcher | <1s per scan | Minimal | Excellent |

---

## Workflow Integration

```
┌─────────────────────────────────────────────────────────────┐
│                    SILVER SCHEDULER                          │
│                  (Master Orchestrator)                       │
└────────────┬────────────────────────────────────────────────┘
             │
             ├─→ Phase 1: Filesystem Watcher
             │   └─→ Inbox → Needs_Action (with metadata & plans)
             │
             ├─→ Phase 2: Reasoning Workflow
             │   └─→ Analyze files → Generate intelligent plans
             │
             ├─→ Phase 3: Human Approval Workflow
             │   └─→ Scan for sensitive content → Route to Needs_Approval
             │
             └─→ Phase 4: Dashboard Update
                 └─→ Update system status

External Integrations (Optional):
├─→ Gmail Watcher → Email tasks → Needs_Action
└─→ LinkedIn Poster → Business updates → LinkedIn
```

---

## Silver Tier Compliance

✅ **All AI functionality implemented as Agent Skills**

Each Python script now has corresponding professional Agent Skill documentation that includes:
- Purpose and trigger conditions
- Input/output specifications
- Detailed processing logic
- External dependencies
- Safety and human oversight protocols
- Integration points with other skills

This satisfies the Silver Tier requirement: "All AI functionality must be implemented as Agent Skills."

---

## Quick Reference

### Start the System
```bash
cd E:\hackthon_0\AI_Employee_Vault\Scripts
python silver_scheduler.py
```

### Test Individual Skills
```bash
python filesystem_watcher.py    # Monitor Inbox
python reasoning_workflow.py    # Analyze files
python human_approval_workflow.py  # Scan for sensitive content
python gmail_watcher.py         # Check emails (needs OAuth)
python linkedin_poster.py       # Post to LinkedIn (needs token)
```

### View Logs
```bash
cd ../Logs
ls -la
```

### Check Status
Open `Dashboard.md` in Obsidian or any markdown viewer.

---

**Documentation Version:** 1.0
**Last Updated:** 2026-02-20
**System Tier:** Silver (Complete)
**Total Skills:** 7 documented
