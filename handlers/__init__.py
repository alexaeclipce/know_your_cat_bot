"""
Пакет handlers - обработчики команд и callback-ов для бота
"""

# Импортируем все обработчики для удобного доступа
from .start import start_command
from .menu_handlers import handle_callback, show_article, handle_back

# Список всех доступных обработчиков (для импорта через *)
__all__ = [
    'start_command',
    'handle_callback',
    'show_article',
    'handle_back',
]

# Описание пакета
__version__ = '1.0.0'
__author__ = 'Know your cat bot'
__description__ = 'Обработчики для Telegram бота-помощника по уходу за котами'