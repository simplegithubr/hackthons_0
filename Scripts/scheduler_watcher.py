#!/usr/bin/env python3
"""
Scheduler Watcher for AI Employee System
Runs every 2 minutes to scan Needs_Action and update dashboard.
"""

import os
import time
import schedule
from datetime import datetime
from pathlib import Path


class SchedulerWatcher:
    """Periodic scanner for Needs_Action directory."""

    def __init__(self, vault_path):
        """Initialize scheduler watcher with vault path."""
        self.vault_path = Path(vault_path)
        self.needs_action_path = self.vault_path / "Needs_Action"
        self.inbox_path = self.vault_path / "Inbox"
        self.done_path = self.vault_path / "Done"
        self.logs_path = self.vault_path / "Logs"

        # Ensure directories exist
        self.needs_action_path.mkdir(parents=True, exist_ok=True)
        self.inbox_path.mkdir(parents=True, exist_ok=True)
        self.done_path.mkdir(parents=True, exist_ok=True)
        self.logs_path.mkdir(parents=True, exist_ok=True)

        # Initialize log file
        self.log_file = self.logs_path / f"scheduler_{datetime.now().strftime('%Y%m%d')}.log"
        self.log("Scheduler watcher initialized")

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

    def count_files(self, directory):
        """Count non-metadata files in a directory."""
        try:
            return len([f for f in directory.iterdir()
                       if f.is_file() and not f.name.endswith('.meta.md') and not f.name.startswith('.')])
        except Exception as e:
            self.log(f"Error counting files in {directory}: {e}")
            return 0

    def scan_needs_action(self):
        """Scan Needs_Action and log status summary."""
        try:
            self.log("=== Scheduled scan started ===")

            # Count files in each directory
            inbox_count = self.count_files(self.inbox_path)
            needs_action_count = self.count_files(self.needs_action_path)
            done_count = self.count_files(self.done_path)

            # Log status summary
            self.log(f"Status Summary:")
            self.log(f"  - Inbox: {inbox_count} files")
            self.log(f"  - Needs_Action: {needs_action_count} files")
            self.log(f"  - Done: {done_count} files")

            # List files in Needs_Action
            if needs_action_count > 0:
                self.log("Files in Needs_Action:")
                for item in self.needs_action_path.iterdir():
                    if item.is_file() and not item.name.endswith('.meta.md') and not item.name.startswith('.'):
                        self.log(f"  - {item.name}")
            else:
                self.log("Needs_Action is empty")

            # Update dashboard
            self.update_dashboard(inbox_count, needs_action_count, done_count)

            self.log("=== Scheduled scan completed ===")

        except Exception as e:
            self.log(f"Error during scheduled scan: {e}")

    def update_dashboard(self, inbox_count, needs_action_count, done_count):
        """Update Dashboard.md with current system status."""
        try:
            dashboard_path = self.vault_path / "Dashboard.md"
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

            status_block = f"""

---

## System Status (Scheduler Update)
- **Inbox Files:** {inbox_count}
- **Pending Tasks:** {needs_action_count}
- **Completed Tasks:** {done_count}
- **Last Updated:** {timestamp}
"""

            # Append to dashboard
            with open(dashboard_path, 'a', encoding='utf-8') as f:
                f.write(status_block)

            self.log(f"Dashboard updated successfully")
            return True

        except Exception as e:
            self.log(f"Error updating dashboard: {e}")
            return False

    def run(self):
        """Run scheduler continuously."""
        self.log("Starting scheduler (runs every 2 minutes)")
        self.log("Press Ctrl+C to stop")

        # Schedule the job to run every 2 minutes
        schedule.every(2).minutes.do(self.scan_needs_action)

        # Run immediately on start
        self.scan_needs_action()

        try:
            while True:
                schedule.run_pending()
                time.sleep(1)

        except KeyboardInterrupt:
            self.log("Scheduler stopped by user")
        except Exception as e:
            self.log(f"Fatal error in scheduler: {e}")
            raise


def main():
    """Main entry point."""
    # Get vault path (assumes script is in Scripts/ subdirectory)
    script_dir = Path(__file__).parent
    vault_path = script_dir.parent

    print(f"AI Employee Scheduler Watcher")
    print(f"Vault: {vault_path}")
    print(f"Monitoring: {vault_path / 'Needs_Action'}")
    print("-" * 50)

    watcher = SchedulerWatcher(vault_path)
    watcher.run()


if __name__ == "__main__":
    main()
