@echo off
reg delete "HKEY_CLASSES_ROOT\*\shell\ExtractGoogleAI" /f
echo 已清理乱码菜单。
pause