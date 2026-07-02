# 欧洲小提琴商城 - 完整电商系统

专业的小提琴电商平台，支持产品展示、购物车、订单管理、视频演示和客户联系功能。

## 功能特性

### 前端功能
- ✅ 响应式设计，支持手机和电脑访问
- ✅ 商品分类浏览（欧洲小提琴、国内名师、配件、工具）
- ✅ 商品详情展示（含视频演示区域）
- ✅ 购物车功能（添加、删除、修改数量）
- ✅ 订单结算
- ✅ 联系我们表单
- ✅ 现代化UI设计

### 后端功能
- ✅ RESTful API接口
- ✅ SQLite数据库存储
- ✅ 商品管理（增删改查）
- ✅ 订单管理
- ✅ 客户留言管理
- ✅ 文件上传功能
- ✅ CORS跨域支持

## 技术栈

**前端:**
- React 18
- 纯CSS样式（无需构建工具）
- Fetch API

**后端:**
- Python 3
- Flask框架
- SQLAlchemy ORM
- SQLite数据库

## 快速开始

### 1. 安装Python依赖

```bash
cd backend
pip install -r requirements.txt
```

### 2. 启动后端服务器

```bash
cd backend
python app.py
```

后端将在 `http://localhost:5000` 启动

### 3. 启动前端

使用任何HTTP服务器打开前端HTML文件，例如：

```bash
cd frontend
python -m http.server 8000
```

或使用VS Code的Live Server插件

前端将在 `http://localhost:8000` 启动

## 目录结构

```
violin-shop/
├── backend/
│   ├── app.py              # 主应用文件
│   ├── requirements.txt    # Python依赖
│   ├── uploads/           # 上传文件目录
│   └── violin_shop.db     # SQLite数据库（自动生成）
├── frontend/
│   └── index.html         # 前端单页应用
└── README.md              # 本文件
```

## API接口文档

### 商品相关

#### 获取所有商品
```
GET /api/products
Query参数: ?category=欧洲小提琴 (可选)
```

#### 获取单个商品
```
GET /api/products/<id>
```

#### 创建商品
```
POST /api/products
Body: {
  "name": "商品名称",
  "category": "欧洲小提琴",
  "price": 58000,
  "description": "商品描述",
  "image_url": "图片链接",
  "video_url": "视频链接",
  "stock": 10
}
```

#### 更新商品
```
PUT /api/products/<id>
Body: { 要更新的字段 }
```

#### 删除商品
```
DELETE /api/products/<id>
```

### 订单相关

#### 创建订单
```
POST /api/orders
Body: {
  "customer_name": "客户姓名",
  "customer_email": "email@example.com",
  "customer_phone": "电话",
  "address": "地址",
  "total_amount": 58000,
  "payment_method": "alipay",
  "items": [
    {
      "product_id": 1,
      "quantity": 1,
      "price": 58000
    }
  ]
}
```

#### 获取所有订单
```
GET /api/orders
```

#### 获取单个订单
```
GET /api/orders/<id>
```

#### 更新订单状态
```
PUT /api/orders/<id>/status
Body: { "status": "paid" }
状态: pending, paid, shipped, completed
```

### 联系相关

#### 提交联系表单
```
POST /api/contact
Body: {
  "name": "姓名",
  "email": "email@example.com",
  "phone": "电话",
  "message": "留言内容"
}
```

#### 获取所有留言
```
GET /api/contacts
```

#### 标记为已回复
```
PUT /api/contacts/<id>/reply
```

### 文件上传

```
POST /api/upload
Content-Type: multipart/form-data
Body: file字段包含文件
返回: { "url": "/uploads/文件名", "message": "上传成功" }
```

## 后台管理

### 使用Python脚本管理数据

```python
from app import app, db, Product

with app.app_context():
    # 添加新商品
    product = Product(
        name="新小提琴",
        category="欧洲小提琴",
        price=68000,
        description="描述",
        stock=5
    )
    db.session.add(product)
    db.session.commit()
    
    # 查询所有商品
    products = Product.query.all()
    for p in products:
        print(f"{p.id}: {p.name} - ¥{p.price}")
    
    # 更新商品
    product = Product.query.get(1)
    product.price = 60000
    db.session.commit()
    
    # 删除商品
    product = Product.query.get(1)
    db.session.delete(product)
    db.session.commit()
```

### 使用API工具（如Postman）

你可以使用Postman或curl直接调用API接口进行管理。

## 支付功能集成

当前系统创建订单后需要手动联系完成支付。如需集成在线支付，可以：

### 支付宝集成
1. 注册支付宝开放平台账号
2. 创建应用获取AppID和密钥
3. 安装 `pip install alipay-sdk-python`
4. 在订单创建后生成支付链接

### 微信支付集成
1. 注册微信商户平台
2. 获取商户号和API密钥
3. 安装 `pip install wechatpy`
4. 实现支付回调接口

### PayPal集成
1. 注册PayPal开发者账号
2. 获取Client ID和Secret
3. 使用PayPal SDK集成

## 视频功能说明

当前视频展示为占位符。支持两种方式：

### 方式1：上传到服务器
```python
# 上传视频文件
POST /api/upload
# 获得URL后更新商品
PUT /api/products/<id>
Body: { "video_url": "/uploads/video.mp4" }
```

### 方式2：使用第三方平台
- 优酷：获取嵌入代码
- B站：获取嵌入代码
- YouTube：获取embed链接

在商品的video_url字段存储嵌入链接。

## 部署到生产环境

### 使用Gunicorn部署后端

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### 使用Nginx反向代理

```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        root /path/to/frontend;
        try_files $uri $uri/ /index.html;
    }
    
    location /api {
        proxy_pass http://localhost:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
    
    location /uploads {
        proxy_pass http://localhost:5000;
    }
}
```

### 使用Docker部署

创建 `Dockerfile`:

```dockerfile
FROM python:3.9
WORKDIR /app
COPY backend/requirements.txt .
RUN pip install -r requirements.txt
COPY backend/ .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

## 数据库备份

```bash
# 备份数据库
cp backend/violin_shop.db backup/violin_shop_$(date +%Y%m%d).db

# 恢复数据库
cp backup/violin_shop_20260128.db backend/violin_shop.db
```

## 常见问题

### 1. CORS错误
确保后端已安装Flask-CORS并正确配置。

### 2. 数据库不存在
首次运行时会自动创建数据库和示例数据。

### 3. 上传文件失败
检查uploads目录是否存在且有写入权限。

### 4. 端口被占用
修改app.py中的端口号：`app.run(port=5001)`

## 示例数据

系统首次启动时会自动创建8个示例商品：
- 2个欧洲小提琴
- 2个国内名师作品
- 2个配件
- 2个工具

## 许可证

此项目为商业项目，请根据实际情况添加许可证信息。

## 联系方式

如有问题或需要技术支持，请通过网站"联系我们"功能留言。
