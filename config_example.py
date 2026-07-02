# 配置文件示例
# 复制此文件为 config.py 并填入实际配置

# 数据库配置
DATABASE_URI = 'sqlite:///violin_shop.db'

# 文件上传配置
UPLOAD_FOLDER = 'uploads'
MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 50MB

# 支付宝配置（需要申请）
ALIPAY_CONFIG = {
    'app_id': 'YOUR_APP_ID',
    'app_private_key_path': 'path/to/app_private_key.pem',
    'alipay_public_key_path': 'path/to/alipay_public_key.pem',
    'sign_type': 'RSA2',
    'debug': True,  # 生产环境改为False
    'app_notify_url': 'https://your-domain.com/api/payment/alipay/notify',
    'app_return_url': 'https://your-domain.com/payment/success'
}

# 微信支付配置（需要申请）
WECHAT_PAY_CONFIG = {
    'mch_id': 'YOUR_MCH_ID',
    'api_key': 'YOUR_API_KEY',
    'app_id': 'YOUR_APP_ID',
    'notify_url': 'https://your-domain.com/api/payment/wechat/notify'
}

# PayPal配置（需要申请）
PAYPAL_CONFIG = {
    'mode': 'sandbox',  # 生产环境改为'live'
    'client_id': 'YOUR_CLIENT_ID',
    'client_secret': 'YOUR_CLIENT_SECRET'
}

# 邮件配置（用于订单通知）
MAIL_CONFIG = {
    'server': 'smtp.gmail.com',
    'port': 587,
    'username': 'your-email@gmail.com',
    'password': 'your-password',
    'from_email': 'your-email@gmail.com'
}

# 视频配置
VIDEO_CONFIG = {
    # 支持的视频平台
    'supported_platforms': ['youtube', 'bilibili', 'youku', 'local'],
    
    # 本地视频存储路径
    'local_video_path': 'uploads/videos/',
    
    # 视频文件大小限制（字节）
    'max_video_size': 100 * 1024 * 1024,  # 100MB
}

# 安全配置
SECURITY_CONFIG = {
    'secret_key': 'your-secret-key-change-this',
    'jwt_secret_key': 'your-jwt-secret-key',
    'password_salt': 'your-password-salt'
}

# 网站信息
SITE_CONFIG = {
    'name': '欧洲小提琴商城',
    'contact_email': 'contact@violin-shop.com',
    'contact_phone': '400-xxx-xxxx',
    'address': '您的公司地址',
    'business_hours': '周一至周五 9:00-18:00'
}
