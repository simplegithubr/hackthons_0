#!/usr/bin/env python3
"""
Human Approval Workflow for AI Employee System
Detects sensitive content and routes tasks for human review.
"""

import os
import shutil
from datetime import datetime
from pathlib import Path


class HumanApprovalWorkflow:
    """Manages human approval workflow for sensitive tasks."""

    def __init__(self, vault_path, config=None):
        """Initialize human approval workflow."""
        self.vault_path = Path(vault_path)
        self.needs_action_path = self.vault_path / "Needs_Action"
        self.needs_approval_path = self.vault_path / "Needs_Approval"
        self.logs_path = self.vault_path / "Logs"

        # Ensure directories exist
        self.needs_action_path.mkdir(parents=True, exist_ok=True)
        self.needs_approval_path.mkdir(parents=True, exist_ok=True)
        self.logs_path.mkdir(parents=True, exist_ok=True)

        # Initialize log file
        self.log_file = self.logs_path / f"approval_workflow_{datetime.now().strftime('%Y%m%d')}.log"

        # Sensitive keywords (can be loaded from config)
        self.sensitive_keywords = config.get('sensitive_keywords', [
            'password', 'secret', 'confidential', 'private',
            'api_key', 'token', 'credential', 'auth',
            'sensitive', 'restricted', 'classified'
        ]) if config else [
            'password', 'secret', 'confidential', 'private',
            'api_key', 'token', 'credential', 'auth',
            'sensitive', 'restricted', 'classified'
        ]

        self.log("Human approval workflow initialized")

    def log(self, message):
        """Write log entry with timestamp."""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        log_entry = f"[{timestamp}] {message}\n"

        try:
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(log_entry)
            print(log_entry.strip())
        except Exception as e:
            print(f"Error writing to log: {e}")

    def is_sensitive(self, file_path):
        """Check if file contains sensitive content."""
        try:
            # Check filename first
            filename_lower = file_path.name.lower()
            for keyword in self.sensitive_keywords:
                if keyword in filename_lower:
                    self.log(f"Sensitive keyword '{keyword}' found in filename: {file_path.name}")
                    return True, f"Filename contains sensitive keyword: {keyword}"

            # Check file content
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read(5000).lower()  # Read first 5000 chars

                for keyword in self.sensitive_keywords:
                    if keyword in content:
                        self.log(f"Sensitive keyword '{keyword}' found in content: {file_path.name}")
                        return True, f"Content contains sensitive keyword: {keyword}"

            except UnicodeDecodeError:
                # Binary file - check if it's a known sensitive type
                if file_path.suffix.lower() in ['.key', '.pem', '.p12', '.pfx']:
                    self.log(f"Sensitive file type detected: {file_path.name}")
                    return True, f"Sensitive file type: {file_path.suffix}"

            return False, None

        except Exception as e:
            self.log(f"Error checking sensitivity for {file_path.name}: {e}")
            return False, None

    def move_to_approval(self, file_path, reason):
        """Move file to Needs_Approval folder."""
        try:
            destination = self.needs_approval_path / file_path.name

            # Move the file
            shutil.move(str(file_path), str(destination))
            self.log(f"Moved to Needs_Approval: {file_path.name}")

            # Move metadata if exists
            meta_file = file_path.with_suffix(file_path.suffix + '.meta.md')
            if meta_file.exists():
                meta_destination = self.needs_approval_path / meta_file.name
                shutil.move(str(meta_file), str(meta_destination))
                self.log(f"Moved metadata: {meta_file.name}")

            # Create approval notice
            self.create_approval_notice(destination, reason)

            return True

        except Exception as e:
            self.log(f"Error moving {file_path.name} to approval: {e}")
            return False

    def create_approval_notice(self, file_path, reason):
        """Create approval notice file."""
        try:
            notice_file = file_path.with_suffix(file_path.suffix + '.APPROVAL_REQUIRED.md')
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

            notice_content = f"""# HUMAN APPROVAL REQUIRED

## File Information
- **Filename:** {file_path.name}
- **Flagged:** {timestamp}
- **Reason:** {reason}

## Action Required
This file has been flagged for human review due to potentially sensitive content.

### Review Steps:
1. Open and review the file content
2. Verify if the content is actually sensitive
3. If approved:
   - Move file to Needs_Action/ for processing
   - Delete this notice file
4. If rejected:
   - Move file to appropriate location or delete
   - Document reason in logs

## Sensitivity Detection
The automated system detected potential sensitive content based on:
- Keyword matching
- File type analysis
- Content scanning

**Note:** This is an automated detection. Human judgment is required for final decision.

---
*Generated by AI Employee Human Approval Workflow*
"""

            with open(notice_file, 'w', encoding='utf-8') as f:
                f.write(notice_content)

            self.log(f"Created approval notice: {notice_file.name}")
            return True

        except Exception as e:
            self.log(f"Error creating approval notice: {e}")
            return False

    def scan_needs_action(self):
        """Scan Needs_Action for sensitive files."""
        try:
            self.log("=== Starting sensitivity scan ===")

            files_scanned = 0
            files_flagged = 0

            for item in self.needs_action_path.iterdir():
                # Skip metadata and hidden files
                if item.is_file() and not item.name.endswith('.meta.md') and not item.name.startswith('.'):
                    files_scanned += 1
                    self.log(f"Scanning: {item.name}")

                    is_sensitive, reason = self.is_sensitive(item)

                    if is_sensitive:
                        self.log(f"FLAGGED: {item.name} - {reason}")
                        self.move_to_approval(item, reason)
                        files_flagged += 1
                    else:
                        self.log(f"OK: {item.name}")

            self.log(f"=== Sensitivity scan completed: {files_scanned} scanned, {files_flagged} flagged ===")

        except Exception as e:
            self.log(f"Error during sensitivity scan: {e}")


def main():
    """Main entry point."""
    script_dir = Path(__file__).parent
    vault_path = script_dir.parent

    print("AI Employee Human Approval Workflow")
    print(f"Vault: {vault_path}")
    print("-" * 50)

    workflow = HumanApprovalWorkflow(vault_path)
    workflow.scan_needs_action()


if __name__ == "__main__":
    main()
