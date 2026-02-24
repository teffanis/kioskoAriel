# 🏪 Kiosko Ariel - Sistema de Gestión

Sistema completo de gestión para kioscos especializado en golosinas y artículos, con control de inventario, proveedores, ventas, compras y reportes financieros.

## ✨ Características

### 👤 Autenticación
- Registro e inicio de sesión de usuarios
- Contraseñas encriptadas
- Gestión de permisos

### 📦 Gestión de Artículos
- Crear, editar y eliminar productos
- Control de cantidad (Stock)
- Categorización de productos (Golosinas, Bebidas, Snacks, etc.)
- Precios de compra y venta
- Cálculo automático de ganancia por unidad
- Alerta de stock bajo (≤5 unidades)

### 🏢 Gestión de Proveedores
- Registro de proveedores con contacto
- Teléfono, email y dirección
- Vinculación de productos con proveedores
- Registro completo de información

### 💰 Gestión de Ventas
- Registro rápido de ventas
- Control automático de stock
- Historial completo de transacciones
- Información del usuario que realizó la venta
- Cálculo automático de totales

### 📥 Gestión de Compras
- Registro de compras a proveedores
- Actualización automática de inventario
- Seguimiento de costos
- Historial de transacciones

### 📊 Reportes y Análisis
- Resumen financiero (Ventas, Compras, Gastos, Ganancias)
- Productos más vendidos
- Análisis de rentabilidad
- Indicadores en tiempo real

### 📈 Dashboard
- Vista general del negocio
- Estadísticas en tiempo real
- Alertas de bajo stock
- Acciones rápidas

## 🛠️ Requisitos

- Python 3.8+
- pip (gestor de paquetes de Python)
- Windows, macOS o Linux

## 📝 Instalación

### 1. Instalar dependencias

```bash
cd c:\Users\MARIO ORTIZ\Documents\Ariel\backend
pip install -r requirements.txt
```

### 2. Ejecutar la aplicación

```bash
python app.py
```

La aplicación estará disponible en: **http://localhost:5000**

## 🔐 Credenciales de Demostración

- **Email:** admin@ariel.com
- **Contraseña:** admin123

## 📁 Estructura del Proyecto

```
Ariel/
├── backend/
│   ├── app.py              # Aplicación principal Flask
│   └── requirements.txt     # Dependencias Python
├── frontend/
│   ├── templates/          # Plantillas HTML
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── dashboard.html
│   │   ├── articulos.html
│   │   ├── proveedores.html
│   │   ├── ventas.html
│   │   ├── compras.html
│   │   └── reportes.html
│   └── static/
│       └── css/
│           └── style.css   # Estilos CSS
└── database/
    └── ariel_kiosko.db     # Base de datos SQLite (se crea automáticamente)
```

## 🗄️ Base de Datos

El proyecto utiliza **SQLite** que se crea automáticamente la primera vez que se ejecuta.

### Tablas principales:
- `usuarios` - Registro de usuarios del sistema
- `articulos` - Catálogo de productos
- `proveedores` - Registro de proveedores
- `ventas` - Historial de ventas
- `compras_proveedores` - Historial de compras a proveedores
- `gastos` - Registro de gastos operativos

## 💡 Funcionalidades Principales

### Dashboard
- Resumen rápido de estadísticas
- Números de artículos y proveedores
- Ventas y compras del día
- Ganancia del día
- Contador de productos con bajo stock

### Articulos
- Búsqueda y filtrado por categoría
- Gestión CRUD completa
- Visualización de Stock, precios y ganancias
- Información del proveedor

### Proveedores
- Búsqueda de proveedores
- Gestión de contactos
- Visualización de productos asociados

### Ventas
- Registro rápido con validación de stock
- Cálculo automático de totales
- Historial completo

### Compras
- Registro de compras a proveedores
- Actualización automática de inventario
- Seguimiento de costos

### Reportes
- Resumen financiero general
- Top 10 productos más vendidos
- Cálculo de ganancias
- Análisis de rentabilidad

## 🚀 Casos de Uso

### Inicio de Día
1. Revisar el Dashboard para ver el estado del kiosko
2. Verificar productos con bajo stock
3. Planificar compras si es necesario

### Venta de Producto
1. Ir a la sección "Ventas"
2. Seleccionar el producto
3. Indicar cantidad
4. El sistema registra y actualiza el stock automáticamente

### Compra a Proveedor
1. Ir a "Compras"
2. Seleccionar proveedor y producto
3. Indicar cantidad y precio
4. El stock se actualiza automáticamente

### Análisis de Negocio
1. Consultar Reportes para ver ganancias
2. Identificar productos más vendidos
3. Tomar decisiones basadas en datos

## ⚙️ Características Técnicas

- **Backend:** Flask + SQLAlchemy
- **Frontend:** HTML5, CSS3, JavaScript vanilla
- **Base de Datos:** SQLite
- **Autenticación:** Contraseñas hasheadas con Werkzeug
- **API:** RESTful JSON

## 📱 Interfaz Responsiva

La aplicación funciona en:
- 💻 Computadoras de escritorio
- 📱 Tablets
- 📲 Dispositivos móviles

## 🔄 Actualizaciones en Tiempo Real

- Los datos se actualizan automáticamente
- Dashboard refresca cada 30 segundos
- Historial de ventas refresca cada 10 segundos

## 🛡️ Seguridad

- Contraseñas encriptadas
- Sesiones de usuario
- Validación de stock antes de ventas
- Registro de auditoría (usuario que realiza la acción)

## 💾 Backup de Base de Datos

Para hacer backup de la base de datos:
```bash
copy "c:\Users\MARIO ORTIZ\Documents\Ariel\database\ariel_kiosko.db" "c:\Users\MARIO ORTIZ\Documents\Ariel\database\ariel_kiosko_backup.db"
```

## 🐛 Troubleshooting

### Error: "ModuleNotFoundError"
```bash
pip install -r requirements.txt
```

### Error: Puerto 5000 ocupado
Cambiar puerto en app.py:
```python
app.run(debug=True, port=5001)
```

### Base de datos corrupta
Eliminar el archivo `database/ariel_kiosko.db` y ejecutar de nuevo (se recrea automáticamente)

## 📞 Soporte

Para consultas o problemas, verifica que:
1. Python esté instalado (`python --version`)
2. Las dependencias estén instaladas (`pip list`)
3. No haya otro proceso usando puerto 5000
4. Tengas permisos de escritura en la carpeta del proyecto

## 📈 Próximas Mejoras

- [ ] Exportación de reportes a PDF/Excel
- [ ] Gráficos estadísticos avanzados
- [ ] Notificaciones por stock bajo
- [ ] Multi-sucursales
- [ ] Integración con sistemas de pago
- [ ] App móvil nativa

## 📄 Licencia

Proyecto de gestión desarrollado para Kiosko Ariel - 2026

---

¡Gracias por usar Kiosko Ariel! 🚀
# kIioskoAriel
