import imaplib
import email
import time
from email.header import decode_header
from typing import List, Dict, Optional
import logging

class EmailMonitor:
    def __init__(self, email_address: str, password: str, imap_server: str = "imap.gmail.com"):
        self.email_address = email_address
        self.password = password
        self.imap_server = imap_server
        self.mail = None
        self.logger = logging.getLogger(__name__)

    def connect(self) -> bool:
        """Connect to the email server"""
        try:
            self.mail = imaplib.IMAP4_SSL(self.imap_server)
            self.mail.login(self.email_address, self.password)
            self.mail.select('inbox')
            self.logger.info("Successfully connected to email server")
            return True
        except Exception as e:
            self.logger.error(f"Failed to connect to email server: {e}")
            return False

    def disconnect(self):
        """Disconnect from the email server"""
        if self.mail:
            try:
                self.mail.logout()
                self.logger.info("Disconnected from email server")
            except Exception as e:
                self.logger.error(f"Error disconnecting: {e}")

    def get_unread_emails(self) -> List[Dict]:
        """Fetch unread emails from inbox"""
        if not self.mail:
            return []

        try:
            # Search for unread emails
            status, messages = self.mail.search(None, 'UNSEEN')
            if status != 'OK':
                return []

            email_ids = messages[0].split()
            emails = []

            for email_id in email_ids[-10:]:  # Get last 10 unread emails
                status, msg_data = self.mail.fetch(email_id, '(RFC822)')
                if status != 'OK':
                    continue

                email_body = msg_data[0][1]
                email_message = email.message_from_bytes(email_body)

                # Extract email details
                subject = self._decode_header(email_message.get('Subject', ''))
                sender = self._decode_header(email_message.get('From', ''))
                date = email_message.get('Date', '')

                # Extract email body
                body = self._extract_body(email_message)

                emails.append({
                    'id': email_id.decode(),
                    'subject': subject,
                    'sender': sender,
                    'date': date,
                    'body': body,
                    'full_text': f"{subject} {body}"
                })

            return emails

        except Exception as e:
            self.logger.error(f"Error fetching emails: {e}")
            return []

    def _decode_header(self, header: str) -> str:
        """Decode email header"""
        try:
            decoded_parts = decode_header(header)
            decoded_string = ""
            for part, encoding in decoded_parts:
                if isinstance(part, bytes):
                    decoded_string += part.decode(encoding or 'utf-8', errors='ignore')
                else:
                    decoded_string += str(part)
            return decoded_string
        except:
            return header

    def _extract_body(self, email_message) -> str:
        """Extract the body text from email"""
        body = ""
        if email_message.is_multipart():
            for part in email_message.walk():
                if part.get_content_type() == "text/plain":
                    try:
                        body += part.get_payload(decode=True).decode('utf-8', errors='ignore')
                    except:
                        continue
        else:
            try:
                body = email_message.get_payload(decode=True).decode('utf-8', errors='ignore')
            except:
                body = str(email_message.get_payload())

        return body.strip()

    def mark_as_read(self, email_id: str):
        """Mark an email as read"""
        try:
            self.mail.store(email_id, '+FLAGS', '\\Seen')
            self.logger.info(f"Marked email {email_id} as read")
        except Exception as e:
            self.logger.error(f"Error marking email as read: {e}")