# DevTracker 🕐

CLI-утилита для учёта рабочего времени разработчика.

## Возможности
- `start` — начать сессию с описанием задачи
- `stop`  — завершить текущую сессию
- `status` — показать текущую активную сессию
- `report` — отчёт за день/неделю в Markdown
- `log`   — история всех сессий

## Использование
```bash
python tracker.py start "Работаю над авторизацией"
python tracker.py stop
python tracker.py status
python tracker.py report --today
python tracker.py log
```

## Структура проекта
```
DevTracker/
├── src/
│   ├── tracker.py     # Основная логика
│   ├── storage.py     # Работа с JSON-хранилищем
│   └── report.py      # Генерация отчётов
├── data/
│   └── sessions.json  # База данных сессий
├── tests/
│   └── test_tracker.py
├── tracker.py         # Точка входа
└── README.md
```

## Требования
- Python 3.8+
- Нет внешних зависимостей (только стандартная библиотека)
