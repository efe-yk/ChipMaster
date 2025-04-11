from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
<<<<<<< HEAD
from app.models import db, User, Product, Comment, Rating, Wishlist, CartItem, Category, Order
=======
from app.models import db, User, Product, Comment, Rating, Wishlist, CartItem, Order
>>>>>>> 236d2a3446b01a1fe68dbe25ca8108d59d6e2022
from werkzeug.security import generate_password_hash, check_password_hash
from flask_mail import Message
from app import mail
from sqlalchemy.exc import IntegrityError
from app.logger import log_user_action
from functools import wraps

main = Blueprint('main', __name__)

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('logged_in'):
            flash('Please log in to access this page.', 'error')
            return redirect(url_for('main.login'))
        return f(*args, **kwargs)
    return decorated_function

@main.context_processor
def inject_user():
    return dict(session=session)

# Home page routes
@main.route('/')
def index():
    return redirect(url_for('main.home'))

@main.route('/home')
def home():
    return render_template('home.html')

# User profile route
@main.route('/profile')
@login_required
def profile():
    user = User.query.get(session['user_id'])
    if not user:
        session.clear()
        flash('User not found. Please login again.', 'error')
        return redirect(url_for('main.login'))
    
<<<<<<< HEAD
    return render_template('profile.html', user=user)

=======
    # Get user's last 3 orders sorted by date (newest first)
    orders = Order.query.filter_by(user_id=user.id).order_by(Order.order_date.desc()).limit(3).all()
    user.orders = orders
    
    return render_template('profile.html', user=user)

@main.route('/orders')
@login_required
def orders():
    user = User.query.get(session['user_id'])
    if not user:
        session.clear()
        flash('User not found. Please login again.', 'error')
        return redirect(url_for('main.login'))
    
    # Get all user's orders sorted by date (newest first)
    orders = Order.query.filter_by(user_id=user.id).order_by(Order.order_date.desc()).all()
    
    return render_template('orders.html', orders=orders)

>>>>>>> 236d2a3446b01a1fe68dbe25ca8108d59d6e2022
# Örnek ürün verileri
sample_products = [
    {
        'id': 1,
        'name': 'Intel Core i9-13900K',
        'category': 'Processors',
        'description': 'Latest generation Intel Core i9 processor with 24 cores and 32 threads',
        'price': 599.99,
        'stock_quantity': 15,
        'image': 'https://m.media-amazon.com/images/I/51xsWmcxbZL._AC_UF1000,1000_QL80_.jpg',
        'model': '13900K',
        'serial_number': 'INTL-13900K-001',
        'warranty_status': '3 Years',
        'distributor_info': 'Intel Authorized Distributor',
        'rating': 4.5,
        'total_reviews': 128
    },
    {
        'id': 2,
        'name': 'NVIDIA GeForce RTX 4090',
        'category': 'Graphics Cards',
        'description': 'Ultimate gaming graphics card with 24GB GDDR6X memory',
        'price': 1599.99,
        'stock_quantity': 8,
        'image': 'https://m.media-amazon.com/images/I/81Jq0DyYhWL._AC_UF1000,1000_QL80_.jpg',
        'model': 'RTX 4090',
        'serial_number': 'NVDA-4090-001',
        'warranty_status': '3 Years',
        'distributor_info': 'NVIDIA Official Partner',
        'rating': 5.0,
        'total_reviews': 256
    },
    {
        'id': 3,
        'name': 'Samsung 990 PRO 2TB NVMe SSD',
        'category': 'Storage',
        'description': 'High-performance NVMe SSD with read speeds up to 7,450 MB/s',
        'price': 199.99,
        'stock_quantity': 25,
        'image': 'https://m.media-amazon.com/images/I/71DSL+7p8uL._AC_UF894,1000_QL80_.jpg',
        'model': '990 PRO',
        'serial_number': 'SMSNG-990PRO-001',
        'warranty_status': '5 Years',
        'distributor_info': 'Samsung Authorized Reseller',
        'rating': 4.8,
        'total_reviews': 512
    },
    {
        'id': 4,
        'name': 'Corsair Vengeance 32GB DDR5',
        'category': 'Memory',
        'description': 'High-performance DDR5 RAM kit (2x16GB) 6000MHz',
        'price': 159.99,
        'stock_quantity': 20,
        'image': 'https://m.media-amazon.com/images/I/61P2xz+0vxL._AC_UF1000,1000_QL80_.jpg',
        'model': 'Vengeance DDR5',
        'serial_number': 'CRSR-DDR5-001',
        'warranty_status': 'Lifetime',
        'distributor_info': 'Corsair Direct',
        'rating': 4.7,
        'total_reviews': 384
    }
]

