import os
import telebot
import gspread
from google.oauth2.service_account import Credentials
import json

# Load config from environment variables
BOT_TOKEN = os.environ.get("BOT_TOKEN")
SHEET_ID = os.environ.get("SHEET_ID")
CREDS_JSON = os.environ.get("GOOGLE_CREDS_JSON")

# Set up Google Sheets connection
creds_dict = json.loads(CREDS_JSON)
creds = Credentials.from_service_account_info(creds_dict, scopes=[
    "https://www.googleapis.com/auth/spreadsheets.readonly"
])
gc = gspread.authorize(creds)
sheet = gc.open_by_key(SHEET_ID).sheet1

# Set up Telegram bot
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=["start", "help"])
def send_welcome(message):
    bot.reply_to(message, "👋 Hello! Use /data to get the latest info from the sheet.")

@bot.message_handler(commands=["data"])
def get_data(message):
    try:
        rows = sheet.get_all_values()
        if not rows:
            bot.reply_to(message, "The sheet is empty.")
            return
        # Format first 10 rows as a response
        reply = "📊 *Latest Data:*\n\n"
        for row in rows[:10]:
            reply += " | ".join(row) + "\n"
        bot.reply_to(message, reply, parse_mode="Markdown")
    except Exception as e:
        bot.reply_to(message, f"Error reading sheet: {str(e)}")

bot.polling()
```

4. Create another file called `requirements.txt` with this content:
```
pyTelegramBotAPI
gspread
google-auth
