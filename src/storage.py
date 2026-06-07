import json
import os
from datetime import datetime

DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', 'sessions.json')


def load_sessions():
    """Загрузить все сессии из файла."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_sessions(sessions):
    """Сохранить сессии в файл."""
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(sessions, f, ensure_ascii=False, indent=2)


def get_active_session(sessions):
    """Найти активную (незавершённую) сессию."""
    for s in sessions:
        if s.get('end') is None:
            return s
    return None


def start_session(task: str) -> dict:
    """Начать новую сессию."""
    sessions = load_sessions()
    active = get_active_session(sessions)
    if active:
        raise RuntimeError(f"Уже есть активная сессия: '{active['task']}' (с {active['start']})")

    session = {
        'id': len(sessions) + 1,
        'task': task,
        'start': datetime.now().isoformat(timespec='seconds'),
        'end': None,
        'duration_min': None,
    }
    sessions.append(session)
    save_sessions(sessions)
    return session


def stop_session() -> dict:
    """Завершить активную сессию."""
    sessions = load_sessions()
    active = get_active_session(sessions)
    if not active:
        raise RuntimeError("Нет активной сессии.")

    end_time = datetime.now()
    start_time = datetime.fromisoformat(active['start'])
    duration = round((end_time - start_time).total_seconds() / 60, 1)

    active['end'] = end_time.isoformat(timespec='seconds')
    active['duration_min'] = duration
    save_sessions(sessions)
    return active
