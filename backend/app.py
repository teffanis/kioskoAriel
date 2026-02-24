from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os
from functools import wraps

app = Flask(__name__, template_folder='../frontend/templates', static_folder='../frontend/static')
app.config['SECRET_KEY'] = 'ariel-kiosko-secret-2026'

# Configurar ruta de base de datos con ruta absoluta
basedir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
db_path = os.path.join(basedir, 'database', 'ariel_kiosko.db')
os.makedirs(os.path.dirname(db_path), exist_ok=True)
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ==================== MODELOS ====================

class Usuario(db.Model):
    __tablename__ = 'usuarios'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    contraseña = db.Column(db.String(200), nullable=False)
    activo = db.Column(db.Boolean, default=True)
    fecha_creacion = db.Column(db.DateTime, default=datetime.now)
    
    def set_password(self, password):
        self.contraseña = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.contraseña, password)

class Articulo(db.Model):
    __tablename__ = 'articulos'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(200), nullable=False, unique=True)
    descripcion = db.Column(db.Text)
    cantidad = db.Column(db.Integer, default=0)
    precio_compra = db.Column(db.Float, nullable=False)
    precio_venta = db.Column(db.Float, nullable=False)
    categoria = db.Column(db.String(100), default='Golosinas')
    proveedor_id = db.Column(db.Integer, db.ForeignKey('proveedores.id'))
    activo = db.Column(db.Boolean, default=True)
    fecha_creacion = db.Column(db.DateTime, default=datetime.now)
    
    proveedor = db.relationship('Proveedor', backref='articulos')

class Proveedor(db.Model):
    __tablename__ = 'proveedores'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(200), nullable=False, unique=True)
    contacto = db.Column(db.String(100))
    telefono = db.Column(db.String(20))
    email = db.Column(db.String(100))
    direccion = db.Column(db.Text)
    activo = db.Column(db.Boolean, default=True)
    fecha_creacion = db.Column(db.DateTime, default=datetime.now)

