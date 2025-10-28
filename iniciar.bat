@echo off
echo ========================================
echo WhatsApp Woaba Agent - Iniciando
echo ========================================
echo.

REM Verificar se o ambiente virtual existe
if not exist venv\Scripts\activate.bat (
    echo ERRO: Ambiente virtual nao encontrado!
    echo Execute: instalar.bat primeiro
    pause
    exit /b 1
)

REM Ativar ambiente virtual
call venv\Scripts\activate.bat

REM Verificar se o arquivo .env existe
if not exist .env (
    echo AVISO: Arquivo .env nao encontrado!
    echo Configure suas credenciais no arquivo .env antes de continuar
    pause
    exit /b 1
)

REM Iniciar o servidor
echo Servidor iniciando em http://localhost:5000
echo Pressione Ctrl+C para parar o servidor
echo.
python app.py

