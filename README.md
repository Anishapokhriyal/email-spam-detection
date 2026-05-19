# Email Spam Detection

A complete email spam detection project implemented in Python. This repository includes data loading, preprocessing, feature extraction, model training, evaluation, prediction, and a Flask API.

## Features

- 📧 **Email Analysis**: Advanced text preprocessing and feature extraction
- 🤖 **Multiple Models**: Naive Bayes, SVM, and Random Forest classifiers
- 🌐 **Web Interface**: User-friendly web application for spam detection
- 📱 **SMS Alerts**: Automatic monitoring with SMS notifications for detected spam
- 🔍 **Real-time Monitoring**: Continuous email inbox monitoring
- 📊 **Model Evaluation**: Comprehensive performance metrics and visualizations

## Project structure

- `data/` - raw and processed datasets
- `src/` - core Python modules for preprocessing, modeling, and prediction
- `api/` - Flask service for model inference
- `models/` - trained model and vectorizer artifacts
- `tests/` - unit tests with `pytest`
- `scripts/` - utility scripts for preprocessing, evaluation, and batch prediction
- `notebooks/` - example notebooks for EDA, preprocessing, and training

## Setup

### Basic Setup

1. Create a virtual environment:

```bash
python -m venv venv
source venv/Scripts/activate  # Windows
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Test the monitoring components (optional):

```bash
python test_monitor.py
```

4. Start the web application:

```bash
python api/app.py
```

5. Open your browser and go to: `http://127.0.0.1:5000/`

### SMS Monitoring Setup (Optional)

For automatic email monitoring with SMS alerts:

1. **Gmail Setup**:
   - Enable 2-factor authentication on your Gmail account
   - Generate an app password: https://support.google.com/accounts/answer/185833
   - Use the app password (not your regular password) in `config_monitor.json`

2. **Twilio Setup**:
   - Sign up for a Twilio account: https://www.twilio.com/
   - Get your Account SID and Auth Token from the dashboard
   - Purchase a phone number for sending SMS
   - Add credits for SMS sending

3. Configure monitoring:

```bash
cp config_monitor_template.json config_monitor.json
# Edit config_monitor.json with your credentials:
# - email.password: Your Gmail app password
# - twilio.account_sid: Your Twilio Account SID
# - twilio.auth_token: Your Twilio Auth Token
# - twilio.from_number: Your Twilio phone number
# - notification.phone_number: Your phone number for alerts
```

4. Start the monitoring service:

```bash
python monitor.py
```

**Note**: The monitoring service will continue running even if SMS fails (due to invalid credentials), but will skip SMS alerts.

## Web Interface

The web application provides:
- **Interactive form** for email spam detection
- **Real-time predictions** with confidence scores
- **Example buttons** to test with sample emails
- **Responsive design** that works on desktop and mobile

## SMS Monitoring Features

- **Real-time Email Monitoring**: Checks inbox every 5 minutes (configurable)
- **Instant SMS Alerts**: Notifies when spam confidence ≥ 70% (configurable)
- **Duplicate Prevention**: Tracks processed emails
- **Daily Health Checks**: Confirms service is running
- **Detailed Logging**: Comprehensive monitoring logs

## API Endpoints

The application also provides REST API endpoints:

- `GET /api/health` - Status check
- `POST /api/predict` - Single email prediction
- `POST /api/batch-predict` - Multiple emails
- `GET /api/models` - List available models
- `GET /api/stats` - Model performance metrics

## Run tests

```bash
pytest
```
