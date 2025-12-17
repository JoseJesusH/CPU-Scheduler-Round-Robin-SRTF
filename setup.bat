@echo off
REM Script de instalación para CPU Scheduler (Windows)

echo ==============================================
echo   CPU Scheduler - Instalación
echo ==============================================
echo.

REM Verificar Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python no está instalado
    echo Por favor instala Python 3.8 o superior
    pause
    exit /b 1
)

echo OK: Python encontrado
python --version

REM Verificar pip
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: pip no está instalado
    pause
    exit /b 1
)

echo OK: pip encontrado

REM Crear entorno virtual (opcional)
set /p crear_venv="¿Deseas crear un entorno virtual? (s/n): "
if /i "%crear_venv%"=="s" (
    echo.
    echo Creando entorno virtual...
    python -m venv venv
    
    if %errorlevel% equ 0 (
        echo OK: Entorno virtual creado
        echo.
        echo Para activarlo: venv\Scripts\activate
        echo.
        set /p activar="¿Activar ahora? (s/n): "
        
        if /i "!activar!"=="s" (
            call venv\Scripts\activate.bat
            echo OK: Entorno virtual activado
        )
    ) else (
        echo Error al crear entorno virtual
        pause
        exit /b 1
    )
)

REM Instalar dependencias
echo.
echo Instalando dependencias...
pip install -r requirements.txt

if %errorlevel% equ 0 (
    echo OK: Dependencias instaladas correctamente
) else (
    echo Error al instalar dependencias
    pause
    exit /b 1
)

REM Crear directorios
echo.
echo Creando estructura de directorios...
if not exist resultados mkdir resultados
echo OK: Directorio 'resultados' creado

echo.
echo ==============================================
echo   Instalación completada exitosamente
echo ==============================================
echo.
echo Para ejecutar el programa:
echo   python main.py
echo.
echo Para más información, consulta README.md
echo.
pause