@main.route('/products')
def products():
<<<<<<< HEAD
    # Get search query and sorting parameters
    search_query = request.args.get('search', '').strip()
    sort_by = request.args.get('sort', 'name')  # Default sort by name
    sort_order = request.args.get('order', 'asc')  # Default ascending order
    category = request.args.get('category', 'all')  # Default all categories
    price_range = request.args.get('price', 'all')  # Default all prices
    
    # For debugging
    print(f"DEBUG: Request args: {dict(request.args)}")
    print(f"DEBUG: Price range: {price_range}")
    
    # Use sample data initially if database is empty
    if Product.query.count() == 0:
        products_data = sample_products
        print("DEBUG: Using sample products as database is empty")
        
        # Filter sample products based on price
        if price_range != 'all':
            filtered_products = []
            for product in products_data:
                price = float(product['price'])
                if price_range == '0-100' and 0 <= price <= 100:
                    filtered_products.append(product)
                elif price_range == '100-500' and 100 < price <= 500:
                    filtered_products.append(product)
                elif price_range == '500-1000' and 500 < price <= 1000:
                    filtered_products.append(product)
                elif price_range == '1000+' and price > 1000:
                    filtered_products.append(product)
            products_data = filtered_products
            print(f"DEBUG: Filtered to {len(products_data)} products based on price")
        
        # Filter based on category if not 'all'
        if category != 'all':
            products_data = [p for p in products_data if p['category'] == category]
            print(f"DEBUG: Filtered to {len(products_data)} products based on category")
        
        # Filter based on search query
        if search_query:
            products_data = [p for p in products_data if 
                            search_query.lower() in p['name'].lower() or 
                            search_query.lower() in p['description'].lower() or
                            search_query.lower() in p['model'].lower()]
            print(f"DEBUG: Filtered to {len(products_data)} products based on search")
    else:
        # Base query
        query = Product.query
        
        # Apply category filter
        if category != 'all':
            query = query.join(Category).filter(Category.name == category)
        
        # Apply price range filter
        if price_range != 'all':
            if price_range == '0-100':
                query = query.filter(Product.price >= 0, Product.price <= 100)
            elif price_range == '100-500':
                query = query.filter(Product.price > 100, Product.price <= 500)
            elif price_range == '500-1000':
                query = query.filter(Product.price > 500, Product.price <= 1000)
            elif price_range == '1000+':
                query = query.filter(Product.price > 1000)
        
        # Apply search filter if query exists
        if search_query:
            query = query.filter(
                db.or_(
                    Product.name.ilike(f'%{search_query}%'),
                    Product.description.ilike(f'%{search_query}%'),
                    Product.model.ilike(f'%{search_query}%')
                )
            )
        
        # Apply sorting
        if sort_by == 'price':
            query = query.order_by(Product.price.asc() if sort_order == 'asc' else Product.price.desc())
        elif sort_by == 'name':
            query = query.order_by(Product.name.asc() if sort_order == 'asc' else Product.name.desc())
        elif sort_by == 'rating':
            # Assuming you have a relationship with ratings
            query = query.order_by(Product.rating.asc() if sort_order == 'asc' else Product.rating.desc())
        elif sort_by == 'stock':
            query = query.order_by(Product.quantity_in_stock.asc() if sort_order == 'asc' else Product.quantity_in_stock.desc())
        
        # Execute query
        db_products = query.all()
        print(f"DEBUG: Database query returned {len(db_products)} products")
        
        # Convert products to dictionary format for template
        products_data = [{
            'id': product.id,
            'name': product.name,
            'category': product.category.name if product.category else 'Uncategorized',
            'description': product.description,
            'price': float(product.price),
            'stock_quantity': product.quantity_in_stock,
            'image': product.image_url if hasattr(product, 'image_url') else 'https://via.placeholder.com/150',
            'model': product.model,
            'serial_number': product.serial_number,
            'warranty_status': product.warranty_status,
            'distributor_info': product.distributor_info,
            'rating': product.average_rating if hasattr(product, 'average_rating') else 0,
            'total_reviews': product.total_reviews if hasattr(product, 'total_reviews') else 0
        } for product in db_products]
    
    # Get all categories for filter
    categories = list(Category.query.all())
    if not categories:
        # If no categories in database, use sample data categories
        unique_categories = set(p['category'] for p in sample_products)
        categories = [type('obj', (object,), {'name': c}) for c in unique_categories]
    
    # Prepare sorting options for template
    sort_options = {
        'name': {'asc': 'Name (A-Z)', 'desc': 'Name (Z-A)'},
        'price': {'asc': 'Price (Low to High)', 'desc': 'Price (High to Low)'},
        'rating': {'asc': 'Rating (Low to High)', 'desc': 'Rating (High to Low)'},
        'stock': {'asc': 'Stock (Low to High)', 'desc': 'Stock (High to Low)'}
    }
    
    # Price ranges
    price_ranges = {
        'all': 'All Prices',
        '0-100': '$0 - $100',
        '100-500': '$100 - $500',
        '500-1000': '$500 - $1000',
        '1000+': '$1000+'
    }
    
    # Debug info for template
    debug_info = {
        'request_args': dict(request.args),
        'price_range': price_range,
        'category': category,
        'product_count': len(products_data)
    }
    
    return render_template('products.html', 
                         products=products_data,
                         search_query=search_query,
                         sort_by=sort_by,
                         sort_order=sort_order,
                         sort_options=sort_options,
                         categories=categories,
                         current_category=category,
                         price_ranges=price_ranges,
                         current_price_range=price_range,
                         debug_info=debug_info)

