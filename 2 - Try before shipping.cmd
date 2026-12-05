@echo off
setlocal
cd /d "%~dp0"
call "%~dp0_findnode.cmd" || goto :nonode
echo.
echo   Building exactly what players would get. Sends nothing.
echo.
"%NODEEXE%" ship.js --local "trying it out"
if errorlevel 1 goto :failed
start "" "%~dp0dist\lanternfall.html"
goto :end
:failed
echo.
echo   The build was refused. The reason is printed above - paste it to Claude.
goto :end
:nonode
echo   Could not find Node.js. Tell Claude "node is missing".
:end
echo.
pause
