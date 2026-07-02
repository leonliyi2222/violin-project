#!/bin/bash

echo "========================================"
echo "小提琴商城 - 一键部署脚本"
echo "========================================"
echo ""

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 未安装，请先安装Python3"
    exit 1
fi

echo "✅ Python3 已安装"

# 创建虚拟环境（可选）
read -p "是否创建Python虚拟环境？(y/n): " use_venv
if [ "$use_venv" = "y" ]; then
    echo "📦 创建虚拟环境..."
    python3 -m venv venv
    source venv/bin/activate
    echo "✅ 虚拟环境已激活"
fi

# 安装依赖
echo ""
echo "📦 安装Python依赖包..."
cd backend
pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ 依赖安装成功"
else
    echo "❌ 依赖安装失败"
    exit 1
fi

# 创建必要目录
echo ""
echo "📁 创建必要目录..."
mkdir -p uploads
mkdir -p static
echo "✅ 目录创建完成"

# 初始化数据库
echo ""
echo "🗄️  初始化数据库..."
python3 << EOF
from app import app, db
with app.app_context():
    db.create_all()
    print("数据库初始化完成")
EOF

echo ""
echo "========================================"
echo "✅ 部署完成！"
echo "========================================"
echo ""
echo "启动说明："
echo "1. 后端服务器："
echo "   cd backend"
echo "   python app.py"
echo "   访问地址: http://localhost:5000"
echo ""
echo "2. 前端页面："
echo "   cd frontend"
echo "   python -m http.server 8000"
echo "   访问地址: http://localhost:8000"
echo ""
echo "3. 管理后台："
echo "   访问地址: http://localhost:8000/admin.html"
echo ""
echo "========================================"

# 询问是否立即启动
read -p "是否立即启动后端服务器？(y/n): " start_now
if [ "$start_now" = "y" ]; then
    echo ""
    echo "🚀 启动后端服务器..."
    python app.py
fi
