@echo off
setlocal EnableDelayedExpansion

echo 正在配置静默运行环境...

:: 1. 寻找 python.exe
for /f "tokens=*" %%i in ('where python 2^>nul') do (
    set "PythonPath=%%i"
    goto :Found
)
for /f "tokens=*" %%i in ('where py 2^>nul') do (
    set "PythonPath=%%i"
    goto :Found
)
:NotFound
echo [错误] 没找到 Python，请确保已安装 Python。
pause
exit /b

:Found
:: 2. 关键步骤：把 python.exe 替换为 pythonw.exe (这是无窗口版的 Python)
set "PythonWPath=!PythonPath:python.exe=pythonw.exe!"

:: 如果是通过 py.exe 找到的，可能需要特殊处理，这里假设标准安装
if not exist "!PythonWPath!" (
    echo [警告] 没找到同目录的 pythonw.exe，尝试直接使用 pythonw 命令...
    set "PythonWPath=pythonw"
)

set "CurrentDir=%~dp0"
set "ScriptPath=%CurrentDir%convert_tool.py"

echo 正在更新注册表...

:: 覆盖之前的设置
reg add "HKEY_CLASSES_ROOT\*\shell\ExtractGoogleAI" /ve /d "Extract Google AI Chat" /f
reg add "HKEY_CLASSES_ROOT\*\shell\ExtractGoogleAI" /v "Icon" /d "notepad.exe" /f

:: 使用 pythonw 运行
reg add "HKEY_CLASSES_ROOT\*\shell\ExtractGoogleAI\command" /ve /d "\"!PythonWPath!\" \"%ScriptPath%\" \"%%1\"" /f

echo.
echo ==========================================
echo  静默版安装完成！
echo  现在右键点击文件，不会再有黑框了。
echo  处理完成后会弹出一个小窗口提示成功。
echo ==========================================
pause