@main.route('/product/<int:product_id>')
def product_details(product_id):
    # Try to find product in database
    db_product = Product.query.get(product_id)
    
    if db_product:
        # Prepare product data from database for template
        product_data = {
            'id': db_product.id,
            'name': db_product.name,
            'model': db_product.model,
            'serial_number': db_product.serial_number,
            'description': db_product.description,
            'stock_quantity': db_product.quantity_in_stock,
            'price': float(db_product.price),
            'warranty_status': db_product.warranty_status,
            'distributor_info': db_product.distributor_info,
            'image_url': db_product.image_url if hasattr(db_product, 'image_url') else 'https://via.placeholder.com/150',
            'additional_images': [db_product.image_url if hasattr(db_product, 'image_url') else 'https://via.placeholder.com/150' for _ in range(4)],
            'average_rating': db_product.average_rating if hasattr(db_product, 'average_rating') else 0,
            'total_reviews': db_product.total_reviews if hasattr(db_product, 'total_reviews') else 0,
            'rating_distribution': {
                5: 0,
                4: 0,
                3: 0,
                2: 0,
                1: 0
            },
            'can_review': session.get('logged_in', False),
            'in_wishlist': False,
            'comments': []
        }
        
        # Get ratings for this product
        ratings = Rating.query.filter_by(product_id=product_id).all()
        if ratings:
            # Calculate average rating
            total_rating = sum(r.rating for r in ratings)
            product_data['average_rating'] = total_rating / len(ratings)
            product_data['total_reviews'] = len(ratings)
            
            # Calculate rating distribution
            for r in ratings:
                product_data['rating_distribution'][r.rating] = product_data['rating_distribution'].get(r.rating, 0) + 1
        
        # Get comments for this product
        comments = Comment.query.filter_by(product_id=product_id, approved=True).all()
        if comments:
            product_data['comments'] = [{
                'user': comment.user.username,
                'date': comment.comment_date.strftime('%B %d, %Y'),
                'content': comment.comment
            } for comment in comments]
        
        # Check if product is in user's wishlist
        if session.get('user_id'):
            wishlist_item = Wishlist.query.filter_by(
                user_id=session['user_id'],
                product_id=product_id
            ).first()
            product_data['in_wishlist'] = wishlist_item is not None
    else:
        # Fall back to sample data if product not in database
        product = next((p for p in sample_products if p['id'] == product_id), None)
        if not product:
            return render_template('404.html'), 404
        
        # Prepare product data from sample data for template
        product_data = {
            'id': product['id'],
            'name': product['name'],
            'model': product['model'],
            'serial_number': product['serial_number'],
            'description': product['description'],
            'stock_quantity': product['stock_quantity'],
            'price': float(product['price']),
            'warranty_status': product['warranty_status'],
            'distributor_info': product['distributor_info'],
            'image_url': product['image'],
            'additional_images': [product['image'] for _ in range(4)],
            'average_rating': product['rating'],
            'total_reviews': product['total_reviews'],
            'rating_distribution': {
                5: int(product['total_reviews'] * 0.5),
                4: int(product['total_reviews'] * 0.3),
                3: int(product['total_reviews'] * 0.1),
                2: int(product['total_reviews'] * 0.07),
                1: int(product['total_reviews'] * 0.03)
            },
            'can_review': session.get('logged_in', False),
            'in_wishlist': False,
            'comments': []
        }
