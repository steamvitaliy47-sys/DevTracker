@echo off
chcp 65001 >nul
cd /d "D:\(A) MY Projects\DevTracker"
echo --- start ---
python tracker.py start "Тестирую DevTracker"
echo --- status ---
python tracker.py status
echo --- stop ---
python tracker.py stop
echo --- log ---
python tracker.py log
echo --- report ---
python tracker.py report
