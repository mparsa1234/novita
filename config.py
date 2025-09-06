import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration file for Novita Telegram Bot

# Novita API Configuration
NOVITA_API_KEY = os.getenv("NOVITA_API_KEY", "sk_G3QBD279oEB04wUzFanWUI1LzxQ1QqOHHOZaT0rwuSI")
NOVITA_API_URL = "https://api.novita.ai/v3/user"

# Telegram Bot Configuration
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "8487117099:AAEvc_oyPifbf9KR5SOs6AvnIG5vfX8uKtQ")

# Telegram User IDs to send credit balance to
TELEGRAM_USER_IDS_STR = os.getenv("TELEGRAM_USER_IDS", "295984673,112501632")
TELEGRAM_USER_IDS = [int(user_id.strip()) for user_id in TELEGRAM_USER_IDS_STR.split(",")]

# Telegram Group IDs where bot should respond
TELEGRAM_GROUP_IDS_STR = os.getenv("TELEGRAM_GROUP_IDS", "-1002426562429")
TELEGRAM_GROUP_IDS = [int(group_id.strip()) for group_id in TELEGRAM_GROUP_IDS_STR.split(",")]

# Check interval in seconds (24 hours = 86400 seconds)
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", "86400")) 