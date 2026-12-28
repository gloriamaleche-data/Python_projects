import re
import os
import smtplib
import requests
from email.message import EmailMessage
from dotenv import load_dotenv
from bs4 import BeautifulSoup

load_dotenv()

EMAIL = os.getenv("MY_EMAIL")
APP_PASS = os.getenv("PASSWORD")
URL = os.getenv("URL")

HEADERS = {
    "Accept-Language": "en-GB,en;q=0.9,sw-KE;q=0.8,sw;q=0.7,en-KE;q=0.6,en-US;q=0.5",
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "User-Agent": os.getenv("USER_AGENT")
}

#===============RETRIEVE THE PRICE=========================================
response = requests.get(URL, headers=HEADERS)
response.raise_for_status()
amazon_page_html = response.text

soup = BeautifulSoup(amazon_page_html, features='html.parser')

whole_price_str = soup.find(name="span", class_="a-price-whole").getText()
price_fraction = soup.find(name="span", class_="a-price-fraction").getText()

item_price = float(whole_price_str + price_fraction)

#=================SEND EMAIL NOTIFICATION IF PRICE IS BELOW OUR TARGET======
product = soup.select_one("#productTitle").get_text()
product_title = re.sub(r'\s+', ' ', product).strip()

SET_TARGET = 80.00
if item_price < SET_TARGET:
    email_message = EmailMessage()
    email_message["Subject"] = "Amazon Price Alert"
    email_message["From"] = EMAIL
    email_message["To"] = EMAIL
    email_message.set_content(f"{product_title} is now ${item_price} Buy it here: {URL}")

    connection = smtplib.SMTP('smtp.gmail.com', 587)
    connection.starttls()
    connection.login(user=EMAIL, password=APP_PASS)
    connection.send_message(email_message)

    connection.close()