class Venta(db.Model):
    __tablename__ = 'ventas'
    id = db.Column(db.Integer, primary_key=True)
    articulo_id = db.Column(db.Integer, db.ForeignKey('articulos.id'), nullable=False)
    cantidad = db.Column(db.Integer, nullable=False)
    precio_unitario = db.Column(db.Float, nullable=False)
    total = db.Column(db.Float, nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'))
    fecha = db.Column(db.DateTime, default=datetime.now)
    
    articulo = db.relationship('Articulo')
    usuario = db.relationship('Usuario')

class CompraProveedor(db.Model):
    __tablename__ = 'compras_proveedores'
    id = db.Column(db.Integer, primary_key=True)
    proveedor_id = db.Column(db.Integer, db.ForeignKey('proveedores.id'), nullable=False)
    articulo_id = db.Column(db.Integer, db.ForeignKey('articulos.id'), nullable=False)
    cantidad = db.Column(db.Integer, nullable=False)
    precio_unitario = db.Column(db.Float, nullable=False)
    total = db.Column(db.Float, nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'))
    fecha = db.Column(db.DateTime, default=datetime.now)
    
    proveedor = db.relationship('Proveedor')
    articulo = db.relationship('Articulo')
    usuario = db.relationship('Usuario')

class Gasto(db.Model):
    __tablename__ = 'gastos'
    id = db.Column(db.Integer, primary_key=True)
    descripcion = db.Column(db.String(200), nullable=False)
    monto = db.Column(db.Float, nullable=False)
    categoria = db.Column(db.String(100), default='Otros')
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'))
    fecha = db.Column(db.DateTime, default=datetime.now)
    
    usuario = db.relationship('Usuario')

# ==================== DECORADORES ====================

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# ==================== RUTAS DE AUTENTICACIÓN ====================

@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        
        usuario = Usuario.query.filter_by(email=email).first()
        
        if usuario and usuario.check_password(password) and usuario.activo:
            session['user_id'] = usuario.id
            session['user_name'] = usuario.nombre
            return jsonify({'success': True, 'redirect': url_for('dashboard')})
        
        return jsonify({'success': False, 'message': 'Email o contraseña incorrectos'}), 401
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        data = request.get_json()
        nombre = data.get('nombre')
        email = data.get('email')
        password = data.get('password')
        
        if Usuario.query.filter_by(email=email).first():
            return jsonify({'success': False, 'message': 'El email ya está registrado'}), 400
        
        usuario = Usuario(nombre=nombre, email=email)
        usuario.set_password(password)
        
        db.session.add(usuario)
        db.session.commit()
        
        return jsonify({'success': True, 'message': 'Usuario registrado exitosamente'})
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# ==================== RUTAS DEL DASHBOARD ====================

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/dashboard-stats')
@login_required
def dashboard_stats():
    total_articulos = Articulo.query.filter_by(activo=True).count()
    total_proveedores = Proveedor.query.filter_by(activo=True).count()
    
    ventas_hoy = db.session.query(db.func.sum(Venta.total)).filter(
        db.func.date(Venta.fecha) == datetime.now().date()
    ).scalar() or 0
    
    compras_hoy = db.session.query(db.func.sum(CompraProveedor.total)).filter(
        db.func.date(CompraProveedor.fecha) == datetime.now().date()
    ).scalar() or 0
    
    ganancia_hoy = ventas_hoy - compras_hoy
    
    articulos_bajo_stock = Articulo.query.filter(
        Articulo.cantidad <= 5,
        Articulo.activo == True
    ).count()
    
    return jsonify({
        'total_articulos': total_articulos,
        'total_proveedores': total_proveedores,
        'ventas_hoy': ventas_hoy,
        'compras_hoy': compras_hoy,
        'ganancia_hoy': ganancia_hoy,
        'bajo_stock': articulos_bajo_stock
    })

# ==================== RUTAS ARTÍCULOS ====================

@app.route('/articulos')
@login_required
def articulos():
    return render_template('articulos.html')

@app.route('/api/articulos', methods=['GET', 'POST'])
@login_required
def api_articulos():
    if request.method == 'POST':
        data = request.get_json()
        
        articulo = Articulo(
            nombre=data.get('nombre'),
            descripcion=data.get('descripcion'),
            cantidad=data.get('cantidad', 0),
            precio_compra=data.get('precio_compra'),
            precio_venta=data.get('precio_venta'),
            categoria=data.get('categoria', 'Golosinas'),
            proveedor_id=data.get('proveedor_id')
        )
        
        db.session.add(articulo)
        db.session.commit()
        
        return jsonify({'success': True, 'message': 'Artículo creado', 'id': articulo.id})
    
    articulos = Articulo.query.filter_by(activo=True).all()
    return jsonify([{
        'id': a.id,
        'nombre': a.nombre,
        'descripcion': a.descripcion,
        'cantidad': a.cantidad,
        'precio_compra': a.precio_compra,
        'precio_venta': a.precio_venta,
        'categoria': a.categoria,
        'proveedor': a.proveedor.nombre if a.proveedor else 'Sin asignar',
        'ganancia_unitaria': a.precio_venta - a.precio_compra
    } for a in articulos])

@app.route('/api/articulos/<int:id>', methods=['GET', 'PUT', 'DELETE'])
@login_required
def api_articulo_detail(id):
    articulo = Articulo.query.get_or_404(id)
    
    if request.method == 'GET':
        return jsonify({
            'id': articulo.id,
            'nombre': articulo.nombre,
            'descripcion': articulo.descripcion,
            'cantidad': articulo.cantidad,
            'precio_compra': articulo.precio_compra,
            'precio_venta': articulo.precio_venta,
            'categoria': articulo.categoria,
            'proveedor_id': articulo.proveedor_id
        })
    
    elif request.method == 'PUT':
        data = request.get_json()
        articulo.nombre = data.get('nombre', articulo.nombre)
        articulo.descripcion = data.get('descripcion', articulo.descripcion)
        articulo.cantidad = data.get('cantidad', articulo.cantidad)
        articulo.precio_compra = data.get('precio_compra', articulo.precio_compra)
        articulo.precio_venta = data.get('precio_venta', articulo.precio_venta)
        articulo.categoria = data.get('categoria', articulo.categoria)
        articulo.proveedor_id = data.get('proveedor_id', articulo.proveedor_id)
        
        db.session.commit()
        return jsonify({'success': True, 'message': 'Artículo actualizado'})
    
    elif request.method == 'DELETE':
        articulo.activo = False
        db.session.commit()
        return jsonify({'success': True, 'message': 'Artículo eliminado'})

# ==================== RUTAS PROVEEDORES ====================

@app.route('/proveedores')
@login_required
def proveedores():
    return render_template('proveedores.html')

@app.route('/api/proveedores', methods=['GET', 'POST'])
@login_required
def api_proveedores():
    if request.method == 'POST':
        data = request.get_json()
        
        proveedor = Proveedor(
            nombre=data.get('nombre'),
            contacto=data.get('contacto'),
            telefono=data.get('telefono'),
            email=data.get('email'),
            direccion=data.get('direccion')
        )
        
        db.session.add(proveedor)
        db.session.commit()
        
        return jsonify({'success': True, 'message': 'Proveedor creado', 'id': proveedor.id})
    
    proveedores = Proveedor.query.filter_by(activo=True).all()
    return jsonify([{
        'id': p.id,
        'nombre': p.nombre,
        'contacto': p.contacto,
        'telefono': p.telefono,
        'email': p.email,
        'direccion': p.direccion,
        'articulos': len(p.articulos)
    } for p in proveedores])

@app.route('/api/proveedores/<int:id>', methods=['GET', 'PUT', 'DELETE'])
@login_required
def api_proveedor_detail(id):
    proveedor = Proveedor.query.get_or_404(id)
    
    if request.method == 'GET':
        return jsonify({
            'id': proveedor.id,
            'nombre': proveedor.nombre,
            'contacto': proveedor.contacto,
            'telefono': proveedor.telefono,
            'email': proveedor.email,
            'direccion': proveedor.direccion
        })
    
    elif request.method == 'PUT':
        data = request.get_json()
        proveedor.nombre = data.get('nombre', proveedor.nombre)
        proveedor.contacto = data.get('contacto', proveedor.contacto)
        proveedor.telefono = data.get('telefono', proveedor.telefono)
        proveedor.email = data.get('email', proveedor.email)
        proveedor.direccion = data.get('direccion', proveedor.direccion)
        
        db.session.commit()
        return jsonify({'success': True, 'message': 'Proveedor actualizado'})
    
    elif request.method == 'DELETE':
        proveedor.activo = False
        db.session.commit()
        return jsonify({'success': True, 'message': 'Proveedor eliminado'})

# ==================== RUTAS VENTAS ====================

@app.route('/ventas')
@login_required
def ventas():
    return render_template('ventas.html')

@app.route('/api/ventas', methods=['GET', 'POST'])
@login_required
def api_ventas():
    if request.method == 'POST':
        data = request.get_json()
        articulo_id = data.get('articulo_id')
        cantidad = data.get('cantidad')
        
        articulo = Articulo.query.get_or_404(articulo_id)
        
        if articulo.cantidad < cantidad:
            return jsonify({'success': False, 'message': 'Stock insuficiente'}), 400
        
        venta = Venta(
            articulo_id=articulo_id,
            cantidad=cantidad,
            precio_unitario=articulo.precio_venta,
            total=articulo.precio_venta * cantidad,
            usuario_id=session.get('user_id')
        )
        
        articulo.cantidad -= cantidad
        db.session.add(venta)
        db.session.commit()
        
        return jsonify({'success': True, 'message': 'Venta registrada', 'id': venta.id})
    
    ventas = Venta.query.all()
    return jsonify([{
        'id': v.id,
        'articulo': v.articulo.nombre,
        'cantidad': v.cantidad,
        'precio_unitario': v.precio_unitario,
        'total': v.total,
        'usuario': v.usuario.nombre if v.usuario else 'Sistema',
        'fecha': v.fecha.strftime('%d/%m/%Y %H:%M')
    } for v in ventas])

# ==================== RUTAS COMPRAS A PROVEEDORES ====================

@app.route('/compras')
@login_required
def compras():
    return render_template('compras.html')

@app.route('/api/compras', methods=['GET', 'POST'])
@login_required
def api_compras():
    if request.method == 'POST':
        data = request.get_json()
        
        compra = CompraProveedor(
            proveedor_id=data.get('proveedor_id'),
            articulo_id=data.get('articulo_id'),
            cantidad=data.get('cantidad'),
            precio_unitario=data.get('precio_unitario'),
            total=data.get('cantidad') * data.get('precio_unitario'),
            usuario_id=session.get('user_id')
        )
        
        articulo = Articulo.query.get(data.get('articulo_id'))
        articulo.cantidad += data.get('cantidad')
        
        db.session.add(compra)
        db.session.commit()
        
        return jsonify({'success': True, 'message': 'Compra registrada', 'id': compra.id})
    
    compras = CompraProveedor.query.all()
    return jsonify([{
        'id': c.id,
        'proveedor': c.proveedor.nombre,
        'articulo': c.articulo.nombre,
        'cantidad': c.cantidad,
        'precio_unitario': c.precio_unitario,
        'total': c.total,
        'usuario': c.usuario.nombre if c.usuario else 'Sistema',
        'fecha': c.fecha.strftime('%d/%m/%Y %H:%M')
    } for c in compras])

# ==================== RUTAS REPORTES ====================

@app.route('/reportes')
@login_required
def reportes():
    return render_template('reportes.html')

@app.route('/api/reportes/resumen')
@login_required
def reportes_resumen():
    fecha_inicio = request.args.get('fecha_inicio')
    fecha_fin = request.args.get('fecha_fin')
    
    ventas_total = db.session.query(db.func.sum(Venta.total)).scalar() or 0
    compras_total = db.session.query(db.func.sum(CompraProveedor.total)).scalar() or 0
    gastos_total = db.session.query(db.func.sum(Gasto.monto)).scalar() or 0
    
    ganancia = ventas_total - compras_total - gastos_total
    
    return jsonify({
        'ventas_total': ventas_total,
        'compras_total': compras_total,
        'gastos_total': gastos_total,
        'ganancia': ganancia,
        'ganancia_porcentaje': (ganancia / ventas_total * 100) if ventas_total > 0 else 0
    })

@app.route('/api/reportes/productos-mas-vendidos')
@login_required
def productos_mas_vendidos():
    from sqlalchemy import func
    
    resultado = db.session.query(
        Articulo.nombre,
        func.sum(Venta.cantidad).label('total_vendido'),
        func.sum(Venta.total).label('ingresos')
    ).join(Venta).group_by(Venta.articulo_id).order_by(func.sum(Venta.cantidad).desc()).limit(10).all()
    
    return jsonify([{
        'producto': r[0],
        'cantidad_vendida': r[1],
        'ingresos': r[2]
    } for r in resultado])

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # Crear usuario por defecto
        if not Usuario.query.filter_by(email='admin@ariel.com').first():
            admin = Usuario(nombre='Administrador', email='admin@ariel.com')
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
    
    app.run(debug=True)
