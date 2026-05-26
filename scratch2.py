import sys
import os
from dotenv import load_dotenv
sys.path.append(os.path.abspath('.'))
from backend.telegram_bot import TelegramAlertBot

bot = TelegramAlertBot()
print("Chat IDs:", bot.chat_ids)
res = bot.send_message("Test message from Antigravity to debug IDs")
print("Send result:", res)
