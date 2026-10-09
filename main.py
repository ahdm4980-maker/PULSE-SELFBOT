from telethon import TelegramClient, events
from telethon.sessions import StringSession
import os

api_id = int(os.getenv("API_ID"))
api_hash = os.getenv("API_HASH")
session_string = os.getenv("SESSION_STRING")

client = TelegramClient(StringSession(session_string), api_id, api_hash)

@client.on(events.NewMessage(pattern='سلام'))
async def reply_hello(event):
    await event.reply('سلام! من سلف‌بات پالس هستم و روی سرور ابری رایگان روشن مانده‌ام. 🚀')

print("سلف‌بات پالس با موفقیت روشن شد!")
client.start()
client.run_until_disconnected()
