#!/usr/bin/env python3
"""
Test script for Email Spam Monitor components
Run this to verify your setup before starting the monitoring service.
"""

import sys
import os
from pathlib import Path

# Add src directory to path
project_root = Path(__file__).parent
src_path = project_root / 'src'
sys.path.insert(0, str(src_path))
sys.path.insert(0, str(project_root))  # Add project root for config import

def test_imports():
    """Test that all required modules can be imported"""
    print("Testing imports...")
    try:
        import src
        print("✅ All imports successful")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_email_monitor():
    """Test email monitor initialization (without connecting)"""
    print("\nTesting Email Monitor...")
    try:
        import src
        monitor = src.EmailMonitor("test@example.com", "test_password")
        print("✅ Email Monitor initialized successfully")
        return True
    except Exception as e:
        print(f"❌ Email Monitor error: {e}")
        return False

def test_sms_notifier():
    """Test SMS notifier initialization (without connecting)"""
    print("\nTesting SMS Notifier...")
    try:
        import src
        notifier = src.SMSNotifier("test_sid", "test_token", "+1234567890")
        print("✅ SMS Notifier initialized successfully")
        return True
    except Exception as e:
        print(f"❌ SMS Notifier error: {e}")
        return False

def test_predictor():
    """Test spam predictor loading"""
    print("\nTesting Spam Predictor...")
    try:
        import src
        predictor_obj = src.SpamPredictor()
        # Test with sample text
        result = predictor_obj.predict("This is a test email")
        if 'label' in result and 'confidence' in result:
            print("✅ Spam Predictor working correctly")
            return True
        else:
            print("❌ Spam Predictor returned invalid result")
            return False
    except Exception as e:
        print(f"❌ Spam Predictor error: {e}")
        return False

def test_config_loading():
    """Test configuration file loading"""
    print("\nTesting Configuration...")
    try:
        import json
        if os.path.exists('config_monitor.json'):
            with open('config_monitor.json', 'r') as f:
                config = json.load(f)
            required_keys = ['email', 'twilio', 'notification']
            if all(key in config for key in required_keys):
                print("✅ Configuration file loaded successfully")
                return True
            else:
                print("❌ Configuration file missing required keys")
                return False
        else:
            print("⚠️  Configuration file not found (this is expected for testing)")
            print("   Create config_monitor.json from config_monitor_template.json")
            return True
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Email Spam Monitor - Component Tests")
    print("=" * 50)

    tests = [
        test_imports,
        test_email_monitor,
        test_sms_notifier,
        test_predictor,
        test_config_loading
    ]

    passed = 0
    total = len(tests)

    for test in tests:
        if test():
            passed += 1

    print("\n" + "=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")

    if passed == total:
        print("🎉 All components are ready!")
        print("\nNext steps:")
        print("1. Configure config_monitor.json with your credentials")
        print("2. Run: python monitor.py")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        print("Make sure all dependencies are installed: pip install -r requirements.txt")

    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)