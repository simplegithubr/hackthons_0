# Skill Name: Gmail Watcher

## Purpose
Monitors Gmail inbox for new emails and automatically converts them into actionable tasks within the AI Employee system. This skill enables email-based task intake, allowing the AI Employee to respond to email requests and notifications.

## Trigger
**Automatic Trigger:**
- Can be called by Silver Scheduler (when configured)
- Checks Gmail inbox at configurable intervals (default: 5 minutes)

**Manual Trigger:**
```bash
cd Scripts
python gmail_watcher.py
```

## Inputs
- **Email Source:** Gmail inbox via Gmail API
- **Authentication:** OAuth 2.0 credentials (credentials.json, token.json)
- **Filter Criteria:** Unread emails, specific labels, or all new emails
- **Configuration:** Check interval, filter rules

## Processing Logic

### Step 1: Authentication
- Loads OAuth 2.0 credentials from credentials.json
- Checks for existing token.json (saved authentication)
- If no valid token, initiates OAuth flow:
  - Opens browser for user consent
  - Saves token for future use
- Establishes connection to Gmail API

### Step 2: Email Retrieval
- Queries Gmail API for new/unread emails
- Retrieves email metadata: sender, subject, date, labels
- Fetches email body (plain text and HTML)
- Identifies attachments (if any)

### Step 3: Email Analysis
- Extracts key information:
  - Sender email and name
  - Subject line
  - Email body content
  - Timestamp
  - Priority indicators (urgent, important)

### Step 4: Task Creation
- Generates task file in Needs_Action folder
- Filename format: `email_[sender]_[timestamp].txt`
- Content includes:
  - From: sender information
  - Subject: email subject
  - Date: received timestamp
  - Body: email content
  - Attachments: list of attachment names

### Step 5: Metadata Generation
- Creates `.meta.md` file for the email task
- Records email-specific metadata
- Links to original email (Gmail message ID)

### Step 6: Email Marking
- Marks processed email as read (optional)
- Applies label "AI_Employee_Processed" (optional)
- Maintains reference to original email

## Outputs

### Primary Outputs
1. **Task File:** `Needs_Action/email_[sender]_[timestamp].txt`
2. **Metadata:** `Needs_Action/email_[sender]_[timestamp].txt.meta.md`
3. **Log Entry:** Email processing record in `Logs/gmail_watcher_YYYYMMDD.log`

### Task File Format
```
From: sender@example.com (Sender Name)
Subject: Email subject line
Date: 2026-02-20 14:30:00
Priority: Normal

Body:
[Email content here]

Attachments:
- document.pdf
- image.png

---
Original Email ID: 18d4f2a3b5c6d7e8
```

## External Dependencies

### Required
- **Gmail API:** Google Cloud project with Gmail API enabled
- **OAuth 2.0 Credentials:** credentials.json from Google Cloud Console
- **Python Libraries:**
  - google-auth-oauthlib
  - google-auth-httplib2
  - google-api-python-client

### Configuration Files
- **credentials.json:** OAuth client credentials (in vault root or Scripts/)
- **token.json:** Saved authentication token (auto-generated)
- **.env:** Optional environment variables for configuration

### Setup Requirements
1. Create Google Cloud project
2. Enable Gmail API
3. Create OAuth 2.0 credentials (Desktop app)
4. Download credentials.json
5. Run script once to complete OAuth flow
6. token.json saved for future use

## Safety & Human Oversight

### Current Status: DRY RUN MODE
- **API Not Configured:** Runs in placeholder mode without credentials
- **No Actual Email Access:** Logs "API not yet configured" message
- **Safe Testing:** Can be tested without Gmail access

### When Configured
- **Read-Only Access:** Only reads emails, never sends or deletes
- **No Approval Required:** Email intake is considered safe
- **Audit Trail:** All email processing logged
- **Privacy:** Email content stored locally in vault
- **Reversible:** Original emails remain in Gmail

### Security Considerations
- OAuth tokens stored securely in token.json
- Credentials should be in .gitignore
- Email content may contain sensitive information
- Downstream Human Approval Skill will scan email tasks

## Integration

### Upstream Dependencies
- **Gmail API:** External email service
- **OAuth 2.0:** Google authentication system

### Downstream Integrations
- **Filesystem Watcher Skill:** May detect email tasks in Needs_Action
- **Reasoning Workflow Skill:** Analyzes email tasks
- **Human Approval Skill:** Scans email content for sensitive information
- **Silver Scheduler Skill:** Can coordinate periodic email checks

### Coordination
- Creates tasks in Needs_Action (same as Filesystem Watcher)
- Email tasks flow through standard processing pipeline
- Integrates seamlessly with existing workflow

### Workflow Integration
```
Gmail Inbox
    ↓ (Gmail API)
Gmail Watcher Skill
    ↓ (creates task)
Needs_Action/email_*.txt
    ↓ (standard workflow)
Reasoning → Approval → Processing → Done
```

---

**Skill Type:** External Integration (Email)
**Status:** Ready (Silver Tier) - Requires OAuth Configuration
**Execution Mode:** Periodic / On-Demand
**Performance:** ~2-5 seconds per email check
**Setup Required:** Gmail API credentials and OAuth flow completion
