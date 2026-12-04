@echo off
setlocal
cd /d "%~dp0"
where uv >nul 2>nul || (echo Nedostaje uv. Pogledajte UPUTE-HR.md & goto fail)
where npm >nul 2>nul || (echo Nedostaje Node.js. Pogledajte UPUTE-HR.md & goto fail)
if not exist ".env" (
  copy ".env.example" ".env" >nul
  echo Unesite OpenRouter API kljuc u .env, spremite datoteku i ponovno pokrenite.
  notepad ".env"
  exit /b 0
)
uv sync
if errorlevel 1 goto fail
pushd frontend
call npm ci
if errorlevel 1 (popd & goto fail)
popd
start "AI vijece - backend" cmd /k "uv run python -m backend.main"
start "AI vijece - frontend" cmd /k "cd /d frontend && npm run dev -- --host localhost --strictPort"
echo Otvorite http://localhost:5173 kada se oba servera pokrenu.
start "" "http://localhost:5173"
exit /b 0
:fail
echo Pokretanje nije uspjelo. Provjerite poruku iznad.
pause
exit /b 1
