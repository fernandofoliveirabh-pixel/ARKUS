@echo off
REM Script de setup para Windows - Arkus v2.0

title Arkus v2.0 - Setup

echo.
echo ================================================================
echo          ARKUS v2.0 - SETUP AUTOMATICO (WINDOWS)
echo ================================================================
echo.

REM Verificar Python
echo [1/4] Verificando Python...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo X Python nao encontrado!
    echo   Instale em: https://www.python.org
    pause
    exit /b 1
)
echo OK - Python encontrado
echo.

REM Instalar dependencias
echo [2/4] Instalando dependencias...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo X Erro ao instalar dependencias
    pause
    exit /b 1
)
echo OK - Dependencias instaladas
echo.

REM Setup do banco de dados
echo [3/4] Configurando banco de dados...
python setup_db.py
if %errorlevel% neq 0 (
    echo X Erro ao configurar banco de dados
    pause
    exit /b 1
)
echo OK - Banco configurado
echo.

REM Iniciar servidor
echo [4/4] Iniciando servidor FastAPI...
echo.
echo ================================================================
echo     Servidor iniciando em: http://localhost:8000
echo     Documentacao:          http://localhost:8000/api/docs
echo ================================================================
echo.
python -m uvicorn src.api.main:app --reload

pause
