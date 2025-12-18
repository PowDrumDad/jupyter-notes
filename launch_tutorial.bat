@echo off
REM ============================================================================
REM  Code & Cuisine Tutorial Launcher
REM  This script launches a specific episode as a standalone web application
REM  using Voila.
REM ============================================================================

echo.
echo  Welcome to the Code & Cuisine Tutorial Series!
echo ===============================================
echo.

REM --- Prompt for Episode Number ---
set /p EPISODE_NUM="Enter the episode number to launch (1-11): "

REM --- Validate Input ---
if not defined EPISODE_NUM (
    echo Invalid input. Please enter a number.
    pause
    exit /b
)

REM --- Format Episode Number ---
REM Add leading zero if number is less than 10
if %EPISODE_NUM% LSS 10 (
    set FILENAME=0%EPISODE_NUM%
) else (
    set FILENAME=%EPISODE_NUM%
)

REM --- Find Notebook File ---
REM This is a bit tricky because the full name is needed. We'll find it.
set "notebook_path="
for /f "delims=" %%F in ('dir /b /s "code-cuisine-tutorial\episodes\%FILENAME%_*.ipynb"') do (
    set "notebook_path=%%F"
)

if not defined notebook_path (
    echo Episode %EPISODE_NUM% not found. Please check the number and try again.
    pause
    exit /b
)

echo.
echo Launching Episode %EPISODE_NUM%...
echo Please wait for the server to start. Your web browser will open automatically.
echo.

REM --- Activate Virtual Environment and Launch Voila ---
call .\.venv\Scripts\activate.bat
voila "%notebook_path%" --no-browser

echo.
echo Tutorial server has been shut down.
pause
