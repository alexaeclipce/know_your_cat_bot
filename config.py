import os
from dotenv import load_dotenv

load_dotenv()  # Загружаем переменные из .env файла

TOKEN = os.getenv('TOKEN')  # Токен бота

# Настройки
MAX_MESSAGE_LENGTH = 4000  # Максимальная длина сообщения в Telegram