=======
    return render_template('products.html', products=sample_products)

@main.route('/product/<int:product_id>')
def product_details(product_id):
    # Find product in sample data
    product = next((p for p in sample_products if p['id'] == product_id), None)
    if not product:
        return render_template('404.html'), 404
    
    # Prepare product data for template
    product_data = {
        'id': product['id'],
        'name': product['name'],
        'model': product['model'],
        'serial_number': product['serial_number'],
        'description': product['description'],
        'stock_quantity': product['stock_quantity'],
        'price': float(product['price']),
        'warranty_status': product['warranty_status'],
        'distributor_info': product['distributor_info'],
        'image_url': product['image'],
        'additional_images': [product['image'] for _ in range(4)],
        'average_rating': product['rating'],
        'total_reviews': product['total_reviews'],
        'rating_distribution': {
            5: int(product['total_reviews'] * 0.5),
            4: int(product['total_reviews'] * 0.3),
            3: int(product['total_reviews'] * 0.1),
            2: int(product['total_reviews'] * 0.07),
            1: int(product['total_reviews'] * 0.03)
        },
        'can_review': session.get('logged_in', False),
        'in_wishlist': False,
        'comments': []
    }
>>>>>>> 236d2a3446b01a1fe68dbe25ca8108d59d6e2022
    
    return render_template('product_details.html', product=product_data)

# Cart routes
@main.route('/cart')
def cart():
<<<<<<< HEAD
    cart_items = []
    subtotal = 0
    
    # Initialize session cart if not exists
    if 'cart_items' not in session:
=======
    if not session.get('cart_items'):
>>>>>>> 236d2a3446b01a1fe68dbe25ca8108d59d6e2022
        session['cart_items'] = {}
    
    # Convert cart_items to dictionary if it's a list
    if isinstance(session['cart_items'], list):
        cart_dict = {}
        for item_id in session['cart_items']:
            cart_dict[str(item_id)] = 1
        session['cart_items'] = cart_dict
        session.modified = True
    
