# Тесты для HHVacancyFetcher
import pytest
from unittest.mock import patch, MagicMock
from src.fetcher import HHVacancyFetcher
from src.exceptions import APIError

class TestHHVacancyFetcher:
    @patch('requests.Session.get')
    def test_fetch_vacancies_success(self, mock_get):
        """Тест успешного получения вакансий"""
        mock_response = MagicMock()
        mock_response.json.return_value = {
            'items': [{'name': 'Python Developer'}],
            'pages': 1
        }
        mock_get.return_value = mock_response

        fetcher = HHVacancyFetcher()
        result = fetcher.fetch_vacancies('2023-01-01')

        assert len(result) == 1
        assert result[0]['name'] == 'Python Developer'

    @patch('requests.Session.get')
    def test_fetch_vacancies_api_error(self, mock_get):
        """Тест обработки ошибки API"""
        mock_get.side_effect = Exception("API error")

        fetcher = HHVacancyFetcher()

        with pytest.raises(APIError):
            fetcher.fetch_vacancies('2023-01-01')