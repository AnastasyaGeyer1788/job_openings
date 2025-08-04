# Основной класс HHVacancyFetcher
# Импорт необходимых библиотек
import requests  # Для работы с HTTP-запросами
from typing import List, Optional, Dict, Any  # Для аннотации типов
from datetime import datetime  # Для работы с датами
from .exceptions import APIError, InvalidResponseError  # Кастомные исключения проекта

# Класс для получения вакансий с hh.ru через API
class HHVacancyFetcher:
    """Класс для работы с API hh.ru"""

    # Базовый URL API hh.ru
    BASE_URL = 'https://api.hh.ru/vacancies'

    # Количество вакансий на одной странице по умолчанию
    DEFAULT_PER_PAGE = 100

    # Максимальное количество страниц для защиты от бесконечных запросов
    MAX_PAGES = 20

    # Конструктор класса
    def __init__(self):
        # Создаем сессию для выполнения запросов
        self.session = requests.Session()
        # Устанавливаем заголовок User-Agent для идентификации
        self.session.headers.update({'User-Agent': 'HHVacancyFetcher/1.0'})

    # Основной метод получения вакансий
    def fetch_vacancies(
            self,
            date: str,  # Дата в формате YYYY-MM-DD
            include_keywords: Optional[List[str]] = None,  # Список ключевых слов для поиска
            exclude_keywords: Optional[List[str]] = None,  # Список ключевых слов для исключения
            per_page: int = DEFAULT_PER_PAGE  # Количество вакансий на странице
    ) -> List[Dict[str, Any]]:  # Возвращает список словарей с вакансиями
        """Основной метод получения вакансий"""
        # Проверяем корректность формата даты
        if not self._validate_date(date):
            raise ValueError("Некорректный формат даты. Используйте YYYY-MM-DD")

        # Формируем параметры запроса
        params = self._build_params(date, include_keywords, per_page)
        # Получаем все вакансии постранично
        vacancies = self._fetch_all_pages(params)

        # Применяем фильтрацию по исключающим ключевым словам
        if exclude_keywords:
            vacancies = self._filter_vacancies(vacancies, exclude_keywords)

        # Форматируем каждую вакансию и возвращаем результат
        return [self._format_vacancy(v) for v in vacancies]

    # Метод для формирования параметров запроса
    def _build_params(self, date: str, keywords: Optional[List[str]], per_page: int) -> Dict:
        """Формирует параметры запроса"""
        # Базовые параметры запроса
        params = {
            'date_from': f'{date}T00:00:00',  # Начало периода
            'date_to': f'{date}T23:59:59',    # Конец периода
            'per_page': per_page,             # Количество на странице
            'page': 0                         # Номер страницы
        }

        # Если есть ключевые слова, добавляем их в параметры поиска
        if keywords:
            # Объединяем слова через AND и заключаем каждое в кавычки
            params['text'] = ' AND '.join(f'"{word}"' for word in keywords)

        return params

    # Метод для получения всех страниц с вакансиями
    def _fetch_all_pages(self, params: Dict) -> List[Dict]:
        """Получает все страницы результатов"""
        vacancies = []  # Список для хранения всех вакансий

        # Цикл по страницам (не более MAX_PAGES)
        for _ in range(self.MAX_PAGES):
            try:
                # Выполняем GET-запрос к API
                response = self.session.get(self.BASE_URL, params=params)
                # Проверяем статус ответа
                response.raise_for_status()
                # Парсим JSON-ответ
                data = response.json()

                # Проверяем наличие поля 'items' в ответе
                if 'items' not in data:
                    raise InvalidResponseError("Отсутствует поле 'items' в ответе")

                # Добавляем вакансии текущей страницы в общий список
                vacancies.extend(data['items'])

                # Если достигли последней страницы, прерываем цикл
                if params['page'] >= data.get('pages', 1) - 1:
                    break

                # Увеличиваем номер страницы для следующего запроса
                params['page'] += 1

            # Обрабатываем ошибки запросов
            except requests.exceptions.RequestException as e:
                raise APIError(f"Ошибка API: {str(e)}")

        return vacancies

    # Метод для фильтрации вакансий по ключевым словам
    def _filter_vacancies(self, vacancies: List[Dict], exclude_keywords: List[str]) -> List[Dict]:
        """Фильтрация вакансий по ключевым словам"""
        # Приводим исключающие слова к нижнему регистру
        exclude_lower = [word.lower() for word in exclude_keywords]
        # Возвращаем только вакансии, не содержащие исключающих слов
        return [
            v for v in vacancies
            if not any(
                keyword in v.get('name', '').lower() or  # Поиск в названии
                keyword in v.get('description', '').lower()  # Поиск в описании
                for keyword in exclude_lower
            )
        ]

    # Метод для валидации формата даты
    def _validate_date(self, date: str) -> bool:
        """Проверяет корректность формата даты"""
        try:
            # Пробуем распарсить дату
            datetime.strptime(date, '%Y-%m-%d')
            return True
        except ValueError:
            return False

    # Метод для форматирования данных вакансии
    def _format_vacancy(self, vacancy: Dict) -> Dict[str, Any]:
        """Форматирует данные вакансии для вывода"""
        salary = vacancy.get('salary')  # Получаем информацию о зарплате
        return {
            'name': vacancy.get('name'),  # Название вакансии
            'salary_from': salary.get('from') if salary else None,  # Зарплата "от"
            'salary_to': salary.get('to') if salary else None,  # Зарплата "до"
            'url': vacancy.get('alternate_url'),  # Ссылка на вакансию
            'employer': vacancy.get('employer', {}).get('name')  # Название работодателя
        }