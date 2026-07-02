#!/bin/bash

# 快速启动脚本

echo "🎻 启动小提琴商城..."
echo ""

# 启动后端
cd backend
python3 app.py &
BACKEND_PID=$!
echo "✅ 后端已启动 (PID: $BACKEND_PID)"
echo "   地址: http://localhost:5000"
echo ""

# 等待后端启动
sleep 2

# 启动前端
cd ../frontend
echo "✅ 前端页面:"
echo "   主页: http://localhost:8000"
echo "   管理后台: http://localhost:8000/admin.html"
echo ""
echo "按 Ctrl+C 停止所有服务"
echo ""

python3 -m http.server 8000

# 清理
kill $BACKEND_PID 2>/dev/null
