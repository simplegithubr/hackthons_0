#!/usr/bin/env python3
"""
Silver Scheduler - Master Orchestrator for AI Employee System
Coordinates all watchers: filesystem, reasoning, scheduler, gmail, linkedin
"""

import os
import time
import schedule
from datetime import datetime
from pathlib import Path
from filesystem_watcher import FilesystemWatcher
from reasoning_workflow import ReasoningWorkflow
from human_approval_workflow import HumanApprovalWorkflow


class SilverScheduler:
    """Master scheduler coordinating all AI Employee components."""

    def __init__(self, vault_path):
        """Initialize silver scheduler with vault path."""
        self.vault_path = Path(vault_path)
        self.logs_path = self.vault_path / "Logs"
        self.logs_path.mkdir(parents=True, exist_ok=True)

        # Initialize log file
        self.log_file = self.logs_path / f"silver_scheduler_{datetime.now().strftime('%Y%m%d')}.log"

        # Initialize components
        self.filesystem_watcher = FilesystemWatcher(vault_path)
        self.reasoning_workflow = ReasoningWorkflow(vault_path)
        self.approval_workflow = HumanApprovalWorkflow(vault_path)

        self.log("Silver Scheduler initialized (with human approval)")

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

    def run_filesystem_scan(self):
        """Run filesystem watcher scan."""
        try:
            self.log("=== Running filesystem scan ===")
            self.filesystem_watcher.scan_inbox()
            self.log("Filesystem scan completed")
        except Exception as e:
            self.log(f"Error in filesystem scan: {e}")

    def run_reasoning_workflow(self):
        """Run reasoning workflow on Needs_Action files."""
        try:
            self.log("=== Running reasoning workflow ===")
            self.reasoning_workflow.process_needs_action()
            self.log("Reasoning workflow completed")
        except Exception as e:
            self.log(f"Error in reasoning workflow: {e}")

    def run_approval_scan(self):
        """Run human approval workflow scan."""
        try:
            self.log("=== Running approval scan ===")
            self.approval_workflow.scan_needs_action()
            self.log("Approval scan completed")
        except Exception as e:
            self.log(f"Error in approval scan: {e}")

    def run_dashboard_update(self):
        """Update dashboard with current stats."""
        try:
            self.log("=== Updating dashboard ===")
            self.filesystem_watcher.update_dashboard()
            self.log("Dashboard update completed")
        except Exception as e:
            self.log(f"Error updating dashboard: {e}")

    def run_complete_cycle(self):
        """Run complete processing cycle."""
        self.log("=" * 60)
        self.log("STARTING COMPLETE PROCESSING CYCLE")
        self.log("=" * 60)

        # Step 1: Scan inbox for new files
        self.run_filesystem_scan()

        # Step 2: Run reasoning on all Needs_Action files
        self.run_reasoning_workflow()

        # Step 3: Run approval scan for sensitive content
        self.run_approval_scan()

        # Step 4: Update dashboard
        self.run_dashboard_update()

        self.log("=" * 60)
        self.log("PROCESSING CYCLE COMPLETED")
        self.log("=" * 60)

    def run(self, interval_minutes=2):
        """Run scheduler continuously."""
        self.log(f"Starting Silver Scheduler (cycle every {interval_minutes} minutes)")
        self.log("Press Ctrl+C to stop")

        # Schedule complete cycle
        schedule.every(interval_minutes).minutes.do(self.run_complete_cycle)

        # Run immediately on start
        self.run_complete_cycle()

        try:
            while True:
                schedule.run_pending()
                time.sleep(1)

        except KeyboardInterrupt:
            self.log("Silver Scheduler stopped by user")
        except Exception as e:
            self.log(f"Fatal error in Silver Scheduler: {e}")
            raise


def main():
    """Main entry point."""
    script_dir = Path(__file__).parent
    vault_path = script_dir.parent

    print("=" * 60)
    print("AI EMPLOYEE SILVER SCHEDULER")
    print("=" * 60)
    print(f"Vault: {vault_path}")
    print(f"Components: Filesystem Watcher + Reasoning Workflow")
    print("=" * 60)

    scheduler = SilverScheduler(vault_path)
    scheduler.run(interval_minutes=2)


if __name__ == "__main__":
    main()
