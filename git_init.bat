@echo off
cd /d "D:\(A) MY Projects\DevTracker"
"C:\Program Files\Git\cmd\git.exe" init
"C:\Program Files\Git\cmd\git.exe" config user.name vital
"C:\Program Files\Git\cmd\git.exe" config user.email vital@devtracker.local
"C:\Program Files\Git\cmd\git.exe" add .
"C:\Program Files\Git\cmd\git.exe" status
"C:\Program Files\Git\cmd\git.exe" commit -m "init: initial project structure"
echo DONE
