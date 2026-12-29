@echo off
cd /d C:\Users\mochi\earn\predbot\python
set CT_API_KEY=ct_sk_mqfugscvqimydyisg5h3tqzotpuis2bhunsyu6tecvu2mjurteta
set RACE_COMMIT8=4f4c26e4
:loop
python main.py >> C:\Users\mochi\earn\predbot\bot.log 2>&1
timeout /t 30 /nobreak > nul
goto loop
