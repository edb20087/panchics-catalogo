@echo off
chcp 65001 >nul
title Publicar actualización de catálogo — Panchics S.A
color 0A

echo.
echo  ╔══════════════════════════════════════════════════╗
echo  ║   Publicar actualización de catálogo             ║
echo  ║   Panchics S.A                                   ║
echo  ╚══════════════════════════════════════════════════╝
echo.

REM ── verificar que productos.xlsx esté en esta carpeta ─────────────────────
if not exist "%~dp0productos.xlsx" (
    echo  ERROR: no se encontró productos.xlsx en esta carpeta.
    echo  Copialo aqui antes de ejecutar este script.
    echo.
    pause
    exit /b 1
)

REM ── pedir nota opcional ────────────────────────────────────────────────────
echo  Escribi una nota breve sobre los cambios ^(o Enter para omitir^):
set /p NOTA=  Nota: 

echo.
echo  Generando version.json...
python "%~dp0generar_version.py" "%NOTA%"
if errorlevel 1 (
    echo  ERROR al generar version.json
    pause
    exit /b 1
)

REM ── subir a GitHub ─────────────────────────────────────────────────────────
echo  Subiendo a GitHub...
cd /d "%~dp0"

git add productos.xlsx version.json
if errorlevel 1 ( echo  ERROR en git add & pause & exit /b 1 )

REM armar mensaje de commit
if "%NOTA%"=="" (
    set MSG=Actualizar catálogo
) else (
    set MSG=Actualizar catálogo: %NOTA%
)

git commit -m "%MSG%"
if errorlevel 1 (
    echo.
    echo  No habia cambios para commitear ^(el archivo puede ser igual al anterior^).
    pause
    exit /b 0
)

git push
if errorlevel 1 ( echo  ERROR en git push & pause & exit /b 1 )

echo.
echo  ════════════════════════════════════════════════════
echo   ✔  Catalogo publicado correctamente en GitHub.
echo      Los clientes veran la actualizacion al abrir
echo      el programa.
echo  ════════════════════════════════════════════════════
echo.
pause
