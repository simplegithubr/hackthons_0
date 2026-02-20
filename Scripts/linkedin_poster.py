#!/usr/bin/env python3
"""
LinkedIn Poster for AI Employee System
Generates and posts business updates to LinkedIn.
"""

import os
import json
from datetime import datetime
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("python-dotenv not installed. Run: pip install python-dotenv")

try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False
    print("requests library not installed. Run: pip install requests")


class LinkedInPoster:
    """Generates and posts business updates to LinkedIn."""

    def __init__(self, vault_path, access_token=None, person_urn=None):
        """Initialize LinkedIn poster."""
        self.vault_path = Path(vault_path)
        self.needs_action_path = self.vault_path / "Needs_Action"
        self.logs_path = self.vault_path / "Logs"

        # Ensure directories exist
        self.needs_action_path.mkdir(parents=True, exist_ok=True)
        self.logs_path.mkdir(parents=True, exist_ok=True)

        # Initialize log file
        self.log_file = self.logs_path / f"linkedin_poster_{datetime.now().strftime('%Y%m%d')}.log"

        # Load LinkedIn API credentials from environment
        if access_token is None:
            access_token = os.getenv('LINKEDIN_ACCESS_TOKEN')
        if person_urn is None:
            person_urn = os.getenv('LINKEDIN_PERSON_URN')

        self.access_token = access_token
        self.person_urn = person_urn
        self.api_configured = bool(self.access_token and self.person_urn and REQUESTS_AVAILABLE)

        # Debug logging
        self.log("=== LinkedIn API Configuration Debug ===")
        self.log(f"Token detected: {bool(self.access_token)}")
        self.log(f"URN detected: {bool(self.person_urn)}")
        self.log(f"Requests library available: {REQUESTS_AVAILABLE}")
        self.log(f"API configured: {self.api_configured}")
        self.log("=" * 40)

        if self.api_configured:
            self.log("LinkedIn poster initialized - REAL MODE ENABLED")
        else:
            self.log("LinkedIn poster initialized - DRY RUN MODE (missing credentials)")

    def log(self, message):
        """Write log entry with timestamp."""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        log_entry = f"[{timestamp}] {message}\n"

        try:
            with open(self.log_file, 'a', encoding='utf-8', errors='replace') as f:
                f.write(log_entry)
            print(log_entry.strip())
        except Exception as e:
            print(f"Error writing to log: {e}")

    def generate_post_content(self, task_info):
        """Generate LinkedIn post content from task information."""
        try:
            task_name = task_info.get('name', 'Unknown Task')
            task_type = task_info.get('type', 'General')

            # Generate post based on task type
            post_templates = {
                'milestone': f"🎯 Milestone achieved: {task_name}\n\nOur AI Employee system continues to evolve and deliver results. #AI #Automation #Innovation",
                'update': f"📢 System Update: {task_name}\n\nEnhancing our AI-powered workflow automation. #TechUpdate #AIEmployee",
                'achievement': f"✨ Achievement unlocked: {task_name}\n\nProud of our AI Employee's progress! #AISuccess #Automation",
                'general': f"🤖 AI Employee Update: {task_name}\n\nContinuous improvement in action. #AI #Productivity"
            }

            post_content = post_templates.get(task_type, post_templates['general'])
            self.log(f"Generated post content for: {task_name}")
            return post_content

        except Exception as e:
            self.log(f"Error generating post content: {e}")
            return None

    def post_to_linkedin(self, content, dry_run=True):
        """Post content to LinkedIn."""
        try:
            if dry_run:
                self.log("DRY RUN MODE - Post not actually sent to LinkedIn")
                self.log(f"Would post: {content[:100]}...")
                return True

            if not self.api_configured:
                self.log("LinkedIn API not configured - cannot post")
                self.log("Please set LINKEDIN_ACCESS_TOKEN and LINKEDIN_PERSON_URN in .env file")
                return False

            # Prepare the post payload
            post_data = {
                "author": self.person_urn,
                "lifecycleState": "PUBLISHED",
                "specificContent": {
                    "com.linkedin.ugc.ShareContent": {
                        "shareCommentary": {
                            "text": content
                        },
                        "shareMediaCategory": "NONE"
                    }
                },
                "visibility": {
                    "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
                }
            }

            # Make API request
            headers = {
                'Authorization': f'Bearer {self.access_token}',
                'Content-Type': 'application/json',
                'X-Restli-Protocol-Version': '2.0.0'
            }

            self.log("Posting to LinkedIn API...")
            response = requests.post(
                'https://api.linkedin.com/v2/ugcPosts',
                headers=headers,
                json=post_data,
                timeout=30
            )

            if response.status_code == 201:
                post_id = response.json().get('id', 'unknown')
                self.log(f"Successfully posted to LinkedIn! Post ID: {post_id}")
                return True
            else:
                self.log(f"Failed to post to LinkedIn. Status: {response.status_code}")
                self.log(f"Response: {response.text}")
                return False

        except Exception as e:
            self.log(f"Error posting to LinkedIn: {e}")
            return False

    def process_tasks_for_posting(self, dry_run=True):
        """Process tasks and generate LinkedIn posts."""
        try:
            self.log("=== Starting LinkedIn posting workflow ===")

            # Scan Needs_Action for tasks that should be posted
            tasks_to_post = []

            for item in self.needs_action_path.iterdir():
                if item.is_file() and not item.name.endswith('.meta.md') and not item.name.startswith('.'):
                    # Check if task should be posted (placeholder logic)
                    task_info = {
                        'name': item.name,
                        'type': 'general',
                        'path': item
                    }
                    tasks_to_post.append(task_info)

            if not tasks_to_post:
                self.log("No tasks found for LinkedIn posting")
                return

            self.log(f"Found {len(tasks_to_post)} tasks to potentially post")

            # Generate and post for each task (limited to avoid spam)
            max_posts = 1  # Only post once per run
            for i, task in enumerate(tasks_to_post[:max_posts]):
                content = self.generate_post_content(task)
                if content:
                    self.post_to_linkedin(content, dry_run=dry_run)

            self.log(f"=== LinkedIn posting workflow completed ===")

        except Exception as e:
            self.log(f"Error processing tasks for posting: {e}")


def main():
    """Main entry point."""
    import sys

    script_dir = Path(__file__).parent
    vault_path = script_dir.parent

    print("AI Employee LinkedIn Poster")
    print(f"Vault: {vault_path}")
    print("-" * 50)

    poster = LinkedInPoster(vault_path)

    # Determine if we should run in dry_run mode
    dry_run = not poster.api_configured

    # Check if custom text was provided as command-line argument
    if len(sys.argv) > 1:
        custom_text = " ".join(sys.argv[1:])
        poster.log(f"Posting custom text: {custom_text}")
        poster.post_to_linkedin(custom_text, dry_run=dry_run)
    else:
        poster.process_tasks_for_posting(dry_run=dry_run)


if __name__ == "__main__":
    main()
