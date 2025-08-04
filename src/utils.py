# Вспомогательные функции
import json
from pathlib import Path
from typing import List, Dict, Any
from datetime import datetime

def save_to_json(data: List[Dict[str, Any]], filename: str) -> None:
    """
    Сохраняет данные в JSON файл с обработкой ошибок
    """
    try:
        path = Path('data') / filename
        path.parent.mkdir(exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except (IOError, json.JSONEncodeError) as e:
        raise RuntimeError(f"Ошибка сохранения файла: {str(e)}")

def generate_filename(date: str, keywords: List[str] = None) -> str:
    """
    Генерирует имя файла по шаблону: дата_ключевые_слова.json
    """
    filename_parts = [date]
    if keywords:
        filename_parts.extend(keywords)
    return '_'.join(filename_parts) + '.json'

def validate_date(date_str: str) -> bool:
    """
    Проверяет формат даты (YYYY-MM-DD)
    """
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False