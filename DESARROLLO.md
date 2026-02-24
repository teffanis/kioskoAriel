# Guía de Desarrollo - Kiosko Ariel

## 🏗️ Arquitectura del Sistema

### Backend (Flask + SQLAlchemy)
```
app.py
├── Modelos (Databases)
│   ├── Usuario
│   ├── Articulo
│   ├── Proveedor
│   ├── Venta
│   ├── CompraProveedor
│   └── Gasto
├── Rutas (API endpoints)
│   ├── Autenticación
│   ├── Artículos
│   ├── Proveedores
│   ├── Ventas
│   ├── Compras
│   └── Reportes
└── Lógica de negocio
    ├── Validación de stock
    ├── Cálculo de ganancias
    └── Generación de reportes
```

### Frontend (HTML5 + CSS3 + JavaScript)
```
templates/
├── login.html              # Autenticación
├── register.html           # Registro
├── dashboard.html          # Panel principal
├── articulos.html          # CRUD de artículos
├── proveedores.html        # CRUD de proveedores
├── ventas.html             # Registro de ventas
├── compras.html            # Registro de compras
└── reportes.html           # Análisis financiero

static/
└── css/
    └── style.css           # Estilos globales
```

## 📊 Estructura de Base de Datos

### Tabla: usuarios
```sql
id (INTEGER PRIMARY KEY)
nombre (VARCHAR)
email (VARCHAR UNIQUE)
contraseña (VARCHAR)
activo (BOOLEAN)
fecha_creacion (DATETIME)
```

### Tabla: articulos
```sql
id (INTEGER PRIMARY KEY)
nombre (VARCHAR UNIQUE)
descripcion (TEXT)
cantidad (INTEGER)
precio_compra (FLOAT)
precio_venta (FLOAT)
categoria (VARCHAR)
proveedor_id (FOREIGN KEY)
activo (BOOLEAN)
fecha_creacion (DATETIME)
```

### Tabla: proveedores
```sql
id (INTEGER PRIMARY KEY)
nombre (VARCHAR UNIQUE)
contacto (VARCHAR)
telefono (VARCHAR)
email (VARCHAR)
direccion (TEXT)
activo (BOOLEAN)
fecha_creacion (DATETIME)
```

### Tabla: ventas
```sql
id (INTEGER PRIMARY KEY)
articulo_id (FOREIGN KEY)
cantidad (INTEGER)
precio_unitario (FLOAT)
total (FLOAT)
usuario_id (FOREIGN KEY)
fecha (DATETIME)
```

### Tabla: compras_proveedores
```sql
id (INTEGER PRIMARY KEY)
proveedor_id (FOREIGN KEY)
articulo_id (FOREIGN KEY)
cantidad (INTEGER)
precio_unitario (FLOAT)
total (FLOAT)
usuario_id (FOREIGN KEY)
fecha (DATETIME)
```

## 🔌 Endpoints API

### Autenticación
- `POST /login` - Iniciar sesión
- `POST /register` - Registro de usuario
- `GET /logout` - Cerrar sesión

### Artículos
- `GET /api/articulos` - Obtener lista de artículos
- `POST /api/articulos` - Crear nuevo artículo
- `GET /api/articulos/<id>` - Obtener detalle
- `PUT /api/articulos/<id>` - Actualizar
- `DELETE /api/articulos/<id>` - Eliminar (marcar como inactivo)

### Proveedores
- `GET /api/proveedores` - Obtener lista
- `POST /api/proveedores` - Crear nuevo
- `GET /api/proveedores/<id>` - Obtener detalle
- `PUT /api/proveedores/<id>` - Actualizar
- `DELETE /api/proveedores/<id>` - Eliminar

### Ventas
- `GET /api/ventas` - Obtener historial
- `POST /api/ventas` - Registrar venta

### Compras
- `GET /api/compras` - Obtener historial
- `POST /api/compras` - Registrar compra

