#!/usr/bin/env python3
"""
Gmail Email Sender for AI Employee Vault
Sends emails using Gmail API with OAuth2 authentication
"""

import os
import base64
from email.mime.text import MIMEText
from pathlib import Path
from datetime import datetime

try:
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build
    GMAIL_AVAILABLE = True
except ImportError:
    GMAIL_AVAILABLE = False
    print("Gmail API libraries not installed. Installing...")


# Gmail API scopes
SCOPES = ['https://www.googleapis.com/auth/gmail.send']


class GmailSender:
    """Send emails using Gmail API."""

    def __init__(self, vault_path):
        """Initialize Gmail sender."""
        self.vault_path = Path(vault_path)
        self.scripts_path = self.vault_path / "Scripts"
        self.logs_path = self.vault_path / "Logs"

        # Find credentials file
        cred_files = list(self.scripts_path.parent.glob("client_secret_*.json"))
        if not cred_files:
            raise FileNotFoundError("Gmail client_secret file not found")

        self.credentials_path = cred_files[0]
        self.token_path = self.vault_path / "token.json"
        self.log_file = self.logs_path / f"gmail_sender_{datetime.now().strftime('%Y%m%d')}.log"

        self.service = None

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

    def authenticate(self):
        """Authenticate with Gmail API using OAuth2."""
        creds = None

        # Load existing token if available
        if self.token_path.exists():
            creds = Credentials.from_authorized_user_file(str(self.token_path), SCOPES)

        # If no valid credentials, authenticate
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                self.log("Refreshing expired credentials...")
                creds.refresh(Request())
            else:
                self.log("Starting OAuth2 authentication flow...")
                flow = InstalledAppFlow.from_client_secrets_file(
                    str(self.credentials_path), SCOPES)
                creds = flow.run_local_server(port=0)

            # Save credentials for future use
            with open(self.token_path, 'w') as token:
                token.write(creds.to_json())
            self.log("Credentials saved")

        self.service = build('gmail', 'v1', credentials=creds)
        self.log("Gmail API authenticated successfully")
        return True

    def create_message(self, to, subject, body):
        """Create email message."""
        message = MIMEText(body)
        message['to'] = to
        message['subject'] = subject

        raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')
        return {'raw': raw_message}

    def send_email(self, to, subject, body):
        """Send email via Gmail API."""
        try:
            self.log("=== SENDING EMAIL ===")
            self.log(f"To: {to}")
            self.log(f"Subject: {subject}")
            self.log(f"Body:\n{body}")

            if not self.service:
                self.log("Authenticating with Gmail API...")
                self.authenticate()

            message = self.create_message(to, subject, body)
            result = self.service.users().messages().send(
                userId='me', body=message).execute()

            self.log(f"✓ Email sent successfully! Message ID: {result['id']}")
            self.log("=====================")

            return {
                'success': True,
                'message_id': result['id'],
                'message': 'Email sent successfully'
            }

        except Exception as e:
            self.log(f"✗ Error sending email: {e}")
            self.log("=====================")
            return {
                'success': False,
                'error': str(e),
                'message': f'Failed to send email: {e}'
            }


def main():
    """Main entry point."""
    if not GMAIL_AVAILABLE:
        print("\nGmail API libraries not installed.")
        print("Please run: pip install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client")
        return

    script_dir = Path(__file__).parent
    vault_path = script_dir.parent

    print("AI Employee Gmail Sender")
    print(f"Vault: {vault_path}")
    print("-" * 50)

    sender = GmailSender(vault_path)

    # Email details
    to = "smasooma934@gmail.com"
    subject = "[TEST] Silver Tier Automation"
    body = """This is a test email generated by my Silver Tier AI assistant.
This email should only be sent after human approval."""

    result = sender.send_email(to, subject, body)

    print("\n" + "=" * 50)
    if result['success']:
        print("✓ Email sent successfully!")
        print(f"Message ID: {result.get('message_id', 'N/A')}")
    else:
        print("✗ Failed to send email")
        print(f"Error: {result.get('error', 'Unknown error')}")
    print("=" * 50)


if __name__ == "__main__":
    main()
