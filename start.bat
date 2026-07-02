@echo off
chcp 65001 > nul
echo 🎻 启动小提琴商城...
echo.

REM 保存当前目录
set ROOT_DIR=%CD%

REM 启动后端（在新窗口）
echo ✅ 启动后端服务器...
start "小提琴商城-后端" cmd /k "cd /d %ROOT_DIR%\backend && echo 后端服务器启动中... && python app.py"

REM 等待2秒
timeout /t 2 /nobreak > nul

REM 启动前端（在新窗口）
echo ✅ 启动前端服务器...
start "小提琴商城-前端" cmd /k "cd /d %ROOT_DIR%\frontend && echo 前端服务器启动中... && python -m http.server 8000"

echo.
echo ========================================
echo ✅ 服务已启动！
echo ========================================
echo.
echo 前台页面: http://localhost:8000
echo 管理后台: http://localhost:8000/admin.html
echo.
echo 关闭命令行窗口即可停止服务
echo ========================================

pause
