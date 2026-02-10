"""
Раздел: Общие рекомендации по уходу
Содержит ВСЕ подразделы внутри одного файла
"""

# 1. СЛОВАРЬ со всеми статьями раздела
ARTICLES = {
    'safe_space': {  # ← Ключ статьи
        'title': '🛡️ Как обустроить безопасное пространство?',  # ← Заголовок
        'text': '''  # ← ЗДЕСЬ ПИШЕШЬ ТЕКСТ СТАТЬИ!
**БЕЗОПАСНЫЙ ДОМ ДЛЯ КОТЕНКА: ЧЕК-ЛИСТ**

1. **УБЕРИТЕ ОПАСНЫЕ ПРЕДМЕТЫ:**
   • Растения: лилии, диффенбахия — ядовиты!
   • Мелкие вещи: резинки, иголки
   • Химия: моющие средства, лекарства
   • Еда: шоколад, лук, виноград

2. **ЗАКРОЙТЕ ОПАСНЫЕ ЗОНЫ:**
   • Окна и балконы — только с сетками
   • Стиральные машины — проверяйте!
   • Щели за мебелью — заблокируйте

💡 **Совет:** Встаньте на колени и осмотрите квартиру с высоты кота.''',  # ← Конец текста
        'image': 'safe_space.jpg',
        'back_to': 'first_days',
    },
    
    'first_day': {
        'title': '📅 Что делать в первый день?',
        'text': '''  # ← А ЗДЕСЬ ТЕКСТ ДРУГОЙ СТАТЬИ
**ПЛАН ПЕРВОГО ДНЯ:**

1. **Привезли домой:**
   • Не вытаскивайте силой
   • Пусть выйдет сам
   • Отойдите и ждите

2. **Первые часы:**
   • Предложите воду
   • Покажите лоток
   • Не включайте громкую музыку

3. **Первая ночь:**
   • Кот может кричать — это нормально
   • Можно оставить ночник
   • Не будите, если спит

🐾 *Терпение — главное в первые дни!*''',
        'image': 'first_day.jpg',
        'back_to': 'first_days',
    }
}

# 2. КЛАВИАТУРА подменю (встроенная прямо в файл!)
def get_keyboard():
    """Возвращает клавиатуру для этого раздела"""
    from telegram import InlineKeyboardButton, InlineKeyboardMarkup
    
    keyboard = [
        [InlineKeyboardButton("🛡️ Безопасное пространство", callback_data='first_days:safe_space')],
        [InlineKeyboardButton("📅 Первый день", callback_data='first_days:first_day')],
        [InlineKeyboardButton("👶 Знакомство с детьми/животными", callback_data='first_days:kids_pets')],
        [InlineKeyboardButton("🐾 Приучить к когтеточке", callback_data='first_days:scratcher')],
        [InlineKeyboardButton("😨 Кот прячется — нормально?", callback_data='first_days:hiding')],
        [InlineKeyboardButton("🔙 В главное меню", callback_data='back:main')],
    ]
    return InlineKeyboardMarkup(keyboard)

# 3. ФУНКЦИИ для работы с разделом
def get_article(article_key):
    """Получить статью по ключу"""
    return ARTICLES.get(article_key)

def get_menu():
    """Получить данные меню раздела"""
    return ARTICLES['menu']

def has_article(article_key):
    """Проверить, есть ли статья"""
    return article_key in ARTICLES