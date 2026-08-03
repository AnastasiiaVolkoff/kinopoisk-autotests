# Автотесты для Кинопоиск (UI + API)

Проект автоматизации тестирования веб-версии [Кинопоиск](https://www.kinopoisk.ru) и его публичного API (kinopoisk.dev).
Основан на ручных тест-кейсах из [финальной работы по ручному тестированию](https://testersqa.yonote.ru/doc/kinonpoisk-test-plan-H4xSeJK4xV).

## Структура проекта

- `config.py` — загрузка переменных окружения
- `pages/` — Page Object Model для UI
- `api/` — клиент для API
- `tests/test_ui.py` — UI тесты (5+)
- `tests/test_api.py` — API тесты (5+)
- `conftest.py` — фикстуры (driver, etc.)

## Установка и запуск

1. Клонировать репозиторий:
   ```bash
   git clone https://github.com/ваш_аккаунт/kinopoisk_autotests.git
   cd kinopoisk_autotests