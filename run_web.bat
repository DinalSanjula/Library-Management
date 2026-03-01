@echo off
if exist .venv\Scripts\activate.bat (
  call .venv\Scripts\activate.bat
) else (
  echo No virtual environment found. Running with system Python.
)

echo Starting Web UI (Flask)...
python webapp.py
pause
