from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
CORS(app)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///violin_shop.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max file size

db = SQLAlchemy(app)

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Database Models
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(50), nullable=False)  # 欧洲小提琴, 国内名师, 配件, 工具
    price = db.Column(db.Float, nullable=False)
    description = db.Column(db.Text)
    image_url = db.Column(db.String(300))
    video_url = db.Column(db.String(300))
    stock = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer_name = db.Column(db.String(100), nullable=False)
    customer_email = db.Column(db.String(120), nullable=False)
    customer_phone = db.Column(db.String(20))
    address = db.Column(db.Text, nullable=False)
    total_amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default='pending')  # pending, paid, shipped, completed
    payment_method = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class OrderItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('order.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(20))
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    replied = db.Column(db.Boolean, default=False)

# API Routes

# Products
@app.route('/api/products', methods=['GET'])
def get_products():
    category = request.args.get('category')
    if category:
        products = Product.query.filter_by(category=category).all()
    else:
        products = Product.query.all()
    
    return jsonify([{
        'id': p.id,
        'name': p.name,
        'category': p.category,
        'price': p.price,
        'description': p.description,
        'image_url': p.image_url,
        'video_url': p.video_url,
        'stock': p.stock
    } for p in products])

@app.route('/api/products/<int:id>', methods=['GET'])
def get_product(id):
    product = Product.query.get_or_404(id)
    return jsonify({
        'id': product.id,
        'name': product.name,
        'category': product.category,
        'price': product.price,
        'description': product.description,
        'image_url': product.image_url,
        'video_url': product.video_url,
        'stock': product.stock
    })

@app.route('/api/products', methods=['POST'])
def create_product():
    data = request.json
    product = Product(
        name=data['name'],
        category=data['category'],
        price=data['price'],
        description=data.get('description'),
        image_url=data.get('image_url'),
        video_url=data.get('video_url'),
        stock=data.get('stock', 0)
    )
    db.session.add(product)
    db.session.commit()
    return jsonify({'id': product.id, 'message': '产品创建成功'}), 201

@app.route('/api/products/<int:id>', methods=['PUT'])
def update_product(id):
    product = Product.query.get_or_404(id)
    data = request.json
    
    product.name = data.get('name', product.name)
    product.category = data.get('category', product.category)
    product.price = data.get('price', product.price)
    product.description = data.get('description', product.description)
    product.image_url = data.get('image_url', product.image_url)
    product.video_url = data.get('video_url', product.video_url)
    product.stock = data.get('stock', product.stock)
    
    db.session.commit()
    return jsonify({'message': '产品更新成功'})

@app.route('/api/products/<int:id>', methods=['DELETE'])
def delete_product(id):
    product = Product.query.get_or_404(id)
    db.session.delete(product)
    db.session.commit()
    return jsonify({'message': '产品删除成功'})

# Orders
@app.route('/api/orders', methods=['POST'])
def create_order():
    data = request.json
    
    order = Order(
        customer_name=data['customer_name'],
        customer_email=data['customer_email'],
        customer_phone=data.get('customer_phone'),
        address=data['address'],
        total_amount=data['total_amount'],
        payment_method=data.get('payment_method', 'alipay')
    )
    db.session.add(order)
    db.session.commit()
    
    # Add order items
    for item in data['items']:
        order_item = OrderItem(
            order_id=order.id,
            product_id=item['product_id'],
            quantity=item['quantity'],
            price=item['price']
        )
        db.session.add(order_item)
    
    db.session.commit()
    
    return jsonify({
        'order_id': order.id,
        'message': '订单创建成功',
        'payment_url': f'/payment/{order.id}'  # 实际支付链接需要对接支付网关
    }), 201

@app.route('/api/orders', methods=['GET'])
def get_orders():
    orders = Order.query.order_by(Order.created_at.desc()).all()
    return jsonify([{
        'id': o.id,
        'customer_name': o.customer_name,
        'total_amount': o.total_amount,
        'status': o.status,
        'created_at': o.created_at.isoformat()
    } for o in orders])

@app.route('/api/orders/<int:id>', methods=['GET'])
def get_order(id):
    order = Order.query.get_or_404(id)
    items = OrderItem.query.filter_by(order_id=id).all()
    
    return jsonify({
        'id': order.id,
        'customer_name': order.customer_name,
        'customer_email': order.customer_email,
        'customer_phone': order.customer_phone,
        'address': order.address,
        'total_amount': order.total_amount,
        'status': order.status,
        'payment_method': order.payment_method,
        'created_at': order.created_at.isoformat(),
        'items': [{
            'product_id': item.product_id,
            'quantity': item.quantity,
            'price': item.price
        } for item in items]
    })

@app.route('/api/orders/<int:id>/status', methods=['PUT'])
def update_order_status(id):
    order = Order.query.get_or_404(id)
    data = request.json
    order.status = data['status']
    db.session.commit()
    return jsonify({'message': '订单状态更新成功'})

# Contact
@app.route('/api/contact', methods=['POST'])
def create_contact():
    data = request.json
    contact = Contact(
        name=data['name'],
        email=data['email'],
        phone=data.get('phone'),
        message=data['message']
    )
    db.session.add(contact)
    db.session.commit()
    return jsonify({'message': '消息发送成功，我们会尽快回复您'}), 201

@app.route('/api/contacts', methods=['GET'])
def get_contacts():
    contacts = Contact.query.order_by(Contact.created_at.desc()).all()
    return jsonify([{
        'id': c.id,
        'name': c.name,
        'email': c.email,
        'phone': c.phone,
        'message': c.message,
        'replied': c.replied,
        'created_at': c.created_at.isoformat()
    } for c in contacts])

@app.route('/api/contacts/<int:id>/reply', methods=['PUT'])
def mark_replied(id):
    contact = Contact.query.get_or_404(id)
    contact.replied = True
    db.session.commit()
    return jsonify({'message': '标记为已回复'})

# File upload
@app.route('/api/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': '没有文件'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': '文件名为空'}), 400
    
    filename = secure_filename(file.filename)
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
    filename = timestamp + filename
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)
    
    return jsonify({
        'url': f'/uploads/{filename}',
        'message': '文件上传成功'
    })

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

# Initialize database
@app.before_request
def create_tables():
    db.create_all()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        
        # Add sample data if database is empty
        if Product.query.count() == 0:
            sample_products = [
                Product(
                    name='意大利手工小提琴',
                    category='欧洲小提琴',
                    price=58000,
                    description='来自意大利克雷莫纳的纯手工制作小提琴，音色优美，工艺精湛',
                    stock=3
                ),
                Product(
                    name='德国大师级小提琴',
                    category='欧洲小提琴',
                    price=78000,
                    description='德国传统工艺制作，百年音色传承',
                    stock=2
                ),
                Product(
                    name='王老师手工小提琴',
                    category='国内名师',
                    price=25000,
                    description='国内知名制琴师王老师作品，性价比极高',
                    stock=5
                ),
                Product(
                    name='李大师收藏级小提琴',
                    category='国内名师',
                    price=45000,
                    description='李大师精品，适合演奏家使用',
                    stock=1
                ),
                Product(
                    name='优质琴弦套装',
                    category='配件',
                    price=380,
                    description='进口琴弦，音质清晰明亮',
                    stock=50
                ),
                Product(
                    name='专业松香',
                    category='配件',
                    price=120,
                    description='演奏级松香，手感细腻',
                    stock=100
                ),
                Product(
                    name='刻刀组合套装',
                    category='工具',
                    price=1200,
                    description='专业制琴刻刀12件套',
                    stock=20
                ),
                Product(
                    name='木工修整工具',
                    category='工具',
                    price=800,
                    description='制琴必备修整工具组',
                    stock=15
                )
            ]
            db.session.add_all(sample_products)
            db.session.commit()
            print("Sample data added!")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
