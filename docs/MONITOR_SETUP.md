# Email Spam Monitor with SMS Alerts

This service automatically monitors your email inbox and sends SMS alerts when spam emails are detected.

## Features

- 🔍 **Real-time Email Monitoring**: Checks your inbox for new emails at configurable intervals
- 🚨 **Instant SMS Alerts**: Sends SMS notifications when spam is detected
- 🎯 **Configurable Threshold**: Set custom spam detection confidence thresholds
- 📊 **Duplicate Prevention**: Tracks processed emails to avoid duplicate alerts
- 🏥 **Health Monitoring**: Daily health check SMS to confirm service is running
- 📝 **Detailed Logging**: Comprehensive logging for monitoring and debugging

## Prerequisites

### 1. Gmail App Password (for Gmail accounts)
1. Go to [Google Account Settings](https://myaccount.google.com/)
2. Enable 2-Factor Authentication
3. Go to Security → App passwords
4. Generate an app password for "Mail"
5. Use this app password (not your regular password) in the configuration

### 2. Twilio Account
1. Sign up at [Twilio](https://www.twilio.com/)
2. Get a phone number for SMS sending
3. Note your Account SID and Auth Token

## Setup Instructions

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Configure the Service
1. Copy the configuration template:
```bash
cp config_monitor_template.json config_monitor.json
```

2. Edit `config_monitor.json` with your details:
```json
{
  "email": {
    "address": "your-email@gmail.com",
    "password": "your-app-password",
    "imap_server": "imap.gmail.com"
  },
  "twilio": {
    "account_sid": "your-twilio-account-sid",
    "auth_token": "your-twilio-auth-token",
    "from_number": "+1234567890"
  },
  "notification": {
    "phone_number": "+1234567890"
  },
  "model": {
    "name": "naive_bayes"
  },
  "spam_threshold": 0.7,
  "check_interval_minutes": 5
}
```

### Step 3: Train the Model (if not already done)
```bash
python train.py
```

### Step 4: Start the Monitoring Service
```bash
python monitor.py
```

## Configuration Options

| Field | Description | Example |
|-------|-------------|---------|
| `email.address` | Your email address | `"user@gmail.com"` |
| `email.password` | App password (not regular password) | `"abcd-efgh-ijkl-mnop"` |
| `email.imap_server` | IMAP server | `"imap.gmail.com"` |
| `twilio.account_sid` | Twilio Account SID | `"ACxxxxxxxxxxxxxxxx"` |
| `twilio.auth_token` | Twilio Auth Token | `"your_auth_token"` |
| `twilio.from_number` | Twilio phone number | `"+1234567890"` |
| `notification.phone_number` | Your phone number | `"+1234567890"` |
| `model.name` | Spam detection model | `"naive_bayes"` |
| `spam_threshold` | Confidence threshold (0-1) | `0.7` |
| `check_interval_minutes` | Check frequency | `5` |

## How It Works

1. **Email Monitoring**: Connects to your email server via IMAP
2. **Spam Detection**: Analyzes new emails using your trained model
3. **Alert System**: Sends SMS when spam confidence ≥ threshold
4. **Tracking**: Remembers processed emails to avoid duplicates
5. **Health Checks**: Sends daily status updates

## SMS Alert Format

When spam is detected, you'll receive:
```
🚨 SPAM DETECTED!

Subject: [Email Subject]
From: [Sender]
Confidence: [XX.X]%

⚠️ This email has been flagged as spam.
```

## Troubleshooting

### Common Issues

**"Authentication failed"**
- For Gmail: Use app password, not regular password
- Enable 2FA on your Google account
- Check that IMAP is enabled in Gmail settings

**"Twilio connection failed"**
- Verify Account SID and Auth Token
- Check that your Twilio phone number is SMS-capable
- Ensure sufficient Twilio credits

**"No spam detected"**
- Lower the `spam_threshold` (try 0.5)
- Check that new emails are arriving
- Verify the model was trained properly

### Logs
Check `logs/spam_monitor.log` for detailed information about service operation.

### Testing
Send a test spam email to yourself and check if you receive an SMS alert.

## Security Notes

- Never commit `config_monitor.json` to version control
- Use app passwords instead of regular passwords
- Regularly rotate your Twilio auth tokens
- Monitor your Twilio usage and costs

## Cost Considerations

- **Twilio SMS**: ~$0.0075 per message (US numbers)
- **Email Monitoring**: No additional cost (uses existing email)
- Daily health checks will incur small SMS costs

## Advanced Configuration

### Multiple Email Accounts
Create separate config files and run multiple instances:
```bash
python monitor.py --config config_work.json &
python monitor.py --config config_personal.json &
```

### Custom Spam Models
Train different models and specify in config:
```json
{
  "model": {
    "name": "svm"
  }
}
```

### Email Filters
Modify `EmailMonitor` class to filter specific senders or subjects before spam analysis.