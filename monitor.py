#!/usr/bin/env python3
"""
Email Spam Monitor Service
Monitors email inbox and sends SMS alerts for detected spam.
"""

import json
import logging
import sys
import os
from pathlib import Path

# Add project root to path so the src package can be imported
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from src.spam_monitor import SpamMonitorService

def setup_logging():
    """Setup logging configuration"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('logs/spam_monitor.log'),
            logging.StreamHandler(sys.stdout)
        ]
    )

def load_config(config_path: str) -> dict:
    """Load configuration from JSON file"""
    try:
        with open(config_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"❌ Configuration file not found: {config_path}")
        print("Please copy config_monitor_template.json to config_monitor.json and fill in your details.")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"❌ Invalid JSON in configuration file: {e}")
        sys.exit(1)

def validate_config(config: dict) -> bool:
    """Validate configuration"""
    required_fields = [
        'email.address', 'email.password',
        'twilio.account_sid', 'twilio.auth_token', 'twilio.from_number',
        'notification.phone_number'
    ]

    missing_fields = []
    for field in required_fields:
        keys = field.split('.')
        value = config
        for key in keys:
            value = value.get(key, {})
        if not value:
            missing_fields.append(field)

    if missing_fields:
        print("❌ Missing required configuration fields:")
        for field in missing_fields:
            print(f"  - {field}")
        print("\nPlease update your config_monitor.json file.")
        return False

    return True

def main():
    """Main function"""
    print("🚀 Email Spam Monitor Service")
    print("=" * 40)

    # Setup logging
    setup_logging()
    logger = logging.getLogger(__name__)

    # Load configuration
    config_path = 'config_monitor.json'
    config = load_config(config_path)

    # Validate configuration
    if not validate_config(config):
        sys.exit(1)

    print("✅ Configuration loaded successfully")
    print(f"📧 Monitoring: {config['email']['address']}")
    print(f"📱 Notifications: {config['notification']['phone_number']}")
    print(f"⏰ Check interval: {config.get('check_interval_minutes', 5)} minutes")
    print(f"🎯 Spam threshold: {config.get('spam_threshold', 0.7)}")
    print()

    # Create and start monitoring service
    try:
        monitor = SpamMonitorService(config)
        monitor.start_monitoring()
    except KeyboardInterrupt:
        print("\n👋 Spam Monitor Service stopped by user")
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()