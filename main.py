import smtplib
import schedule
import time
from email.message import EmailMessage
from dotenv import load_dotenv
import os
import yfinance as yf

load_dotenv()  # reads your .env file

SENDER   = os.getenv("EMAIL_SENDER")
PASSWORD = os.getenv("EMAIL_PASSWORD")
RECEIVER = os.getenv("EMAIL_RECEIVER")

STOCKS = ["AAPL", "GOOGL", "TSLA", "AMZN", "MSFT"]

def get_stock_summary():
    summary = ""
    for symbol in STOCKS:
        stock = yf.Ticker(symbol)
        info = stock.info

        name          = info["longName"]
        current_price = info["currentPrice"]
        prev_close    = info["previousClose"]
        change        = current_price - prev_close
        change_pct    = (change / prev_close) * 100
        day_high      = info["dayHigh"]
        day_low       = info["dayLow"]

        arrow = "▲" if change >= 0 else "▼"

        summary += f"""
{name} ({symbol})
Price  : ${current_price}
Change : {arrow} {change:+.2f} ({change_pct:+.2f}%)
High   : ${day_high}  |  Low: ${day_low}
{"─" * 40}
"""
    return summary

def send_stock_email():

    print("Fetching stock data...")
    content = get_stock_summary()

    email = EmailMessage()
    email["From"]    = SENDER
    email["To"]      = RECEIVER
    email["Subject"] = "📈 Your Daily Stock News"

    email.set_content(content)  # replace with real news later

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(SENDER, PASSWORD)
        smtp.send_message(email)

    print("Email sent!")

schedule.every().day.at("17:00").do(send_stock_email)

print("Scheduler running... waiting for time ")

while True:
    schedule.run_pending()
    time.sleep(30)