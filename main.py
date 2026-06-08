import smtplib
import yfinance as yf
from email.message import EmailMessage
from dotenv import load_dotenv
import os

load_dotenv()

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
    content = get_stock_summary()

    email = EmailMessage()
    email["From"]    = SENDER
    email["To"]      = ", ".join(RECEIVER.split(","))
    email["Subject"] = "📈 Your Daily Stock Update"
    email.set_content(content)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(SENDER, PASSWORD)
        smtp.send_message(email)

    print("Email sent successfully!")

send_stock_email()