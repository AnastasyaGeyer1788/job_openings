from datetime import datetime  # Это критически важный импорт
import argparse
import logging
from .fetcher import HHVacancyFetcher
from .utils import save_to_json, generate_filename, validate_date

def configure_parser() -> argparse.ArgumentParser:
    """
    Настройка парсера аргументов командной строки
    """
    parser = argparse.ArgumentParser(
        description='Сбор вакансий с hh.ru за указанную дату'
    )
    parser.add_argument(
        '-d', '--date',
        default=datetime.now().strftime('%Y-%m-%d'),
        help='Дата в формате YYYY-MM-DD (по умолчанию сегодня)'
    )
    parser.add_argument(
        '-i', '--include',
        nargs='+',
        help='Ключевые слова для поиска (через пробел)'
    )
    parser.add_argument(
        '-e', '--exclude',
        nargs='+',
        help='Ключевые слова для исключения (через пробел)'
    )
    return parser

def main():
    """
    Точка входа в приложение
    """
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )

    try:
        parser = configure_parser()
        args = parser.parse_args()

        if not validate_date(args.date):
            logging.error("Некорректный формат даты. Используйте YYYY-MM-DD")
            return

        fetcher = HHVacancyFetcher()
        vacancies = fetcher.fetch_vacancies(
            date=args.date,
            include_keywords=args.include,
            exclude_keywords=args.exclude
        )

        filename = generate_filename(args.date, args.include)
        save_to_json(vacancies, filename)

        logging.info(f"Успешно сохранено {len(vacancies)} вакансий в {filename}")

    except Exception as e:
        logging.error(f"Ошибка выполнения: {str(e)}", exc_info=True)

if __name__ == '__main__':
    main()