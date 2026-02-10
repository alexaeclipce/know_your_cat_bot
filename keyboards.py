from telegram import InlineKeyboardButton, InlineKeyboardMarkup

# Главное меню
def get_main_menu_keyboard():
    keyboard = [
        [InlineKeyboardButton("🏠 Первые дни дома", callback_data='first_days')],
        [InlineKeyboardButton("🧼 Основы ухода", callback_data='care')],
        [InlineKeyboardButton("🍗 Питание", callback_data='nutrition')],
        [InlineKeyboardButton("😸 Поведение", callback_data='behavior')],
        [InlineKeyboardButton("🏥 Здоровье", callback_data='health')],
        [InlineKeyboardButton("🛁 Гигиена", callback_data='hygiene')],
        [InlineKeyboardButton("🐈+🐈 Мультикот", callback_data='multi_cat')],
        [InlineKeyboardButton("🌀 Интересные факты", callback_data='facts')],
        [InlineKeyboardButton("🚨 Скорая помощь", callback_data='emergency')],
    ]
    return InlineKeyboardMarkup(keyboard)