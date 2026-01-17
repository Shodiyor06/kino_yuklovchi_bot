"""
config.py - Bot sozlamalari
"""
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))
CHANNEL_ID = int(os.getenv("CHANNEL_ID"))

if not BOT_TOKEN or not ADMIN_ID or not CHANNEL_ID:
    raise ValueError("❌ .env faylida zarur o'zgaruvchilar topilmadi!")

print("✅ Config yuklandi")