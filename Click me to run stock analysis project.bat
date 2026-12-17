@echo off
echo Installing requirements (matplotlib)...
python -m pip install -q -r "%~dp0requirements.txt"
python "%~dp0Scripts\main.py"
pause