<<<<<<< HEAD
    # Get cart items from database if user is logged in
    if session.get('user_id'):
        db_cart_items = CartItem.query.filter_by(user_id=session['user_id']).all()
        for item in db_cart_items:
            product = Product.query.get(item.product_id)
            if product:
                cart_items.append({
                    'id': product.id,
                    'name': product.name,
                    'model': product.model,
                    'stock_quantity': product.quantity_in_stock,
                    'price': float(product.price),
                    'quantity': item.quantity,
                    'image_url': product.image_url if hasattr(product, 'image_url') else 'https://via.placeholder.com/150'
                })
                subtotal += float(product.price) * item.quantity
    else:
        # Get cart items from session
        for product_id, quantity in session['cart_items'].items():
            product = Product.query.get(int(product_id))
            if product:
                cart_items.append({
                    'id': product.id,
                    'name': product.name,
                    'model': product.model,
                    'stock_quantity': product.quantity_in_stock,
                    'price': float(product.price),
                    'quantity': quantity,
                    'image_url': product.image_url if hasattr(product, 'image_url') else 'https://via.placeholder.com/150'
                })
                subtotal += float(product.price) * quantity
=======
    if not session['cart_items']:
        return render_template('cart.html', cart_items=None, subtotal=0, total=0)
    
    # Get products from sample data
    cart_items = []
    subtotal = 0
    
    for product_id, quantity in session['cart_items'].items():
        product = next((p for p in sample_products if p['id'] == int(product_id)), None)
        if product:
            item = {
                'id': product['id'],
                'name': product['name'],
                'model': product['model'],
                'stock_quantity': product['stock_quantity'],
                'price': float(product['price']),
                'quantity': quantity,
                'image_url': product['image']
            }
            cart_items.append(item)
            subtotal += float(product['price']) * quantity
>>>>>>> 236d2a3446b01a1fe68dbe25ca8108d59d6e2022
    
    total = subtotal  # Add shipping cost if needed
    return render_template('cart.html', cart_items=cart_items, subtotal=subtotal, total=total)

# Checkout route
@main.route('/checkout')
@login_required
def checkout():
    return render_template('checkout.html')

# API routes
@main.route('/api/cart/add/<int:product_id>', methods=['POST'])
def add_to_cart(product_id):
<<<<<<< HEAD
    try:
        # Find product in database
        product = Product.query.get_or_404(product_id)
        
        # Initialize session cart if not exists
        if 'cart_items' not in session:
            session['cart_items'] = {}
        
        # Convert cart_items to dictionary if it's a list
        if isinstance(session['cart_items'], list):
            cart_dict = {}
            for item_id in session['cart_items']:
                cart_dict[str(item_id)] = 1
            session['cart_items'] = cart_dict
        
        # Convert to string because session only accepts string keys
        product_id_str = str(product_id)
        
        # If user is logged in, handle cart in database
        if session.get('user_id'):
            cart_item = CartItem.query.filter_by(
                user_id=session['user_id'],
                product_id=product_id
            ).first()
            
            if cart_item:
                if cart_item.quantity < product.quantity_in_stock:
                    cart_item.quantity += 1
                    db.session.commit()
                else:
                    return jsonify({'success': False, 'message': 'Not enough stock available'})
            else:
                cart_item = CartItem(
                    user_id=session['user_id'],
                    product_id=product_id,
                    quantity=1,
                    session_id=session.get('session_id')
                )
                db.session.add(cart_item)
                db.session.commit()
            
            # Update session cart for consistency
            session['cart_items'][product_id_str] = cart_item.quantity
        else:
            # Handle anonymous user cart in session
            if product_id_str in session['cart_items']:
                if session['cart_items'][product_id_str] < product.quantity_in_stock:
                    session['cart_items'][product_id_str] += 1
                else:
                    return jsonify({'success': False, 'message': 'Not enough stock available'})
            else:
                session['cart_items'][product_id_str] = 1
        
        # Mark the session as modified
        session.modified = True
        return jsonify({'success': True})
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)})

