
import os
import json
import time
import urllib.request
import urllib.parse

TOKEN = os.environ.get("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN is missing!")

API = f"https://api.telegram.org/bot{TOKEN}/"

def telegram(method, data=None):
    payload = urllib.parse.urlencode(data or {}).encode()
    req = urllib.request.Request(API + method, data=payload)
    with urllib.request.urlopen(req, timeout=40) as response:
        return json.loads(response.read())

def send(chat_id, message):
    telegram("sendMessage", {
        "chat_id": chat_id,
        "text": message
    })

def handle(chat_id, text):
    if text == "/start":
        send(chat_id,
             "Welcome to NIL0Y AI SIGNAL BOT!\n\n"
             "Available commands:\n"
             "/start - Start bot\n"
             "/status - Bot status\n"
             "/pairs - Supported pairs\n"
             "/help - Help")
    elif text == "/status":
        send(chat_id,
             "Bot is online.\n"
             "Market analysis engine: Setup pending.\n"
             "Trading signals: Not active yet.")
    elif text == "/pairs":
        send(chat_id,
             "Watchlist:\n"
             "EUR/USD\nGBP/USD\n"
             "USD/JPY\nAUD/USD\n"
             "EUR/JPY\nGBP/JPY")
    elif text == "/help":
        send(chat_id,
             "This bot will provide market analysis "
             "after a verified market data feed is connected.")
    else:
        send(chat_id, "Unknown command. Type /help")

def main():
    offset = None
    print("Niloy AI Signal Bot started")

    while True:
        try:
            data = {"timeout": 30}
            if offset is not None:
                data["offset"] = offset

            result = telegram("getUpdates", data)

            for update in result.get("result", []):
                offset = update["update_id"] + 1
                message = update.get("message", {})
                chat = message.get("chat", {})
                text = message.get("text", "")

                if chat.get("id") and text.startswith("/"):
                    handle(chat["id"], text)

        except Exception as error:
            print("Error:", error)
            time.sleep(5)

if __name__ == "__main__":
    main()
    
