@echo off
chcp 65001 > nul
echo ========================================
echo 小提琴商城 - Windows部署脚本
echo ========================================
echo.

REM 检查Python是否安装
python --version > nul 2>&1
if errorlevel 1 (
    echo ❌ Python未安装，请先安装Python
    pause
    exit /b 1
)

echo ✅ Python已安装
echo.

REM 保存当前目录
set ROOT_DIR=%CD%

REM 安装依赖
echo 📦 安装Python依赖包...
cd "%ROOT_DIR%\backend"
pip install -r requirements.txt

if errorlevel 1 (
    echo ❌ 依赖安装失败
    pause
    exit /b 1
)

echo ✅ 依赖安装成功
echo.

REM 创建必要目录
echo 📁 创建必要目录...
if not exist "uploads" mkdir uploads
if not exist "static" mkdir static
echo ✅ 目录创建完成
echo.

REM 初始化数据库
echo 🗄️ 初始化数据库...
python -c "from app import app, db; app.app_context().push(); db.create_all(); print('数据库初始化完成')"
echo.

echo ========================================
echo ✅ 部署完成！
echo ========================================
echo.
echo 启动说明：
echo 1. 后端服务器：
echo    cd backend
echo    python app.py
echo    访问地址: http://localhost:5000
echo.
echo 2. 前端页面（新开命令行窗口）：
echo    cd frontend
echo    python -m http.server 8000
echo    访问地址: http://localhost:8000
echo.
echo 3. 管理后台：
echo    访问地址: http://localhost:8000/admin.html
echo.
echo ========================================
echo.

set /p start="是否立即启动后端服务器？(Y/N): "
if /i "%start%"=="Y" (
    echo.
    echo 🚀 启动后端服务器...
    python app.py
) else (
    echo.
    echo 请手动执行以下命令启动服务：
    echo 后端: cd backend ^&^& python app.py
    echo 前端: cd frontend ^&^& python -m http.server 8000
)

pause
