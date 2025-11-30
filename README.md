# Twitter Internet Speed Bot

A Python bot that tests your internet speed and tweets at your provider if it's below your expected speeds.

## Setup

1. Create a virtual environment:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

2. Install dependencies:
```powershell
pip install -r requirements.txt
```

3. Configure environment variables:
   - Copy `.env.example` to `.env`
   - Fill in your Twitter credentials
   - Set your expected internet speeds

4. Run the bot:
```powershell
python main.py
```

## Requirements

- Python 3.11+
- Chrome browser
- ChromeDriver (automatically managed by Selenium)

## How It Works

1. Runs a speed test on Speedtest.net
2. Logs into Twitter
3. Tweets at your provider if speeds are below expected values
