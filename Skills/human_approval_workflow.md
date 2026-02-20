# Skill Name: Human Approval Workflow

## Purpose
Provides critical security and safety oversight by automatically detecting sensitive content and routing files for mandatory human review. This skill prevents unauthorized processing of confidential information, credentials, and sensitive data.

## Trigger
**Automatic Trigger:**
- Called by Silver Scheduler every 2 minutes
- Runs as part of the complete processing cycle

**Manual Trigger:**
```bash
cd Scripts
python human_approval_workflow.py
```

## Inputs
- **Source Directory:** `Needs_Action/` folder
- **File Types:** All file types (text and binary)
- **Exclusions:** Metadata files (`.meta.md`) and hidden files
- **Configuration:** Sensitive keywords list (customizable)

## Processing Logic

### Step 1: File Discovery
- Scans all files in Needs_Action directory
- Filters out metadata and hidden files
- Queues files for sensitivity scanning

### Step 2: Filename Scanning
- Converts filename to lowercase
- Checks against sensitive keywords list:
  - password, secret, confidential, private
  - api_key, token, credential, auth
  - sensitive, restricted, classified
- Flags file if keyword match found

### Step 3: Content Scanning
- Attempts to read file as text (first 5000 characters)
- Converts content to lowercase
- Scans for sensitive keywords in content
- Flags file if keyword match found

### Step 4: File Type Analysis
- For binary files (UnicodeDecodeError), checks file extension
- Flags known sensitive file types:
  - .key (private keys)
  - .pem (certificates)
  - .p12, .pfx (certificate bundles)

### Step 5: Routing Decision
- **If Sensitive:** Move to Needs_Approval folder
- **If Clean:** Remain in Needs_Action for normal processing

### Step 6: Approval Notice Generation
- Creates `[filename].APPROVAL_REQUIRED.md` notice
- Documents flagging reason and timestamp
- Provides human review instructions
- Explains approval/rejection workflow

### Step 7: Metadata Transfer
- Moves associated `.meta.md` file to Needs_Approval
- Maintains file relationship integrity

## Outputs

### Primary Outputs
1. **Flagged File:** Moved to `Needs_Approval/[filename]`
2. **Approval Notice:** `Needs_Approval/[filename].APPROVAL_REQUIRED.md`
3. **Metadata:** `Needs_Approval/[filename].meta.md` (if exists)
4. **Log Entry:** Detailed scan results in `Logs/approval_workflow_YYYYMMDD.log`

### Approval Notice Structure
```markdown
# HUMAN APPROVAL REQUIRED
## File Information (filename, timestamp, reason)
## Action Required (review steps)
## Sensitivity Detection (detection method)
```

### Scan Results
- Files scanned count
- Files flagged count
- Specific reasons for each flag
- OK/FLAGGED status per file

## External Dependencies
- **Python Libraries:** `pathlib`, `shutil`, `datetime`, `os`
- **File System Access:** Read/write access to Needs_Action and Needs_Approval
- **Configuration:** `mcp_config.json` for custom keyword lists (optional)
- **No API Keys Required**

## Safety & Human Oversight
- **MANDATORY APPROVAL:** This is the human-in-the-loop enforcement mechanism
- **Zero False Negatives Priority:** Designed to over-flag rather than miss sensitive content
- **Non-Reversible:** Once flagged, requires explicit human action to proceed
- **Audit Trail:** All flagging decisions logged with reasons
- **Transparent:** Clear documentation of why files were flagged

### Human Review Process
1. Human receives notification (file in Needs_Approval)
2. Reads APPROVAL_REQUIRED.md notice
3. Reviews file content
4. Makes decision:
   - **Approve:** Move file back to Needs_Action
   - **Reject:** Move to appropriate location or delete
5. Documents decision in logs

## Integration

### Upstream Dependencies
- **Filesystem Watcher Skill:** Populates Needs_Action with files
- **Silver Scheduler Skill:** Triggers periodic execution

### Downstream Integrations
- **Human Operators:** Primary integration point for manual review
- **Dashboard:** Flagged files appear in pending tasks
- **Audit System:** All flagging decisions logged

### Coordination
- Runs after Reasoning Workflow in the processing cycle
- Works in parallel with Reasoning Workflow (both analyze same files)
- Blocks automatic processing of sensitive files
- Creates separate approval queue for human oversight

### Workflow Integration
```
Needs_Action/
    ↓ (scanned)
    ├─→ Clean Files (remain in Needs_Action)
    └─→ Sensitive Files → Needs_Approval/ (human review required)
```

---

**Skill Type:** Security & Safety Enforcement
**Status:** Active (Silver Tier)
**Execution Mode:** On-Demand / Scheduled
**Performance:** ~0.3 seconds per file
**Critical:** This skill provides mandatory human oversight for sensitive operations
