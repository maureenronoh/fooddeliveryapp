@echo off
echo Starting Food Delivery App...
echo.

echo Starting Backend Server...
start "Backend" cmd /k "cd backend && python main.py"

echo Waiting for backend to start...
timeout /t 3 /nobreak > nul

echo Starting Frontend Server...
start "Frontend" cmd /k "cd frontend && set PORT=3001 && npm start"

echo.
echo Both servers are starting...
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3001
echo.
echo Press any key to exit...
pause > nul