@echo off
setlocal enabledelayedexpansion
cd /d "%~dp0"
call "%~dp0_findnode.cmd" || goto :nonode
echo.
echo   ==========================================================
echo    SHIP AN UPDATE
echo    Players get it next time they open launcher.html.
echo   ==========================================================
echo.
set "NOTES="
set /p "NOTES=What changed? (short description): "
if "!NOTES!"=="" set "NOTES=update"
echo.
"%NODEEXE%" ship.js "!NOTES!"
if errorlevel 1 goto :failed
echo.
echo   Done. Everyone is on the new version from now on.
goto :end
:failed
echo.
echo   NOTHING was published. The reason is printed above - paste it to Claude.
echo   If it mentions setup, run "5 - First time setup.cmd" first.
goto :end
:nonode
echo   Could not find Node.js. Tell Claude "node is missing".
:end
echo.
pause
