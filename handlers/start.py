from telegram import Update
from telegram.ext import ContextTypes
from keyboards import get_main_menu_keyboard

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /start"""
    welcome_text = """🐱 *Добро пожаловать в Know your cat!*
    
Я помогу вам понять вашего нового пушистого друга!
    
Выберите тему:"""
    
    await update.message.reply_text(
        text=welcome_text,
        reply_markup=get_main_menu_keyboard(),
        parse_mode='Markdown'
    )