"""
Обработчики меню для Know Your Cat Bot
Главный обработчик всех callback-кнопок и навигации
"""

import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes

from keyboards import get_main_menu_keyboard, get_back_button
from data import get_section, get_article, get_section_menu

# Настройка логирования
logger = logging.getLogger(__name__)

# Кэш для хранения состояния пользователей (опционально)
user_states = {}

async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Главный обработчик всех callback-кнопок
    Формат callback_data:
    - "раздел:статья" - для показа статьи (first_days:safe_space)
    - "раздел:menu" - для показа меню раздела (first_days:menu)
    - "back:цель" - для кнопки назад (back:main, back:first_days)
    - "search:тип" - для поиска (пока не реализовано)
    """
    query = update.callback_query
    await query.answer()  # Убираем "часики" на кнопке
    
    callback_data = query.data
    
    try:
        # Логируем нажатие кнопки
        user = query.from_user
        logger.info(f"👤 {user.first_name} (@{user.username}) нажал: {callback_data}")
        
        # Разбираем callback_data
        if callback_data.startswith('back:'):
            await handle_back(update, context, callback_data)
        
        elif callback_data.startswith('search:'):
            await handle_search(update, context, callback_data)
        
        elif ':' in callback_data:
            await show_content(update, context, callback_data)
        
        else:
            await query.edit_message_text(
                text="Ошибка обработки команды. Используйте меню.",
                parse_mode='Markdown'
            )
            
    except Exception as e:
        logger.error(f"❌ Ошибка в handle_callback: {e}")
        await query.edit_message_text(
            text="Произошла ошибка при обработке запроса 😿\nПопробуйте еще раз или используйте /start",
            parse_mode='Markdown'
        )

async def show_content(update: Update, context: ContextTypes.DEFAULT_TYPE, callback_data: str):
    """
    Показать контент: меню раздела или статью
    """
    query = update.callback_query
    section_name, content_key = callback_data.split(':', 1)
    
    # Получаем модуль раздела
    section_module = get_section(section_name)
    if not section_module:
        await query.edit_message_text(
            text=f"Раздел '{section_name}' не найден или не загружен 😿",
            parse_mode='Markdown'
        )
        return
    
    # Если запрошено меню раздела
    if content_key == 'menu':
        await show_section_menu(update, context, section_name, section_module)
    
    # Если запрошена статья
    else:
        await show_article(update, context, section_name, content_key, section_module)

async def show_section_menu(update: Update, context: ContextTypes.DEFAULT_TYPE, 
                           section_name: str, section_module):
    """
    Показать меню раздела с подпунктами
    """
    query = update.callback_query
    
    # Получаем данные меню из модуля
    menu_data = None
    if hasattr(section_module, 'get_menu'):
        menu_data = section_module.get_menu()
    elif hasattr(section_module, 'ARTICLES'):
        menu_data = section_module.ARTICLES.get('menu', {})
    
    if not menu_data:
        # Если меню нет в модуле, создаем базовое
        menu_data = {
            'title': f"Раздел: {section_name}",
            'text': "Выберите тему:",
            'type': 'menu'
        }
    
    # Получаем клавиатуру раздела
    keyboard = None
    if hasattr(section_module, 'get_keyboard'):
        keyboard = section_module.get_keyboard()
    
    if not keyboard:
        # Если клавиатуры нет, создаем кнопку назад
        keyboard = get_back_button('main')
    
    # Отправляем меню
    await query.edit_message_text(
        text=f"**{menu_data['title']}**\n\n{menu_data.get('text', '')}",
        reply_markup=keyboard,
        parse_mode='Markdown'
    )

async def show_article(update: Update, context: ContextTypes.DEFAULT_TYPE,
                      section_name: str, article_key: str, section_module):
    """
    Показать статью с картинкой (если есть)
    """
    query = update.callback_query
    
    # Получаем статью
    article = None
    if hasattr(section_module, 'get_article'):
        article = section_module.get_article(article_key)
    elif hasattr(section_module, 'ARTICLES'):
        article = section_module.ARTICLES.get(article_key, {})
    
    if not article:
        await query.edit_message_text(
            text=f"Статья '{article_key}' не найдена в разделе '{section_name}' 😿",
            parse_mode='Markdown'
        )
        return
    
    # Подготавливаем текст статьи
    article_title = article.get('title', 'Без названия')
    article_text = article.get('text', 'Текст статьи отсутствует')
    image_filename = article.get('image')
    
    # Полный текст для отправки
    full_text = f"**{article_title}**\n\n{article_text}"
    
    # Проверяем длину текста (ограничение Telegram)
    if len(full_text) > 4000:
        # Разбиваем текст на части если слишком длинный
        await send_long_article(update, context, full_text, section_name)
        return
    
    # Проверяем наличие картинки
    image_path = None
    if image_filename:
        # Пробуем разные пути к изображению
        possible_paths = [
            f"assets/images/{section_name}/{image_filename}",
            f"assets/images/{image_filename}",
            image_filename
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                image_path = path
                break
    
    # Отправляем статью с картинкой или без
    try:
        if image_path and os.path.exists(image_path):
            # Отправляем с картинкой
            with open(image_path, 'rb') as photo:
                await context.bot.send_photo(
                    chat_id=query.message.chat_id,
                    photo=photo,
                    caption=full_text,
                    parse_mode='Markdown'
                )
            await query.message.delete()  # Удаляем предыдущее сообщение
            
        else:
            # Отправляем без картинки
            if image_filename:
                # Если картинка указана, но не найдена
                full_text += f"\n\n⚠️ *Изображение не найдено: {image_filename}*"
            
            await query.edit_message_text(
                text=full_text,
                parse_mode='Markdown'
            )
    
    except Exception as e:
        logger.error(f"❌ Ошибка при отправке статьи: {e}")
        await query.edit_message_text(
            text=f"**{article_title}**\n\n{article_text}",
            parse_mode='Markdown'
        )
    
    # Добавляем кнопку "Назад" после статьи
    await add_back_button(update, context, section_name)

async def send_long_article(update: Update, context: ContextTypes.DEFAULT_TYPE,
                           long_text: str, section_name: str):
    """
    Отправка длинной статьи частями
    """
    query = update.callback_query
    
    # Разбиваем текст на части по 4000 символов
    parts = []
    while len(long_text) > 4000:
        # Находим последний перенос строки или точку перед лимитом
        split_pos = long_text[:4000].rfind('\n\n')
        if split_pos == -1:
            split_pos = long_text[:4000].rfind('. ')
            if split_pos == -1:
                split_pos = 3999
        
        parts.append(long_text[:split_pos + 1])
        long_text = long_text[split_pos + 1:]
    
    parts.append(long_text)
    
    # Отправляем первую часть
    await query.edit_message_text(
        text=parts[0] + f"\n\n📄 *Часть 1 из {len(parts)}*",
        parse_mode='Markdown'
    )
    
    # Отправляем остальные части
    for i, part in enumerate(parts[1:], 2):
        await context.bot.send_message(
            chat_id=query.message.chat_id,
            text=part + f"\n\n📄 *Часть {i} из {len(parts)}*",
            parse_mode='Markdown'
        )
    
    # Добавляем кнопку "Назад" после последней части
    await add_back_button(update, context, section_name)

async def add_back_button(update: Update, context: ContextTypes.DEFAULT_TYPE, section_name: str):
    """
    Добавить кнопку "Назад" после статьи
    """
    query = update.callback_query
    
    # Создаем кнопку "Назад" в меню раздела
    keyboard = InlineKeyboardMarkup([[
        InlineKeyboardButton("🔙 Назад к меню раздела", callback_data=f'{section_name}:menu')
    ]])
    
    await context.bot.send_message(
        chat_id=query.message.chat_id,
        text="_",
        reply_markup=keyboard
    )

async def handle_back(update: Update, context: ContextTypes.DEFAULT_TYPE, callback_data: str):
    """
    Обработка кнопки "Назад"
    """
    query = update.callback_query
    _, destination = callback_data.split(':', 1)
    
    # Возврат в главное меню
    if destination == 'main':
        await query.edit_message_text(
            text="🐱 *Know Your Cat Bot*\n\nВыберите раздел:",
            reply_markup=get_main_menu_keyboard(),
            parse_mode='Markdown'
        )
    
    # Возврат в меню раздела
    else:
        section_module = get_section(destination)
        if section_module:
            await show_section_menu(update, context, destination, section_module)
        else:
            # Если раздел не найден, возвращаем в главное меню
            await query.edit_message_text(
                text="🐱 *Know Your Cat Bot*\n\nВыберите раздел:",
                reply_markup=get_main_menu_keyboard(),
                parse_mode='Markdown'
            )

async def handle_search(update: Update, context: ContextTypes.DEFAULT_TYPE, callback_data: str):
    """
    Обработка поиска (заглушка для будущей реализации)
    """
    query = update.callback_query
    _, search_type = callback_data.split(':', 1)
    
    # Временное сообщение
    await query.edit_message_text(
        text="🔍 *Поиск по базе знаний*\n\n"
             "Эта функция находится в разработке.\n"
             "Пока используйте меню для навигации.",
        reply_markup=get_back_button('main'),
        parse_mode='Markdown'
    )

# Функции для экспорта (чтобы можно было импортировать из handlers)
__all__ = [
    'handle_callback',
    'show_article',
    'show_section_menu',
    'handle_back',
]