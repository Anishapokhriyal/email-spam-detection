from twilio.rest import Client
from twilio.base.exceptions import TwilioException
import logging
from typing import Optional

class SMSNotifier:
    def __init__(self, account_sid: str, auth_token: str, from_number: str):
        self.account_sid = account_sid
        self.auth_token = auth_token
        self.from_number = from_number
        self.client = Client(account_sid, auth_token)
        self.logger = logging.getLogger(__name__)

    def send_spam_alert(self, to_number: str, email_subject: str, email_sender: str,
                       spam_confidence: float) -> bool:
        """Send SMS alert for detected spam email"""
        try:
            message_body = f"""🚨 SPAM DETECTED!

Subject: {email_subject[:50]}{'...' if len(email_subject) > 50 else ''}
From: {email_sender}
Confidence: {spam_confidence:.1%}

⚠️ This email has been flagged as spam."""

            message = self.client.messages.create(
                body=message_body,
                from_=self.from_number,
                to=to_number
            )

            self.logger.info(f"Spam alert SMS sent successfully to {to_number}")
            return True

        except TwilioException as e:
            self.logger.error(f"Twilio error sending SMS: {e}")
            return False
        except Exception as e:
            self.logger.error(f"Unexpected error sending SMS: {e}")
            return False

    def send_health_check(self, to_number: str) -> bool:
        """Send health check SMS"""
        try:
            message = self.client.messages.create(
                body="✅ Email Spam Monitor is running and healthy!",
                from_=self.from_number,
                to=to_number
            )

            self.logger.info(f"Health check SMS sent to {to_number}")
            return True

        except TwilioException as e:
            self.logger.error(f"Twilio error sending health check: {e}")
            return False
        except Exception as e:
            self.logger.error(f"Unexpected error sending health check: {e}")
            return False

    def test_connection(self) -> bool:
        """Test Twilio connection"""
        try:
            # Try to get account info to test connection
            self.client.api.accounts(self.account_sid).fetch()
            self.logger.info("Twilio connection test successful")
            return True
        except Exception as e:
            self.logger.error(f"Twilio connection test failed: {e}")
            return False