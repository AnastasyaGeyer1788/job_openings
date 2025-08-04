# Job Openings Parser

![Python](https://img.shields.io/badge/python-3.7+-blue.svg)

Парсер вакансий с hh.ru за указанную дату

## 📦 Установка

```bash
git clone https://github.com/ваш-логин/job_openings.git
cd job_openings
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 🚀 Использование

```bash
python -m src.cli --date 2023-12-15 -i "Python" -e "Senior"
```

## 🛠 Технологии
- Python 3.7+
- requests
- pytest

## 📂 Структура проекта
```
project/
├── src/          # Исходный код
├── tests/        # Тесты
├── data/         # Результаты парсинга
└── logs/         # Логи приложения
```

## 🤝 Как помочь проекту
1. Форкните репозиторий
2. Создайте ветку (`git checkout -b feature/AmazingFeature`)
3. Сделайте коммит (`git commit -m 'Add some AmazingFeature'`)
4. Запушьте (`git push origin feature/AmazingFeature`)
5. Откройте Pull Request
