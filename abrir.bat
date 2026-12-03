@echo off
setlocal
cd /d "%~dp0"

set "PORT=8766"
set "URL=http://127.0.0.1:%PORT%/index.html"

curl.exe -s --max-time 2 -o NUL "%URL%"
if not errorlevel 1 (
  echo Servidor ya activo. Abriendo %URL%
  start "" "%URL%"
  exit /b 0
)

set "PY="
where python >nul 2>&1
if not errorlevel 1 set "PY=python"
if not defined PY (
  where py >nul 2>&1
  if not errorlevel 1 set "PY=py -3"
)
if not defined PY (
  echo No encontre Python instalado.
  echo Instala Python o arranca manualmente: python -m http.server %PORT%
  pause
  exit /b 1
)

echo Arrancando servidor en %URL%
echo Camara: usa CAMERA ON y el boton SW para elegir la webcam.
echo Cierra la ventana del servidor para liberar el puerto %PORT%.
start "rut-server" /MIN %PY% "servidor.py" --no-open

set /a TRIES=0
:wait
curl.exe -s --max-time 1 -o NUL "%URL%"
if not errorlevel 1 goto ready
set /a TRIES+=1
if %TRIES% GEQ 30 (
  echo No se pudo arrancar el servidor.
  pause
  exit /b 1
)
ping -n 2 127.0.0.1 >nul
goto wait

:ready
start "" "%URL%"
endlocal
exit /b 0
