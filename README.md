# Internet Speed Complaint Bot

A simple Python practice project that checks your internet speed and tweets your ISP if it’s slower than promised.  
Built with Selenium and dotenv for learning web automation—selectors may break if Twitter or Speedtest change.

## Features
- Runs speedtest.net and compares with your expected speed
- Tweets complaint automatically if speeds are too low
- Credentials handled securely with a `.env` file
- For learning purposes—one of my first automation scripts

## Usage
1. Clone the repo
2. Install requirements: `pip install -r requirements.txt`
3. Create a `.env` file:
4. TWITTER_ID=your_username  TWITTER_PASSWORD=your_password
5. Make sure you have Chrome + ChromeDriver
6. Run with: `python main.py`

## Disclaimer
This project is for educational use only—don’t share your `.env` or use on accounts you don’t own.

---

*Created by Tabasom *


