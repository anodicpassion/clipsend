import os
import time
import requests
import pyperclip
import urllib.parse
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("TELEGRAM_BOT_API_KEY")
chat_id = os.getenv("TELEGRAM_CHAT_IDS", "").split(",")

last_clipboard = ""

def send_to_telegram(message):
    try:
        encoded_message = urllib.parse.quote_plus(message)
        for i in chat_id:
            url = f"https://api.telegram.org/bot{api_key}/sendMessage?chat_id={i}&text={encoded_message}"
            requests.post(url, timeout=10)
    except Exception as e:
        print(f"Error sending message: {e}")

print("Monitoring clipboard... Press Ctrl+C to stop.")

while True:
    try:
        current_clipboard = pyperclip.paste()

        if current_clipboard and current_clipboard != last_clipboard:
            last_clipboard = current_clipboard
            
            message = f"New clipboard content:\n\n{current_clipboard}"
            send_to_telegram(message)

        time.sleep(1)

    except KeyboardInterrupt:
        print("\nStopped.")
        break
    except Exception as e:
        print(f"Error: {e}")
        time.sleep(5)
