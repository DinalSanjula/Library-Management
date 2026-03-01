@echo off
setlocal

REM Activate virtual environment if present
if exist .venv\Scripts\activate.bat (
  call .venv\Scripts\activate.bat
) else (
  echo No virtual environment found. Running with system Python.
)

:menu
cls

echo Library Management - One-click runner
 echo -------------------------------
 echo 1) Run CLI (interactive)
 echo 2) Run Web UI (Flask)
 echo 3) Run Demo (non-interactive)
 echo 4) Exit

echo.
set /p choice=Enter choice (1-4): 

if "%choice%"=="1" goto run_cli
if "%choice%"=="2" goto run_web
if "%choice%"=="3" goto run_demo
if "%choice%"=="4" goto end

echo Invalid choice. Press any key to try again...
pause >nul
goto menu

:run_cli
python app.py
pause
goto menu

:run_web
python webapp.py
pause
goto menu

:run_demo
python demo.py
pause
goto menu

:end
endlocal
