@echo off
echo ================================
echo   Compilando datframe a .exe
echo ================================
echo.

REM Activar entorno virtual si existe
if exist .venv\Scripts\activate.bat (
    echo Activando entorno virtual...
    call .venv\Scripts\activate.bat
) else (
    echo ADVERTENCIA: No se encontro .venv, usando Python global
)

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no esta instalado o no esta en el PATH
    pause
    exit /b 1
)

echo [1/4] Instalando dependencias...
python -m pip install --upgrade pip
pip install -r requirements.txt

echo.
echo [2/4] Limpiando builds anteriores...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist datframe.spec del datframe.spec

echo.
echo [3/4] Compilando con PyInstaller...
python -m PyInstaller --onefile --windowed --name=datframe --icon=logo.ico --add-data "logo.ico;." datframe.py

echo.
echo [4/4] Verificando resultado...
if exist "dist\datframe.exe" (
    echo.
    echo ================================
    echo   COMPILACION EXITOSA!
    echo ================================
    echo.
    echo El archivo datframe.exe se encuentra en la carpeta "dist"
    echo.
    explorer dist
) else (
    echo.
    echo ================================
    echo   ERROR EN LA COMPILACION
    echo ================================
    echo.
    echo Revisa los mensajes de error arriba
)

echo.
pause
