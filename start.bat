@echo off
REM pet-agent-file 服务启动脚本 (Windows)
REM 用法: start.bat [dev^|prod]  默认 dev

cd /d "%~dp0"

if exist .venv\Scripts\activate.bat (
  call .venv\Scripts\activate.bat
) else if exist venv\Scripts\activate.bat (
  call venv\Scripts\activate.bat
)

set "PYTHONPATH=%CD%\src;%PYTHONPATH%"
if "%HOST%"=="" set "HOST=0.0.0.0"
if "%PORT%"=="" set "PORT=8000"
set "APP=pet_agent_file.main:app"

if "%1"=="prod" (
  echo [pet-agent-file] 启动生产模式 port=%PORT%
  python -m uvicorn %APP% --host %HOST% --port %PORT%
) else (
  echo [pet-agent-file] 启动开发模式 port=%PORT% --reload
  python -m uvicorn %APP% --reload --host %HOST% --port %PORT%
)