### Reportes
- `GET /api/dashboard-stats` - Estadísticas del dashboard
- `GET /api/reportes/resumen` - Resumen financiero
- `GET /api/reportes/productos-mas-vendidos` - Top productos

## 🚀 Extensiones Recomendadas

### 1. Agregar nueva funcionalidad

Ejemplo: Agregar módulo de clientes frecuentes

```python
# En app.py - agregar modelo
class Cliente(db.Model):
    __tablename__ = 'clientes'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(200), nullable=False)
    telefono = db.Column(db.String(20))
    email = db.Column(db.String(100))
    fecha_registro = db.Column(db.DateTime, default=datetime.now)

# Agregar ruta
@app.route('/api/clientes', methods=['GET', 'POST'])
@login_required
def api_clientes():
    # código
    pass
```

### 2. Agregar tabla de gastos

La tabla de gastos ya existe pero no tiene interfaz. Agregar:
- Página: `frontend/templates/gastos.html`
- Rutas: en `app.py`
- Enlace en navegación

### 3. Exportación a PDF

```bash
pip install reportlab
```

Crear función para generar reportes PDF.

### 4. Autenticación mejorada

- Roles de usuario (Admin, Vendedor, Gerente)
- Permisos por rol
- Auditoría de cambios

## 🧪 Testing

### Cargar datos de prueba

```bash
cd backend
python seed_data.py
```

### Pruebas manuales

1. **Login:** admin@ariel.com / admin123
2. **Crear artículo:** Ir a Artículos → Nuevo
3. **Crear proveedor:** Ir a Proveedores → Nuevo
4. **Registrar venta:** Ir a Ventas → Nueva
5. **Ver reportes:** Dashboard actualiza en tiempo real

## 💾 Configuración

### Cambiar configuración

En `backend/app.py`:

```python
# Base de datos
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///ariel_kiosko.db'

# Secreto de sesión
app.config['SECRET_KEY'] = 'tu-clave-secreta'

# Puerto
app.run(debug=True, port=5000)
```

### Variables de entorno (recomendado)

Crear archivo `.env`:
```
FLASK_ENV=development
SECRET_KEY=tu-clave-secreta
DATABASE_URL=sqlite:///ariel_kiosko.db
```

Usar python-dotenv:
```python
from dotenv import load_dotenv
load_dotenv()
```

## 🐛 Debugging

### Habilitar logs

```python
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)
logger.debug('Mensaje de debug')
```

### Inspeccionar base de datos

```python
# En terminal Python
from app import app, db, Articulo
with app.app_context():
    articulos = Articulo.query.all()
    for a in articulos:
        print(a.nombre, a.cantidad, a.precio_venta)
```

## 📈 Optimizaciones Futuras

### Performance
- [ ] Agregar índices en base de datos
- [ ] Caché de consultas frecuentes
- [ ] Paginación en tablas grandes
- [ ] Lazy loading en relaciones

### Features
- [ ] Búsqueda avanzada
- [ ] Importar/Exportar datos
- [ ] Backup automático
- [ ] Gráficos estadísticos
- [ ] Notificaciones

### Seguridad
- [ ] Rate limiting en API
- [ ] CORS configurado
- [ ] Validación mejorada
- [ ] Encriptación de datos sensibles

## 📚 Recursos

- [Flask Documentation](https://flask.palletsprojects.com/)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/)
- [MDN Web Docs](https://developer.mozilla.org/)
- [SQLite Tutorial](https://www.sqlitetutorial.net/)

## ✅ Checklist de Deployment

- [ ] Cambiar `debug=False` en producción
- [ ] Usar secreto fuerte
- [ ] Configurar CORS si es necesario
- [ ] Backup de base de datos
- [ ] Certificado SSL para HTTPS
- [ ] Variables de entorno configuradas
- [ ] Logs habilitados
- [ ] Usuarios de prueba eliminados
