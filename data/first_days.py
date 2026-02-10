"""
Раздел: Первые дни дома
Содержит ВСЕ подразделы внутри одного файла
"""

ARTICLES = {
    'menu': {
        'title': '🏠 Первые дни дома',
        'text': 'Адаптация котенка в новом доме. Выберите тему:',
        'type': 'menu',
    },
    
    'safe_space': {
        'title': '🛡️ Безопасное пространство',
        'text': 'Текст статьи о безопасном пространстве...',
        'image': 'safe_space.jpg',  # Файл в assets/images/first_days/
        'back_to': 'first_days',
    },
}

def get_keyboard():
    from telegram import InlineKeyboardButton, InlineKeyboardMarkup
    
    keyboard = [
        [InlineKeyboardButton("🛡️ Безопасное пространство", callback_data='first_days:safe_space')],
        [InlineKeyboardButton("📅 Первый день", callback_data='first_days:first_day')],
        [InlineKeyboardButton("🔙 В главное меню", callback_data='back:main')],
    ]
    return InlineKeyboardMarkup(keyboard)

def get_article(article_key):
    return ARTICLES.get(article_key)

def get_menu():
    return ARTICLES['menu']