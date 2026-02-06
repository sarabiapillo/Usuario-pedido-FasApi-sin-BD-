@echo off
echo Iniciando microservicios FastAPI...
echo.

REM Navegar a la carpeta
cd /d "C:\Users\juan_\OneDrive\Documentos\App Web\6N sofware\Taller\UsuarioCompras2\fastapi-clean-architecture"

REM Verificar que el entorno virtual existe
if not exist "venv" (
    echo Creando entorno virtual...
    python -m venv venv
    call venv\Scripts\activate.bat
    pip install fastapi uvicorn pydantic
) else (
    call venv\Scripts\activate.bat
)

echo.
echo ========================================
echo INICIANDO MICROSERVICIOS...
echo ========================================
echo.

REM Abrir terminal para Usuarios (puerto 8001)
start "Microservicio Usuarios - Puerto 8001" cmd /k "cd /d %CD% && call venv\Scripts\activate.bat && python main_user.py"

REM Esperar 2 segundos
timeout /t 2 /nobreak >nul

REM Abrir terminal para Pedidos (puerto 8002)
start "Microservicio Pedidos - Puerto 8002" cmd /k "cd /d %CD% && call venv\Scripts\activate.bat && python main_order.py"

echo.
echo ========================================
echo  Microservicios iniciados!
echo ========================================
echo.
echo Puertos abiertos:
echo • Usuarios: http://localhost:8001
echo • Pedidos:  http://localhost:8002
echo.
echo Presiona cualquier tecla para abrir en navegador...
pause >nul

REM Abrir navegador con los servicios
start http://localhost:8001
start http://localhost:8002