@main.route('/api/cart/<int:item_id>', methods=['PUT', 'DELETE'])
def manage_cart_item(item_id):
    try:
        # Check if product exists
        product = Product.query.get_or_404(item_id)
        product_id_str = str(item_id)
        
        if request.method == 'PUT':
            # Get new quantity from request
            data = request.get_json()
            new_quantity = int(data.get('quantity', 1))
            
            if new_quantity <= 0:
                return jsonify({'success': False, 'message': 'Quantity must be greater than 0'})
            
            if new_quantity > product.quantity_in_stock:
                return jsonify({'success': False, 'message': 'Not enough stock available'})
            
            # Handle logged in user
            if session.get('user_id'):
                cart_item = CartItem.query.filter_by(
                    user_id=session['user_id'],
                    product_id=item_id
                ).first()
                
                if cart_item:
                    cart_item.quantity = new_quantity
                    db.session.commit()
                else:
                    cart_item = CartItem(
                        user_id=session['user_id'],
                        product_id=item_id,
                        quantity=new_quantity,
                        session_id=session.get('session_id')
                    )
                    db.session.add(cart_item)
                    db.session.commit()
                
                # Update session cart for consistency
                session['cart_items'][product_id_str] = new_quantity
            else:
                # Handle anonymous user
                session['cart_items'][product_id_str] = new_quantity
            
            session.modified = True
            return jsonify({'success': True})
        
        elif request.method == 'DELETE':
            # Handle logged in user
=======
    # Find product in database
    product = Product.query.get_or_404(product_id)
    
    if 'cart_items' not in session:
        session['cart_items'] = {}
    
    # Convert cart_items to dictionary if it's a list
    if isinstance(session['cart_items'], list):
        cart_dict = {}
        for item_id in session['cart_items']:
            cart_dict[str(item_id)] = 1
        session['cart_items'] = cart_dict
    
    # Convert to string because session only accepts string keys
    product_id_str = str(product_id)
    
    # If product already in cart, increment quantity
    if product_id_str in session['cart_items']:
        if session['cart_items'][product_id_str] < product.quantity_in_stock:
            session['cart_items'][product_id_str] += 1
            
            # Update quantity in database if user is logged in
            if session.get('user_id'):
                cart_item = CartItem.query.filter_by(
                    user_id=session['user_id'],
                    product_id=product_id
                ).first()
                if cart_item:
                    cart_item.quantity += 1
                    db.session.commit()
        else:
            return jsonify({'success': False, 'message': 'Not enough stock available'})
    else:
        session['cart_items'][product_id_str] = 1
        
        # Add to database if user is logged in
        if session.get('user_id'):
            cart_item = CartItem(
                user_id=session['user_id'],
                product_id=product_id,
                quantity=1,
                session_id=session.get('session_id')
            )
            db.session.add(cart_item)
            db.session.commit()
    
    # Mark the session as modified
    session.modified = True
    return jsonify({'success': True})

@main.route('/api/cart/<int:item_id>', methods=['PUT', 'DELETE'])
def manage_cart_item(item_id):
    # Check if product exists
    product = Product.query.get_or_404(item_id)
    
    if 'cart_items' not in session:
        return jsonify({'success': False, 'message': 'Cart is empty'})

    item_id_str = str(item_id)
    
    if request.method == 'DELETE':
        if item_id_str in session['cart_items']:
            del session['cart_items'][item_id_str]
            session.modified = True
            
            # Delete from database if user is logged in
>>>>>>> 236d2a3446b01a1fe68dbe25ca8108d59d6e2022
            if session.get('user_id'):
                cart_item = CartItem.query.filter_by(
                    user_id=session['user_id'],
                    product_id=item_id
                ).first()
<<<<<<< HEAD
                
=======
>>>>>>> 236d2a3446b01a1fe68dbe25ca8108d59d6e2022
                if cart_item:
                    db.session.delete(cart_item)
                    db.session.commit()
            
