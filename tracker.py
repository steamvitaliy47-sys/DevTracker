import sys
import os

# Принудительно UTF-8 на Windows
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

from src.storage import start_session, stop_session, load_sessions, get_active_session
from src.report import report_today, format_duration


def cmd_start(args):
    if not args:
        print("Использование: tracker.py start <описание задачи>")
        sys.exit(1)
    task = " ".join(args)
    session = start_session(task)
    print(f"[START] Сессия #{session['id']} начата: '{task}'")
    print(f"        Начало: {session['start']}")


def cmd_stop(_):
    session = stop_session()
    print(f"[STOP]  Сессия #{session['id']} завершена: '{session['task']}'")
    print(f"        Длительность: {format_duration(session['duration_min'])}")


def cmd_status(_):
    sessions = load_sessions()
    active = get_active_session(sessions)
    if active:
        from datetime import datetime
        elapsed = (datetime.now() - datetime.fromisoformat(active['start'])).total_seconds() / 60
        print(f"[ACTIVE] '{active['task']}'")
        print(f"         Идёт уже: {format_duration(elapsed)}")
    else:
        print("[IDLE] Нет активных сессий.")


def cmd_log(_):
    sessions = load_sessions()
    if not sessions:
        print("Сессий пока нет.")
        return
    print(f"{'#':<4} {'Задача':<35} {'Начало':<20} {'Длит.'}")
    print("-" * 70)
    for s in sessions[-20:]:
        dur = format_duration(s['duration_min'])
        print(f"{s['id']:<4} {s['task'][:34]:<35} {s['start']:<20} {dur}")


def cmd_report(args):
    print(report_today())


COMMANDS = {
    'start': cmd_start,
    'stop': cmd_stop,
    'status': cmd_status,
    'log': cmd_log,
    'report': cmd_report,
}

if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        print("DevTracker — учёт рабочего времени")
        print("Команды: start | stop | status | log | report")
        sys.exit(0)
    COMMANDS[sys.argv[1]](sys.argv[2:])
