# Автотесты для Кинопоиск (UI + API)

Автотесты для Кинопоиск
Автоматизация тестирования веб-версии Кинопоиска и его публичного API (kinopoisk.dev).

Проект выполнен в рамках дипломной работы по курсу «Автоматизация тестирования».
В нём реализованы UI-тесты (5 сценариев) и API-тесты (8 сценариев) на основе ручных тест-кейсов, составленных в финальной работе.

📌 Зачем это нужно
Проверить, что ключевые функции Кинопоиска работают стабильно:
поиск фильмов,
страница фильма,
плеер,

API-методы (поиск, получение фильмов, сезоны).
Автоматизировать регрессионное тестирование, чтобы быстро находить ошибки после изменений.
Продемонстрировать навыки построения фреймворка с использованием Page Object Model, Pytest, Allure, Selenium и Requests.

🧰 Технологии
Инструмент	Назначение
Python 3.10+	Язык программирования
Selenium WebDriver	Управление браузером для UI-тестов
Requests	HTTP-клиент для API-тестов
Pytest	Тестовый фреймворк (запуск, маркеры, фикстуры)
Allure	Генерация детальных отчётов о тестировании
Page Object Model	Структурирование UI-кода
webdriver-manager	Автоматическая загрузка драйверов браузера

📁 Структура проекта
text
kinopoisk_autotests/
├── .env.example              # Шаблон переменных окружения
├── .gitignore                # Исключаемые файлы (venv, кэш, .env)
├── README.md
├── requirements.txt          # Зависимости проекта
├── pytest.ini                # Маркеры для pytest (ui, api, smoke)
├── conftest.py               # Фикстуры (драйвер, закрытие баннера)
├── config.py                 # Загрузка настроек из .env
├── api/
│   └── kinopoisk_api.py      # Клиент для работы с API
├── pages/                    # Page Object'ы
│   ├── base_page.py          # Базовый класс (ожидания, клики)
│   ├── main_page.py          # Главная страница (поиск)
│   ├── search_page.py        # Страница результатов поиска
│   ├── film_page.py          # Страница фильма
│   └── player_page.py        # Страница плеера
├── tests/
│   ├── test_ui.py            # UI-тесты (5 шт.)
│   └── test_api.py           # API-тесты (8 шт.)
└── utils/                    # (опционально) вспомогательные утилиты

⚙️ Установка и запуск
1. Клонировать репозиторий
bash
git clone https://github.com/ваш_логин/kinopoisk_autotests.git
cd kinopoisk_autotests
2. Создать виртуальное окружение
bash
python -m venv venv
source venv/bin/activate      # для Linux/Mac
# или
venv\Scripts\activate         # для Windows
3. Установить зависимости
bash
pip install -r requirements.txt
4. Настроить переменные окружения
Скопируйте .env.example в .env:

bash
cp .env.example .env
Откройте .env и заполните:

env
BASE_URL=https://www.kinopoisk.ru
API_BASE_URL=https://api.kinopoisk.dev
API_TOKEN=ваш_токен_от_@kinopoiskdev_bot
BROWSER=chrome
HEADLESS=false
API-токен можно получить у бота @kinopoiskdev_bot в Telegram (бесплатно, 200 запросов в сутки).

🧪 Запуск тестов
Все три режима запуска
Команда	Что делает
pytest -m ui -v	Только UI-тесты (5 шт.)
pytest -m api -v	Только API-тесты (8 шт.)
pytest -v	Все тесты (UI + API)
С генерацией Allure-отчёта
bash
pytest --alluredir=allure-results
allure serve allure-results

📋 Список тестов
UI-тесты (5 шт.)
Тест	Описание
test_search_by_exact_name	Поиск по точному названию «Аватар»
test_search_by_partial_name	Поиск по части названия «Ава»
test_search_by_nonexistent_name	Поиск по несуществующему запросу (проверка сообщения)
test_film_page_data	Проверка названия и года на странице фильма
test_trailer_launch	Запуск трейлера и проверка загрузки плеера
API-тесты (8 шт.)
Тест	Тип	Статус
test_search_by_keyword	Позитивный	✅ PASS
test_get_movie_by_id	Позитивный	✅ PASS
test_get_seasons	Позитивный	✅ PASS
test_invalid_token	Негативный (ожидается 401)	✅ PASS
test_missing_query	Негативный (баг)	⚠️ XFAIL (известный баг)
test_invalid_id_format	Негативный (ID=abc)	✅ PASS
test_zero_id	Негативный (ID=0)	✅ PASS
test_negative_id	Негативный (ID=-5)	✅ PASS
test_limit_zero	Негативный (limit=0)	✅ PASS
Тест test_missing_query помечен как xfail (ожидаемый провал), потому что API возвращает 200 вместо 400 — это известный дефект, задокументированный в ручном тестировании.

🐞 Выявленные дефекты
В ходе тестирования обнаружены следующие баги:

ID	Описание	Серьёзность
BUG-API-01	API возвращает 200 OK при неверном токене (вместо 401)	Исправлен (теперь 401)
BUG-API-02	API возвращает 200 OK при отсутствии параметра query (вместо 400)	Не исправлен (xfail)
Подробнее — в отчёте по ручному тестированию.

📊 Отчётность
Все тесты проходят стабильно (проверено многократно).
Код соответствует PEP8 (проверено через flake8).
Все методы снабжены docstring и аннотациями типов.
Вместо time.sleep() используются явные ожидания (WebDriverWait).
Чувствительные данные вынесены в .env (не закоммичены).