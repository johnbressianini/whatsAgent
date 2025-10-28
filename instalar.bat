@echo off
echo ========================================
echo WhatsApp Woaba Agent - Instalacao
echo ========================================
echo.

REM Verificar Python
echo [1/4] Verificando Python...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERRO: Python nao esta instalado!
    echo.
    echo Baixe Python em: https://www.python.org/downloads/
    echo Durante a instalacao, marque "Add Python to PATH"
    pause
    exit /b 1
)
echo Python encontrado!
echo.

REM Criar ambiente virtual
echo [2/4] Criando ambiente virtual...
python -m venv venv
if %errorlevel% neq 0 (
    echo ERRO ao criar ambiente virtual
    pause
    exit /b 1
)
echo Ambiente virtual criado!
echo.

REM Ativar ambiente virtual e instalar dependencias
echo [3/4] Instalando dependencias...
call venv\Scripts\activate.bat
pip install --upgrade pip
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERRO ao instalar dependencias
    pause
    exit /b 1
)
echo Dependencias instaladas!
echo.

REM Criar arquivo .env
echo [4/4] Configurando arquivo .env...
if not exist .env (
    if exist .env.example (
        copy .env.example .env >nul
        echo Arquivo .env criado a partir do .env.example
    ) else (
        echo Arquivo .env.example nao encontrado
    )
) else (
    echo Arquivo .env ja existe
)
echo.

echo ========================================
echo Instalacao completa!
echo ========================================
echo.
echo PROXIMOS PASSOS:
echo 1. Edite o arquivo .env com suas credenciais
echo 2. Execute: .\venv\Scripts\activate.bat
echo 3. Execute: python app.py
echo.
echo Para ver o guia completo, abra: CONFIGURACAO.md
echo.
pause

