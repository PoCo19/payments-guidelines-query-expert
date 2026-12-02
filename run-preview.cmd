@echo off
setlocal
cd /d "%~dp0"
set "previewPython=%~dp0.venv\Scripts\python.exe"
if not exist "%previewPython%" set "previewPython=%~dp0..\..\.venv\Scripts\python.exe"
if not exist "%previewPython%" (
  echo Python environment not found. See PREVIEW.md.
  exit /b 1
)
if not exist "config.json" (
  echo Preview configuration missing. See PREVIEW.md. Do not use the original configuration.
  exit /b 1
)
echo Research Desk preview: http://127.0.0.1:8766
echo Separate preview data. Keep this window open; Ctrl+C stops this preview.
"%previewPython%" -B -X utf8 app.py serve --config config.json --port 8766
exit /b %errorlevel%
