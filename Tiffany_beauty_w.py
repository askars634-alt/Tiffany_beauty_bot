import logging
import datetime
import sqlite3
import threading
import time
import json
import re
from flask import Flask, request
from whatsapp_api_client_python import API
from google.oauth2 import service_account
from googleapiclient.discovery import build
from config import Config

# --- КОНФИГУРАЦИЯ ---
ID_INSTANCE        = Config.ID_INSTANCE
API_TOKEN_INSTANCE = Config.API_TOKEN_INSTANCE
ADMIN_CHAT_ID      = Config.ADMIN_CHAT_ID
ALLOWED_NUMBERS    = [n.strip() for n in (Config.ALLOWED_NUMBERS or "").split(",") if n.strip()]
GOOGLE_CALENDAR_ID = Config.GOOGLE_CALENDAR_ID
TZ_ALMATY          = datetime.timezone(datetime.timedelta(hours=5))

greenAPI = API.GreenApi(ID_INSTANCE, API_TOKEN_INSTANCE)
app      = Flask(__name__)

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
_booking_lock = threading.Lock()

# ---------------------------------------------------------------------------
# БАЗА ДАННЫХ И CALENDAR MANAGER
# ---------------------------------------------------------------------------
# ... (Класс DBManager оставляем без изменений, он у тебя отличный) ...

class GoogleCalendarManager:
    def __init__(self):
        self._service = None
        self._lock    = threading.Lock()

    def _get_service(self):
        if self._service is None:
            with self._lock:
                if self._service is None:
                    # ИСПРАВЛЕНО: Правильный вызов файла из конфига
                    creds = service_account.Credentials.from_service_account_file(
                        Config.CREDENTIALS_FILE,
                        scopes=["https://www.googleapis.com/auth/calendar"]
                    )
                    self._service = build("calendar", "v3", credentials=creds)
        return self._service

    # ... (Остальные методы календаря остаются прежними)

calendar_mgr = GoogleCalendarManager()
# ... (Остальной код бота оставляем как есть)

if __name__ == "__main__":
    if not ID_INSTANCE or not API_TOKEN_INSTANCE:
        raise ValueError("Не заданы ID_INSTANCE или API_TOKEN_INSTANCE в .env!")
    app.run(port=5001, host="0.0.0.0")