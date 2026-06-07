from datetime import datetime, date
from src.storage import load_sessions


def format_duration(minutes):
    if minutes is None:
        return "в процессе"
    h = int(minutes // 60)
    m = int(minutes % 60)
    if h > 0:
        return f"{h}ч {m}м"
    return f"{m}м"


def report_today():
    """Отчёт за сегодня."""
    sessions = load_sessions()
    today = date.today().isoformat()
    today_sessions = [s for s in sessions if s['start'].startswith(today)]

    total = sum(s['duration_min'] or 0 for s in today_sessions)
    lines = [f"# Отчёт за {today}\n"]
    lines.append(f"Всего сессий: {len(today_sessions)} | Итого: {format_duration(total)}\n")
    lines.append("| # | Задача | Начало | Конец | Время |")
    lines.append("|---|--------|--------|-------|-------|")
    for s in today_sessions:
        start = s['start'][11:16]
        end = s['end'][11:16] if s['end'] else "—"
        dur = format_duration(s['duration_min'])
        lines.append(f"| {s['id']} | {s['task']} | {start} | {end} | {dur} |")

    return "\n".join(lines)
