@echo off
setlocal

echo [SOC Observability Engine V2] Starting up...

REM 1. Clone stable SigNoz backend
if not exist "signoz" (
    echo [SOC Observability Engine V2] Cloning SigNoz backend repository...  
    git clone --depth 1 --branch v0.111.0 https://github.com/SigNoz/signoz.git      
) else (
    echo [SOC Observability Engine V2] SigNoz repository already exists.
)

REM 2. Start SigNoz Backend via Docker
echo [SOC Observability Engine V2] Starting SigNoz Observability Backend...
pushd signoz\deploy\docker\clickhouse-setup
docker compose up -d
popd

REM 3. Setup Python Virtual Environment
if not exist "venv" (
    echo [SOC Observability Engine V2] Creating Python virtual environment...
    python -m venv venv
)

echo [SOC Observability Engine V2] Activating virtual environment... 
call venv\Scripts\activate.bat

REM 4. Install dependencies
echo [SOC Observability Engine V2] Installing dependencies...        
pip install -r requirements.txt

REM 5. Set PYTHONPATH
set PYTHONPATH=%cd%

REM 6. Wait for OpenTelemetry Collector to be healthy
echo [SOC Observability Engine V2] Waiting for OpenTelemetry Collector (port 4317)...
set max_retries=15
set retry_count=0

:wait_loop
powershell -Command "try { $socket = New-Object System.Net.Sockets.TcpClient('localhost', 4317); $socket.Close(); exit 0 } catch { exit 1 }"
if %errorlevel%==0 (
    echo [SOC Observability Engine V2] OpenTelemetry Collector is ready!
    goto proceed
)

set /a retry_count+=1
if %retry_count% geq %max_retries% (
    echo [SOC Observability Engine V2] WARNING: Collector timeout reached. Proceeding anyway...
    goto proceed
)

timeout /t 2 /nobreak >nul
goto wait_loop

:proceed
REM 7. Launch Orchestrator and Streamlit in parallel
echo [SOC Observability Engine V2] Launching Streamlit Dashboard...  
start "Streamlit Dashboard" cmd /c "venv\Scripts\activate.bat && streamlit run dashboard\app.py"

echo [SOC Observability Engine V2] Launching SOC Orchestrator...     
python app\orchestrator.py

endlocal
