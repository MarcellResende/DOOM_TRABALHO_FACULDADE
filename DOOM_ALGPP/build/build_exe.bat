@echo off
REM ============================================================
REM build_exe.bat
REM Prepara e gera doom.exe a partir de main.py usando PyInstaller.
REM Saida: DOOM_ALGPP\doom.exe
REM ============================================================

setlocal

set "BUILD_DIR=%~dp0"
set "DEST_DIR=%BUILD_DIR%.."
set "PYI_WORK=%BUILD_DIR%build_pyinstaller"

echo.
echo Instalando dependencias...
python -m pip install --upgrade pip
python -m pip install -r "%BUILD_DIR%requirements.txt"
if errorlevel 1 goto erro

echo.
echo Empacotando doom.exe...
python -m PyInstaller ^
    --noconfirm ^
    --clean ^
    --onefile ^
    --console ^
    --name doom ^
    --add-data "%BUILD_DIR%scripts;scripts" ^
    --add-data "%BUILD_DIR%docs;docs" ^
    --distpath "%DEST_DIR%" ^
    --workpath "%PYI_WORK%" ^
    --specpath "%PYI_WORK%" ^
    "%BUILD_DIR%main.py"
if errorlevel 1 goto erro

echo.
echo doom.exe gerado em: %DEST_DIR%\doom.exe
echo Scripts .algpp e docs foram incluidos como dados do executavel.
goto fim

:erro
echo.
echo ERRO ao gerar doom.exe.
exit /b 1

:fim
endlocal
