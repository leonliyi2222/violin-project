# 快速开始指南

## 文件说明

### 核心文件
- `backend/app.py` - Python后端主程序（Flask API）
- `backend/requirements.txt` - Python依赖包列表
- `frontend/index.html` - 用户前端页面
- `frontend/admin.html` - 管理后台页面

### 部署文件
- `deploy.sh` - Linux/Mac部署脚本
- `deploy.bat` - Windows部署脚本
- `start.sh` - 快速启动脚本（Linux/Mac）
- `Dockerfile` - Docker容器配置
- `docker-compose.yml` - Docker编排配置
- `nginx.conf` - Nginx生产环境配置

### 配置文件
- `config_example.py` - 配置示例（支付、邮件等）
- `README.md` - 完整文档

## 三种启动方式

### 方式1：传统部署（推荐新手）

**Windows用户：**
```cmd
双击运行 deploy.bat
```

**Linux/Mac用户：**
```bash
chmod +x deploy.sh
./deploy.sh
```

然后：
1. 后端：`cd backend && python app.py`
2. 前端：`cd frontend && python -m http.server 8000`
3. 访问：http://localhost:8000

### 方式2：一键启动（推荐）

**Linux/Mac用户：**
```bash
chmod +x start.sh
./start.sh
```

这会同时启动前后端服务。

### 方式3：Docker部署（推荐生产环境）

```bash
docker-compose up -d
```

访问：http://localhost

## 首次使用

1. **后端自动初始化**
   - 首次运行会自动创建数据库
   - 自动添加8个示例商品

2. **访问前台**
   - 地址：http://localhost:8000
   - 浏览商品、添加购物车、下单

3. **访问后台**
   - 地址：http://localhost:8000/admin.html
   - 管理商品、订单、留言

## 支付功能集成

### 当前状态
- 订单系统已完成
- 需要对接支付宝/微信/PayPal

### 集成步骤
1. 申请支付平台账号
2. 获取API密钥
3. 修改 `config_example.py` 为 `config.py`
4. 填入真实配置
5. 在 `app.py` 中添加支付回调处理

详见 README.md 的"支付功能集成"部分。

## 视频展示功能

### 方式1：上传到服务器
```bash
POST /api/upload
# 上传视频文件，获得URL
PUT /api/products/<id>
# 更新商品的video_url
```

### 方式2：使用第三方平台
- 上传到B站/优酷/YouTube
- 获取嵌入链接
- 填入商品的video_url字段

## 常用操作

### 添加商品
1. 访问管理后台
2. 点击"产品管理"
3. 点击"添加产品"
4. 填写信息并保存

### 处理订单
1. 访问管理后台
2. 点击"订单管理"
3. 查看订单详情
4. 更新订单状态

### 回复客户
1. 访问管理后台
2. 点击"客户留言"
3. 查看留言
4. 通过邮件回复客户
5. 标记为已回复

## 数据备份

```bash
# 备份数据库
cp backend/violin_shop.db backup/

# 备份上传文件
cp -r backend/uploads backup/
```

## 生产环境部署

### 使用Nginx + Gunicorn

1. 安装依赖：
```bash
pip install gunicorn
```

2. 启动后端：
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

3. 配置Nginx（使用提供的 nginx.conf）

4. 启动Nginx：
```bash
sudo nginx -s reload
```

### 域名配置
修改 nginx.conf 中的 `server_name` 为你的域名。

## 技术支持

如遇问题：
1. 查看 README.md 详细文档
2. 检查终端错误信息
3. 确认端口未被占用
4. 确认Python和依赖已正确安装

## 下一步

- [ ] 配置支付功能
- [ ] 上传真实商品图片
- [ ] 添加商品视频
- [ ] 测试订单流程
- [ ] 配置邮件通知
- [ ] 部署到生产服务器
