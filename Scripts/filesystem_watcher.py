#!/usr/bin/env python3
"""
Filesystem Watcher for AI Employee System
Monitors Inbox/ for new files and processes them automatically.
"""

import os
import time
import shutil
from datetime import datetime
from pathlib import Path


class FilesystemWatcher:
    """Monitors Inbox directory and processes new files."""

    def __init__(self, vault_path):
        """Initialize watcher with vault path."""
        self.vault_path = Path(vault_path)
        self.inbox_path = self.vault_path / "Inbox"
        self.needs_action_path = self.vault_path / "Needs_Action"
        self.logs_path = self.vault_path / "Logs"
        self.processed_files = set()

        # Ensure directories exist
        self.inbox_path.mkdir(parents=True, exist_ok=True)
        self.needs_action_path.mkdir(parents=True, exist_ok=True)
        self.logs_path.mkdir(parents=True, exist_ok=True)

        # Initialize log file
        self.log_file = self.logs_path / f"watcher_{datetime.now().strftime('%Y%m%d')}.log"
        self.log("Filesystem watcher initialized")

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

    def create_metadata(self, original_file, destination_file):
        """Create metadata markdown file for processed item."""
        metadata_file = destination_file.with_suffix(destination_file.suffix + '.meta.md')

        try:
            file_stats = original_file.stat()
            metadata_content = f"""# Metadata: {destination_file.name}

## File Information
- **Original Location:** {original_file}
- **Processed Location:** {destination_file}
- **File Size:** {file_stats.st_size} bytes
- **Detected:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- **Original Modified:** {datetime.fromtimestamp(file_stats.st_mtime).strftime('%Y-%m-%d %H:%M:%S')}

## Processing Status
- **Status:** Pending Review
- **Priority:** Normal
- **Assigned To:** AI Employee

## Notes
*Add processing notes here*
"""

            with open(metadata_file, 'w', encoding='utf-8') as f:
                f.write(metadata_content)

            self.log(f"Created metadata file: {metadata_file.name}")
            return True

        except Exception as e:
            self.log(f"Error creating metadata: {e}")
            return False

    def process_file(self, file_path):
        """Process a single file from Inbox."""
        try:
            # Skip if already processed
            if str(file_path) in self.processed_files:
                return

            # Skip metadata files and hidden files
            if file_path.name.startswith('.') or '.meta.md' in file_path.name:
                return

            self.log(f"Processing new file: {file_path.name}")

            # Create destination path
            destination = self.needs_action_path / file_path.name

            # Copy file to Needs_Action
            shutil.copy2(file_path, destination)
            self.log(f"Copied to Needs_Action: {file_path.name}")

            # Create metadata
            self.create_metadata(file_path, destination)

            # Mark as processed
            self.processed_files.add(str(file_path))

            self.log(f"Successfully processed: {file_path.name}")

        except Exception as e:
            self.log(f"Error processing {file_path.name}: {e}")

    def scan_inbox(self):
        """Scan Inbox directory for new files."""
        try:
            for item in self.inbox_path.iterdir():
                if item.is_file():
                    self.process_file(item)
        except Exception as e:
            self.log(f"Error scanning inbox: {e}")

    def run(self, interval=5):
        """Run watcher continuously with specified interval (seconds)."""
        self.log(f"Starting watcher loop (checking every {interval}s)")
        self.log("Press Ctrl+C to stop")

        try:
            while True:
                self.scan_inbox()
                time.sleep(interval)

        except KeyboardInterrupt:
            self.log("Watcher stopped by user")
        except Exception as e:
            self.log(f"Fatal error in watcher loop: {e}")
            raise


def main():
    """Main entry point."""
    # Get vault path (assumes script is in Scripts/ subdirectory)
    script_dir = Path(__file__).parent
    vault_path = script_dir.parent

    print(f"AI Employee Filesystem Watcher")
    print(f"Vault: {vault_path}")
    print(f"Monitoring: {vault_path / 'Inbox'}")
    print("-" * 50)

    watcher = FilesystemWatcher(vault_path)
    watcher.run(interval=5)


if __name__ == "__main__":
    main()
