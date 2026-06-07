import os
from dotenv import load_dotenv

# Загружаем переменные из корневого .env файла
load_dotenv()


class Config:
    # Green API
    ID_INSTANCE = os.getenv("ID_INSTANCE")
    API_TOKEN_INSTANCE = os.getenv("API_TOKEN_INSTANCE")

    # Telegram / Admin
    ADMIN_CHAT_ID = os.getenv("ADMIN_CHAT_ID")
    ALLOWED_NUMBERS = os.getenv("ALLOWED_NUMBERS")

    # Google & Credentials
    GOOGLE_CALENDAR_ID = os.getenv("GOOGLE_CALENDAR_ID")
    CREDENTIALS_FILE = os.getenv("CREDENTIALS_FILE", "credentials.json")