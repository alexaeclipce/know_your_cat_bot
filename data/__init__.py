"""
Пакет data - все текстовые материалы для бота
Здесь хранятся статьи, меню и контент всех разделов
"""

import importlib
import os

# Словарь для хранения загруженных модулей разделов
_loaded_modules = {}

# Список всех доступных разделов
AVAILABLE_SECTIONS = [
    'first_days',    # Первые дни дома
    'care',          # Основы ухода
    'nutrition',     # Питание
    'behavior',      # Поведение
    'health',        # Здоровье
    'hygiene',       # Гигиена
    'multi_cat',     # Мультикошачье хозяйство
    'facts',         # Интересные факты
    'emergency',     # Скорая помощь
]

def load_section(section_name):
    """
    Динамически загружает модуль раздела по имени
    
    Args:
        section_name (str): Имя раздела (например, 'first_days')
    
    Returns:
        module: Загруженный модуль или None если ошибка
    """
    try:
        if section_name in _loaded_modules:
            return _loaded_modules[section_name]
        
        module = importlib.import_module(f'.{section_name}', package='data')
        _loaded_modules[section_name] = module
        
        print(f"✅ Загружен раздел: {section_name}")
        return module
        
    except ImportError as e:
        print(f"⚠️ Ошибка загрузки раздела {section_name}: {e}")
        return None

def load_all_sections():
    """Загружает все доступные разделы"""
    for section in AVAILABLE_SECTIONS:
        load_section(section)
    
    print(f"📚 Всего загружено разделов: {len(_loaded_modules)}/{len(AVAILABLE_SECTIONS)}")

def get_section(section_name):
    """
    Получить загруженный модуль раздела
    
    Args:
        section_name (str): Имя раздела
    
    Returns:
        module: Модуль раздела или None
    """
    return _loaded_modules.get(section_name)

def get_article(section_name, article_key):
    """
    Удобная функция для получения статьи из любого раздела
    
    Args:
        section_name (str): Имя раздела
        article_key (str): Ключ статьи
    
    Returns:
        dict: Данные статьи или None
    """
    module = get_section(section_name)
    if not module:
        return None
    
    # Проверяем, есть ли функция get_article в модуле
    if hasattr(module, 'get_article'):
        return module.get_article(article_key)
    
    # Или ищем в ARTICLES
    if hasattr(module, 'ARTICLES'):
        return module.ARTICLES.get(article_key)
    
    return None

def list_sections():
    """Список всех загруженных разделов"""
    return list(_loaded_modules.keys())

# Автоматически загружаем все разделы при импорте пакета
load_all_sections()

# Экспортируем для удобного импорта
__all__ = [
    'load_section',
    'get_section',
    'get_article',
    'list_sections',
    'AVAILABLE_SECTIONS',
    'load_all_sections',
]

__version__ = '1.0.0'
__author__ = 'CatHelper Bot'
__description__ = 'База знаний по уходу за котами'