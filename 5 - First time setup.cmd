@echo off
setlocal enabledelayedexpansion
cd /d "%~dp0"
call "%~dp0_findnode.cmd" || goto :nonode
echo.
echo   ==========================================================
echo    ONE-TIME SETUP
echo   ==========================================================
echo.
echo   First make an EMPTY PUBLIC repo named "lanternfall" at github.com/new
echo     - tick Public
echo     - do NOT add a README, .gitignore or licence
echo.
pause
set "GHUSER="
set /p "GHUSER=Your GitHub username: "
if "!GHUSER!"=="" goto :end
"%NODEEXE%" ship.js setup "!GHUSER!" lanternfall
if errorlevel 1 goto :failed
echo.
echo   Setup done. Now run "4 - Ship.cmd" once, then send people launcher.html.
goto :end
:failed
echo   Setup failed. The reason is printed above - paste it to Claude.
goto :end
:nonode
echo   Could not find Node.js. Tell Claude "node is missing".
:end
echo.
pause