<<<<<<< HEAD
            # Remove from session cart
            if product_id_str in session['cart_items']:
                del session['cart_items'][product_id_str]
                session.modified = True
            
            return jsonify({'success': True})
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)})
=======
            return jsonify({'success': True})
        return jsonify({'success': False, 'message': 'Item not found in cart'})
    
    # Update quantity
    data = request.get_json()
    if not data or 'quantity' not in data:
        return jsonify({'success': False, 'message': 'No quantity specified'})
    
    quantity = int(data['quantity'])
    if quantity < 1:
        return jsonify({'success': False, 'message': 'Invalid quantity'})
    
    if quantity > product.quantity_in_stock:
        return jsonify({'success': False, 'message': 'Not enough stock available'})
    
    if item_id_str in session['cart_items']:
        session['cart_items'][item_id_str] = quantity
        session.modified = True
        
        # Update quantity in database if user is logged in
        if session.get('user_id'):
            cart_item = CartItem.query.filter_by(
                user_id=session['user_id'],
                product_id=item_id
            ).first()
            if cart_item:
                cart_item.quantity = quantity
                db.session.commit()
        
        return jsonify({'success': True})
    
    return jsonify({'success': False, 'message': 'Item not found in cart'})
>>>>>>> 236d2a3446b01a1fe68dbe25ca8108d59d6e2022

@main.route('/api/wishlist/<int:product_id>', methods=['POST'])
def toggle_wishlist(product_id):
    if not session.get('logged_in'):
        return jsonify({'success': False, 'message': 'Please log in first'})
    
    # Check if product exists
    product = Product.query.get_or_404(product_id)
    
    # Check if product is already in wishlist
    wishlist = Wishlist.query.filter_by(
        user_id=session['user_id'],
        product_id=product_id
    ).first()
    
    if wishlist:
        # Remove from wishlist
        db.session.delete(wishlist)
        db.session.commit()
        return jsonify({'success': True, 'in_wishlist': False})
    else:
        # Add to wishlist
        wishlist = Wishlist(
            user_id=session['user_id'],
            product_id=product_id
        )
        db.session.add(wishlist)
        db.session.commit()
        return jsonify({'success': True, 'in_wishlist': True})

@main.route('/api/reviews/<int:product_id>', methods=['POST'])
def submit_review(product_id):
    if not session.get('logged_in'):
        return jsonify({'success': False, 'message': 'Please log in first'})
    
    # Check if product exists
    product = Product.query.get_or_404(product_id)
    
    data = request.get_json()
    rating = data.get('rating')
    comment = data.get('comment')
    
    if not rating or not comment:
        return jsonify({'success': False, 'message': 'Rating and comment are required'})
    
    # Add rating
    rating = Rating(
        user_id=session['user_id'],
        product_id=product_id,
        rating=rating
    )
    db.session.add(rating)
    
    # Add comment
    comment = Comment(
        user_id=session['user_id'],
        product_id=product_id,
        comment=comment,
        approved=False  # Requires admin approval
    )
    db.session.add(comment)
    
    db.session.commit()
    return jsonify({'success': True})

# Kullanıcı girişi
@main.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email'].strip()
        password = request.form['password'].strip()

        user = User.query.filter_by(email=email).first()

        if user is None or not check_password_hash(user.password, password):
            log_user_action('Failed login attempt', email)
            flash("Incorrect email or password", "error")
            return redirect(url_for('main.login'))

        # Store user info in session
        session['user_id'] = user.id
        session['email'] = user.email
        session['username'] = user.username
        session['logged_in'] = True
        
        log_user_action('Successful login', email)
        flash("Login successful!", "success")
        return redirect(url_for('main.home'))

    return render_template('login.html')

