from backend.telegram_bot import TelegramAlertBot
bot = TelegramAlertBot()
print("Token:", bot.token[:5] + "...")
print("Chat ID:", bot.chat_id)
success = bot.send_message("Test message from Cloud Security Dashboard!")
print("Success:", success)
