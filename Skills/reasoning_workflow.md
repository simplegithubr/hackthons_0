# Skill Name: Reasoning Workflow

## Purpose
Provides intelligent AI-powered analysis of files in Needs_Action folder. This skill examines file characteristics, content, and context to generate sophisticated processing plans with reasoning, priority assessment, and recommended actions.

## Trigger
**Automatic Trigger:**
- Called by Silver Scheduler every 2 minutes
- Runs as part of the complete processing cycle

**Manual Trigger:**
```bash
cd Scripts
python reasoning_workflow.py
```

## Inputs
- **Source Directory:** `Needs_Action/` folder
- **File Types:** All file types (analyzes both text and binary files)
- **Exclusions:** Metadata files (`.meta.md`) and hidden files

## Processing Logic

### Step 1: File Discovery
- Scans all files in Needs_Action directory
- Filters out metadata and hidden files
- Queues files for analysis

### Step 2: File Analysis
- Reads file statistics (size, extension, timestamps)
- Attempts to read content (first 1000 characters for text files)
- Classifies file type:
  - Text Document (.txt, .md, .log)
  - Source Code (.py, .js, .java, .cpp, .html, .css)
  - Data File (.json, .xml, .yaml, .csv)
  - Document (.pdf, .doc, .docx)
  - Image (.jpg, .png, .gif, .bmp)
  - Empty File (0 bytes)

### Step 3: Intelligent Reasoning
- Applies AI reasoning based on file characteristics
- Analyzes file type and size patterns
- Scans content for keywords (TODO, FIXME, urgent, ASAP)
- Determines file purpose and context

### Step 4: Priority Assessment
- Assigns priority level: High, Normal, or Low
- High priority triggers:
  - Source code files
  - Files with TODO/FIXME markers
  - Content containing "urgent" or "ASAP"
- Low priority triggers:
  - Empty files
  - Placeholder files

### Step 5: Action Recommendation
- Generates specific recommended actions based on analysis
- Provides step-by-step processing guidance
- Identifies dependencies and prerequisites

### Step 6: Plan Generation
- Creates `REASONING_PLAN_[filename].md` in Plans folder
- Includes file analysis, AI reasoning, recommended actions
- Provides 4-phase processing workflow
- Documents content preview and metadata

## Outputs

### Primary Outputs
1. **Intelligent Plan:** `Plans/REASONING_PLAN_[filename].md`
2. **Log Entry:** Timestamped analysis record in `Logs/reasoning_YYYYMMDD.log`

### Plan Structure
```markdown
# Intelligent Processing Plan: [filename]
## File Analysis (type, size, extension, priority)
## Content Preview (first 300 characters)
## AI Reasoning (bullet points of analysis)
## Recommended Actions (numbered list)
## Processing Workflow (4 phases)
## Notes
```

### Example Reasoning Outputs
- **Empty File:** "Likely placeholder or incomplete upload" → Flag for human review
- **Source Code:** "May require code review or integration" → Analyze structure, check dependencies
- **Text with TODO:** "Action items present" → Extract and prioritize tasks
- **Urgent Content:** "Urgent keywords detected" → Escalate priority to High

## External Dependencies
- **Python Libraries:** `pathlib`, `datetime`, `os`
- **File System Access:** Read access to Needs_Action, write access to Plans and Logs
- **No API Keys Required**
- **No External AI API:** Uses rule-based intelligent analysis

## Safety & Human Oversight
- **No Approval Required:** Analysis is read-only and non-destructive
- **Non-Invasive:** Only reads files, never modifies them
- **Transparent:** All reasoning documented in plan files
- **Audit Trail:** Complete logging of all analysis activities
- **Human Review:** Plans are recommendations, not automatic actions

## Integration

### Upstream Dependencies
- **Filesystem Watcher Skill:** Populates Needs_Action with files to analyze
- **Silver Scheduler Skill:** Triggers periodic execution

### Downstream Integrations
- **Human Approval Skill:** May flag files for review based on analysis
- **Dashboard:** Analysis results inform system status
- **Human Operators:** Plans guide manual processing decisions

### Coordination
- Runs after Filesystem Watcher in the processing cycle
- Complements basic plans with intelligent analysis
- Works in parallel with Human Approval Skill
- Both skills analyze the same files from different perspectives

---

**Skill Type:** Intelligent Analysis Engine
**Status:** Active (Silver Tier)
**Execution Mode:** On-Demand / Scheduled
**Performance:** ~0.5 seconds per file, lightweight processing
