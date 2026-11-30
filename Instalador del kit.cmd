@echo off
rem Instalador del kit. Abre la ventana con Windows PowerShell 5.1, sin pedir administrador.
rem Con /verificar solo comprueba que todo esta en su lugar y que la ventana carga, sin abrirla.
rem Este archivo usa solo caracteres ASCII: cmd lee las tildes segun la pagina de codigos.
setlocal
set "KIT=%~dp0"
set "PS=%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe"
set "INSTALADOR=%KIT%04_Recursos_Reutilizables\Codigo\Instalador_del_kit\instalador.ps1"
if exist "%KIT%Recursos\Herramientas\Instalador\instalador.ps1" set "INSTALADOR=%KIT%Recursos\Herramientas\Instalador\instalador.ps1"
set "VERIFICAR="
if /i "%~1"=="/verificar" set "VERIFICAR=1"

if not exist "%PS%" (
  echo No se encontro Windows PowerShell 5.1 en "%PS%".
  echo El instalador lo necesita; viene con Windows 10 y 11.
  goto :fallo
)
if not exist "%INSTALADOR%" (
  echo El kit no esta completo: falta "%INSTALADOR%".
  echo Copie de nuevo la carpeta completa del kit y vuelva a abrir este archivo.
  goto :fallo
)

rem La ventana se carga primero con la consola a la vista: si algo falla, aqui se ve.
"%PS%" -NoProfile -ExecutionPolicy Bypass -STA -File "%INSTALADOR%" -SoloCargar
if errorlevel 1 (
  echo.
  echo La ventana del instalador no se pudo cargar. Revise el mensaje de arriba.
  goto :fallo
)
if defined VERIFICAR (
  echo Todo en su lugar: el instalador puede abrirse.
  exit /b 0
)

start "" "%PS%" -NoProfile -ExecutionPolicy Bypass -STA -WindowStyle Hidden -File "%INSTALADOR%"
exit /b 0

:fallo
if not defined VERIFICAR pause
exit /b 1
