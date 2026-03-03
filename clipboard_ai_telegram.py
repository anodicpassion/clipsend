import os
import time
import requests
import pyperclip
import urllib.parse
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("TELEGRAM_BOT_API_KEY")
chat_id = os.getenv("TELEGRAM_CHAT_IDS", "").split(",")
groq_api_key = os.getenv("GROQ_API_KEY")

last_clipboard = ""

def get_answer(question):
    client = Groq(api_key=groq_api_key)
    completion = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": question
            }
        ],
        temperature=1,
        max_completion_tokens=8192,
        top_p=1,
        reasoning_effort="medium",
        stream=False,
        stop=None
    )
    return str(completion.choices[0].message.content)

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
            
            message = f"Answer the follwing question. Only respond with the correct answer. Don't give any text other than valid answers:\n\n{current_clipboard}"
            response = get_answer(message)
            send_to_telegram(response)

        time.sleep(1)

    except KeyboardInterrupt:
        print("\nStopped.")
        break
    except Exception as e:
        print(f"Error: {e}")
        time.sleep(5)
