import time
import logging
import schedule
from datetime import datetime
from typing import Dict, List
import os
import json

from src.email_monitor import EmailMonitor
from src.sms_notifier import SMSNotifier
from src.predictor import SpamPredictor

class SpamMonitorService:
    def __init__(self, config: Dict):
        self.config = config
        self.logger = logging.getLogger(__name__)

        # Initialize components
        self.email_monitor = EmailMonitor(
            config['email']['address'],
            config['email']['password'],
            config['email'].get('imap_server', 'imap.gmail.com')
        )

        self.sms_notifier = None
        self.sms_enabled = False
        try:
            self.sms_notifier = SMSNotifier(
                config['twilio']['account_sid'],
                config['twilio']['auth_token'],
                config['twilio']['from_number']
            )
            self.sms_enabled = True
        except Exception as e:
            self.logger.warning(f"SMS notifier initialization failed: {e}")
            self.sms_enabled = False

        self.predictor = SpamPredictor(
            config.get('model', {}).get('name', 'naive_bayes')
        )

        self.notification_number = config.get('notification', {}).get('phone_number')
        self.spam_threshold = config.get('spam_threshold', 0.7)
        self.check_interval = config.get('check_interval_minutes', 5)

        # Track processed emails to avoid duplicates
        self.processed_emails = set()
        self.load_processed_emails()

    def load_processed_emails(self):
        """Load previously processed email IDs"""
        try:
            if os.path.exists('data/processed_emails.json'):
                with open('data/processed_emails.json', 'r') as f:
                    data = json.load(f)
                    self.processed_emails = set(data.get('processed_ids', []))
                self.logger.info(f"Loaded {len(self.processed_emails)} processed email IDs")
        except Exception as e:
            self.logger.error(f"Error loading processed emails: {e}")

    def save_processed_emails(self):
        """Save processed email IDs to avoid duplicates"""
        try:
            os.makedirs('data', exist_ok=True)
            with open('data/processed_emails.json', 'w') as f:
                json.dump({
                    'processed_ids': list(self.processed_emails),
                    'last_updated': datetime.now().isoformat()
                }, f, indent=2)
        except Exception as e:
            self.logger.error(f"Error saving processed emails: {e}")

    def check_emails(self):
        """Main email checking function"""
        self.logger.info("Starting email check...")

        try:
            # Connect to email server
            if not self.email_monitor.connect():
                self.logger.error("Failed to connect to email server")
                return

            # Get unread emails
            unread_emails = self.email_monitor.get_unread_emails()
            self.logger.info(f"Found {len(unread_emails)} unread emails")

            spam_detected = False

            for email_data in unread_emails:
                email_id = email_data['id']

                # Skip if already processed
                if email_id in self.processed_emails:
                    continue

                # Check for spam
                result = self.predictor.predict(email_data['full_text'])

                if result['label'] == 'spam' and result.get('confidence', 0) >= self.spam_threshold:
                    if self.sms_enabled and self.sms_notifier is not None and self.notification_number:
                        success = self.sms_notifier.send_spam_alert(
                            self.notification_number,
                            email_data['subject'],
                            email_data['sender'],
                            result['confidence']
                        )

                        if success:
                            self.logger.info(f"Spam alert sent for email: {email_data['subject']}")
                            spam_detected = True
                        else:
                            self.logger.error("Failed to send spam alert")
                    else:
                        self.logger.warning(
                            f"Detected spam but SMS alert is disabled or misconfigured: {email_data['subject']}"
                        )
                        spam_detected = True

                # Mark as processed
                self.processed_emails.add(email_id)

            # Mark emails as read (optional - comment out if you want to keep them unread)
            # for email_data in unread_emails:
            #     self.email_monitor.mark_as_read(email_data['id'])

            # Save processed emails
            self.save_processed_emails()

            if not spam_detected:
                self.logger.info("No spam detected in this check")

        except Exception as e:
            self.logger.error(f"Error during email check: {e}")
        finally:
            self.email_monitor.disconnect()

    def send_health_check(self):
        """Send daily health check SMS"""
        if self.sms_enabled and self.sms_notifier is not None and self.notification_number:
            success = self.sms_notifier.send_health_check(self.notification_number)
            if success:
                self.logger.info("Health check SMS sent successfully")
            else:
                self.logger.error("Failed to send health check SMS")
        else:
            self.logger.warning("Health check skipped because SMS alerts are disabled")

    def start_monitoring(self):
        """Start the monitoring service"""
        self.logger.info("Starting Spam Monitor Service...")
        self.logger.info(f"Check interval: {self.check_interval} minutes")
        self.logger.info(f"Spam threshold: {self.spam_threshold}")
        self.logger.info(f"Notification number: {self.notification_number}")

        # Test SMS connection only if SMS is enabled
        if self.sms_enabled and self.sms_notifier is not None:
            if not self.sms_notifier.test_connection():
                self.logger.warning("SMS service connection failed; continuing without SMS alerts")
                self.sms_enabled = False
        else:
            self.logger.warning("SMS alerts are disabled; email monitoring will continue without SMS notifications")

        # Schedule email checks
        schedule.every(self.check_interval).minutes.do(self.check_emails)

        # Schedule daily health check at 9 AM
        schedule.every().day.at("09:00").do(self.send_health_check)

        # Send initial health check
        self.send_health_check()

        self.logger.info("Spam Monitor Service started successfully!")

        try:
            while True:
                schedule.run_pending()
                time.sleep(60)  # Check every minute for scheduled tasks
        except KeyboardInterrupt:
            self.logger.info("Spam Monitor Service stopped by user")
        except Exception as e:
            self.logger.error(f"Unexpected error in monitoring service: {e}")

        return True