# Kullanıcı kaydı
@main.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form['email'].strip()
        username = request.form['username'].strip()
        password = request.form['password']

        # E-posta zaten kayıtlı mı kontrol et
        if User.query.filter_by(email=email).first():
            log_user_action('Failed registration - email already exists', email)
            flash("This email is already registered. Please use a different one.", "error")
            return redirect(url_for('main.register'))

        # Kullanıcı adı zaten alınmış mı kontrol et
        if User.query.filter_by(username=username).first():
            log_user_action('Failed registration - username already taken', email)
            flash("This username is already taken. Please choose a different one.", "error")
            return redirect(url_for('main.register'))

        # Şifreyi hashleyerek veritabanına ekle
        hashed_password = generate_password_hash(password, method='scrypt')
        new_user = User(email=email, username=username, password=hashed_password)
        db.session.add(new_user)

        try:
            db.session.commit()
            log_user_action('Successful registration', email)
            flash("Registration successful! You can now log in.", "success")
            return redirect(url_for('main.login'))
        except IntegrityError:
            db.session.rollback()
            log_user_action('Registration error - database integrity error', email)
            flash("An unexpected error occurred. Please try again.", "error")
            return redirect(url_for('main.register'))

    return render_template('register.html')

# Şifre sıfırlama isteği
@main.route('/forgotpassword', methods=['GET', 'POST'])
def forgotpassword():
    if request.method == 'POST':
        email = request.form['forgot-email'].strip()
        user = User.query.filter_by(email=email).first()

        if user:
            try:
                token = user.get_reset_token()
                reset_url = url_for('main.reset_password', token=token, _external=True)

                msg = Message("Reset Your Password - ChipMaster", recipients=[email])
                msg.html = render_template('email_template.html', reset_url=reset_url)

                mail.send(msg)
                flash("Password reset instructions have been sent to your email.", "success")
            except Exception as e:
                flash("An error occurred while sending the email: " + str(e), "error")
        else:
            flash("No user found with that email address.", "error")

        return redirect(url_for('main.login'))

    return render_template('forgotpassword.html')

# Şifre sıfırlama işlemi
@main.route('/reset_password/<token>', methods=['GET', 'POST'])
def reset_password(token):
    user = User.verify_reset_token(token)
    if user is None:
        flash("Invalid or expired token.", "error")
        return redirect(url_for('main.forgotpassword'))

    if request.method == 'POST':
        new_password = request.form['password'].strip()
        user.password = generate_password_hash(new_password, method='scrypt')
        db.session.commit()
        flash("Your password has been updated. You can now log in.", "success")
        return redirect(url_for('main.login'))

    return render_template('reset_password.html')

# Logout route
@main.route('/logout')
def logout():
    if 'email' in session:
        log_user_action('User logged out', session['email'])
    session.clear()
    flash("You have been successfully logged out.", "success")
<<<<<<< HEAD
    return redirect(url_for('main.login'))

@main.route('/orders')
@login_required
def orders():
    user = User.query.get(session['user_id'])
    if not user:
        session.clear()
        flash('User not found. Please login again.', 'error')
        return redirect(url_for('main.login'))
    
    # Get user's orders with their items
    orders = Order.query.filter_by(user_id=user.id).order_by(Order.order_date.desc()).all()
    
    orders_data = []
    for order in orders:
        order_items = []
        total_items = 0
        for item in order.order_items:
            product = Product.query.get(item.product_id)
            if product:
                order_items.append({
                    'product_name': product.name,
                    'quantity': item.quantity,
                    'unit_price': float(item.unit_price),
                    'total_price': float(item.total_price)
                })
                total_items += item.quantity
        
        orders_data.append({
            'id': order.id,
            'date': order.order_date,
            'status': order.status,
            'total_price': float(order.total_price),
            'payment_status': order.payment_status,
            'total_items': total_items,
            'items': order_items
        })
    
    return jsonify({
        'orders': orders_data
    })
=======
    return redirect(url_for('main.login'))
>>>>>>> 236d2a3446b01a1fe68dbe25ca8108d59d6e2022
