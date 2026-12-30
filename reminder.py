import os
import urllib.parse
import urllib.request

token = os.environ["BOT_TOKEN"]
chat_id = os.environ["CHAT_ID"]
message = urllib.parse.quote(
    "Zero, coding time! Open your editor and do 30 minutes of focused practice."
)

url = f"https://api.telegram.org/bot{token}/sendMessage?chat_id={chat_id}&text={message}"
req = urllib.request.Request(url, method="POST")
with urllib.request.urlopen(req, timeout=15) as resp:
    if resp.status != 200:
        raise RuntimeError(f"Telegram API returned status {resp.status}")
