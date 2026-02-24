## 🚀 INICIO RÁPIDO - Kiosko Ariel

### requirements Windows (Admin)
```
python --version
```

### 1️⃣ INSTALAR DEPENDENCIAS

```bash
cd c:\Users\MARIO ORTIZ\Documents\Ariel\backend
pip install -r requirements.txt
```

O simplemente ejecuta:
- **Windows:** Doble click en `iniciar.bat`
- **Linux/Mac:** `bash iniciar.sh`

---

### 2️⃣ EJECUTAR APLICACIÓN

```bash
cd c:\Users\MARIO ORTIZ\Documents\Ariel\backend
python app.py
```

**Output esperado:**
```
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

---

### 3️⃣ ACCEDER AL SISTEMA

Abre tu navegador y ve a: **http://localhost:5000**

---

### 4️⃣ DATOS DE ACCESO

```
📧 Email: admin@ariel.com
🔐 Contraseña: admin123
```

---

### 5️⃣ CARGAR DATOS DE PRUEBA (Opcional)

```bash
cd c:\Users\MARIO ORTIZ\Documents\Ariel\backend
python seed_data.py
```

Esto cargará:
- 3 proveedores de ejemplo
- 8 productos de ejemplo
- Stock inicial

---

## 📂 ESTRUCTURA DEL PROYECTO

```
c:\Users\MARIO ORTIZ\Documents\Ariel\
│
├── 📄 README.md                    ← Documentación completa
├── 📄 MANUAL_USUARIO.md            ← Guía de uso
├── 📄 DESARROLLO.md                ← Guía técnica
├── 📄 QUICK_START.md               ← Este archivo
├── 🔧 iniciar.bat                  ← Script Windows
├── 🔧 iniciar.sh                   ← Script Linux/Mac
│
├── 📁 backend/
│   ├── 🐍 app.py                   ← Aplicación principal
│   ├── 🐍 seed_data.py             ← Datos de prueba
│   └── 📋 requirements.txt
│
├── 📁 frontend/
│   ├── 📁 templates/               ← Páginas HTML
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── dashboard.html
│   │   ├── articulos.html
│   │   ├── proveedores.html
│   │   ├── ventas.html
│   │   ├── compras.html
│   │   └── reportes.html
│   └── 📁 static/
│       └── css/
│           └── style.css           ← Estilos
│
└── 📁 database/
    └── ariel_kiosko.db             ← Base de datos SQLite (se crea automáticamente)
```

---

## ⚙️ CONFIGURACIÓN

### Puertos
- Por defecto: `5000`
- Para cambiar, edita `backend/app.py`:
  ```python
  app.run(debug=True, port=5001)  # Cambiar a 5001
  ```

### Base de Datos
- Tipo: SQLite
- Ubicación: `database/ariel_kiosko.db`
- Se crea automáticamente al iniciar

### Secreto de Sesión
- Por seguridad, en producción cambiar:
  ```python
  app.config['SECRET_KEY'] = 'una-clave-muy-segura-y-larga'
  ```

---

## ✨ CARACTERÍSTICAS

✅ Autenticación de usuarios con contraseñas encriptadas
✅ Gestión completa de artículos/golosinas
✅ Control de inventario en tiempo real
✅ Gestión de proveedores
✅ Registro de ventas
✅ Registro de compras a proveedores
✅ Reportes financieros
✅ Dashboard con estadísticas
✅ Alertas de stock bajo
✅ Historial completo de transacciones
✅ Interfaz responsiva
✅ Cálculo automático de ganancias

---

## 🔐 SEGURIDAD

- Contraseñas hasheadas (no se guardan en plano)
- Sesiones de usuario
- Validación en servidor y cliente
- Registro de quién realiza cada acción

---

## 📊 MÓDULOS

### Dashboard
- Resumen diario
- Estadísticas principales
- Alertas de bajo stock
- Accesos rápidos

### Artículos
- CRUD completo
- Búsqueda y filtrado
- Control de categorías
- Vinculación con proveedores

### Proveedores  
- CRUD completo
- Información de contacto
- Relación con productos

### Ventas
- Registro con validación de stock
- Historial completo
- Cálculo de totales

### Compras
- Registro a proveedores
- Actualización automática de stock
- Historial de transacciones

### Reportes
- Resumen financiero
- Productos más vendidos
- Análisis de rentabilidad

---

## 🐛 TROUBLESHOOTING

### Python no se reconoce
```bash
# Windows - Verificar
python --version

# Linux/Mac
python3 --version
```

### Puerto 5000 ocupado
```bash
# Windows - Ver qué usa el puerto
netstat -ano | findstr :5000

# Linux/Mac
lsof -i :5000

# Cambiar puerto en app.py
app.run(port=5001)
```

### ModuleNotFoundError
```bash
# Reinstalar dependencias
pip install -r requirements.txt --force-reinstall
```

### Base de datos corrupta
```bash
# Simplemente eliminar y se recrea
del database/ariel_kiosko.db
# Reiniciar la aplicación
```

---

## 📱 ACCESO REMOTO

Para acceder desde otro dispositivo en la red local:

1. Editar `backend/app.py`:
   ```python
   app.run(debug=True, host='0.0.0.0', port=5000)
   ```

2. Encontrar IP de tu máquina:
   - Windows: `ipconfig` 
   - Linux/Mac: `ifconfig`

3. Desde otro dispositivo: `http://tu-ip:5000`

---

## 📈 PRÓXIMOS PASOS

1. Crear más usuarios con `admin@ariel.com`
2. Agregar tus proveedores reales
3. Importar tu catálogo de productos
4. Comenzar a registrar ventas
5. Consultar reportes para optimizar

---

## 📞 SOPORTE

- Documentación: [README.md](README.md)
- Manual de usuario: [MANUAL_USUARIO.md](MANUAL_USUARIO.md)
- Guía técnica: [DESARROLLO.md](DESARROLLO.md)

---

**¡Listo! El kiosko Ariel está configurado y listo para usar.** 🎉

¿Preguntas? Revisa los documentos de ayuda o reinicia el server.
