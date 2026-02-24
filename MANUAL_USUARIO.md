# Manual del Usuario - Kiosko Ariel

## 📖 Índice
1. [Comenzar](#comenzar)
2. [Dashboard](#dashboard)
3. [Gestión de Artículos](#gestión-de-artículos)
4. [Gestión de Proveedores](#gestión-de-proveedores)
5. [Registrar Ventas](#registrar-ventas)
6. [Registrar Compras](#registrar-compras)
7. [Reportes](#reportes)

---

## Comenzar

### Primer Acceso

1. Ejecuta el programa con `iniciar.bat` (Windows) o `iniciar.sh` (Linux/Mac)
2. Abre tu navegador en `http://localhost:5000`
3. Usa las credenciales:
   - **Email:** admin@ariel.com
   - **Contraseña:** admin123

### Crear Nueva Cuenta

1. En la página de login, haz clic en "Regístrate aquí"
2. Completa los campos:
   - Nombre completo
   - Email único
   - Contraseña segura
3. Haz clic en "Registrarse"
4. Vuelve a login e ingresa

---

## Dashboard

### Descripción

Es la pantalla principal que muestra el estado general del kiosko.

### Información Mostrada

- **Artículos:** Total de productos activos
- **Proveedores:** Total de proveedores registrados
- **Ventas Hoy:** Total de dinero vendido hoy
- **Compras Hoy:** Total de dinero gastado en compras hoy
- **Ganancia Hoy:** Diferencia entre ventas y compras
- **Bajo Stock:** Productos con cantidad ≤ 5 unidades

### Acciones Rápidas

Botones para ir directamente a:
- Nueva Venta
- Nuevo Artículo
- Nueva Compra
- Nuevo Proveedor

### Actualización Automática

El dashboard se actualiza automáticamente cada 30 segundos.

---

## Gestión de Artículos

### Acceder

Haz clic en "Artículos" en el menú principal.

### Ver Artículos

Se muestra tabla con:
- Nombre del producto
- Categoría
- Cantidad en stock
- Precio de compra
- Precio de venta
- Ganancia unitaria
- Proveedor asignado

### Crear Artículo

1. Haz clic en "+ Nuevo Artículo"
2. Completa el formulario:
   - **Nombre:** Nombre único del producto
   - **Descripción:** Detalles (opcional)
   - **Categoría:** Golosinas, Bebidas, Snacks, etc.
   - **Cantidad:** Stock inicial
   - **Precio Compra:** Costo de adquirir
   - **Precio Venta:** Precio al cliente
   - **Proveedor:** Selecciona uno (opcional)
3. Haz clic en "Guardar"

### Editar Artículo

1. En la tabla, haz clic en el botón ✏️ (editar)
2. Modifica los datos necesarios
3. Haz clic en "Guardar"

### Eliminar Artículo

1. Haz clic en el botón 🗑️ (eliminar)
2. Confirma la acción

### Buscar y Filtrar

- **Búsqueda:** Escribe en "Buscar artículos" para filtrar por nombre
- **Categoría:** Selecciona categoría para mostrar solo esos productos

### Alerta de Stock Bajo

- Productos con cantidad ≤ 5 aparecen destacados
- Esto indica que es momento de hacer una compra

---

## Gestión de Proveedores

### Acceder

Haz clic en "Proveedores" en el menú principal.

### Ver Proveedores

Se muestra tabla con:
- Nombre del proveedor
- Contacto (persona)
- Teléfono
- Email
- Cantidad de artículos que suministra

### Crear Proveedor

1. Haz clic en "+ Nuevo Proveedor"
2. Completa:
   - **Nombre:** Nombre de la empresa
   - **Contacto:** Persona de contacto
   - **Teléfono:** Número de contacto
   - **Email:** Email del proveedor
   - **Dirección:** Ubicación
3. Haz clic en "Guardar"

### Editar Proveedor

1. Haz clic en ✏️ (editar)
2. Modifica los datos
3. Haz clic en "Guardar"

### Eliminar Proveedor

1. Haz clic en 🗑️ (eliminar)
2. Confirma la acción

### Buscar Proveedores

Usa la barra de búsqueda para filtrar por nombre o teléfono.

---

## Registrar Ventas

### Acceder

Haz clic en "Ventas" en el menú principal.

### Ver Historico de Ventas

Tabla con todas las ventas registradas mostrando:
- Nombre del producto
- Cantidad vendida
- Precio unitario
- Total de la venta
- Usuario que registró
- Fecha y hora

### Registrar Nueva Venta

1. Haz clic en "+ Nueva Venta"
2. En el modal que aparece:
   - **Artículo:** Selecciona de la lista
   - **Cantidad:** Ingresa cantidad a vender
3. Sistema muestra automáticamente:
   - Precio unitario
   - Total de la venta
4. Haz clic en "Registrar Venta"

### Funcionalidades Importantes

- ✅ **Validación de Stock:** No puedes vender más cantidad de la disponible
- ✅ **Actualización Automática:** El stock se reduce automáticamente
- ✅ **Registro de Usuario:** Queda registrado quién realizó la venta
- ✅ **Timestamp:** Se guarda fecha y hora exacta

---

## Registrar Compras

### Acceder

Haz clic en "Compras" en el menú principal.

### Ver Historico de Compras

Tabla con todas las compras a proveedores mostrando:
- Proveedor
- Producto comprado
- Cantidad comprada
- Precio unitario
- Total de la compra
- Usuario que registró
- Fecha y hora

### Registrar Nueva Compra

1. Haz clic en "+ Nueva Compra"
2. En el modal que aparece:
   - **Proveedor:** Selecciona el proveedor
   - **Artículo:** Selecciona el producto
   - **Cantidad:** Ingresa cantidad a comprar
   - **Precio Unitario:** Ingresa precio acordado
3. Sistema calcula automáticamente el total
4. Haz clic en "Registrar Compra"

### Funcionalidades Importantes

- ✅ **Actualización de Stock:** El inventario aumenta automáticamente
- ✅ **Control de Costos:** Se registra precio de compra
- ✅ **Historial:** Queda constancia de todas las compras
- ✅ **Seguimiento de Proveedores:** Puedes ver qué compras a cada proveedor

---

## Reportes

### Acceder

Haz clic en "Reportes" en el menú principal.

### Resumen Financiero

Muestra 4 tarjetas principales:

1. **Ventas Totales:** Dinero total recaudado en ventas
2. **Compras Totales:** Dinero total gastado en compras
3. **Gastos Totales:** Otros gastos operativos
4. **Ganancia Total:** Ventas - Compras - Gastos

### Productos Más Vendidos

Tabla que muestra:
- Nombre del producto (top 10)
- Cantidad vendida en total
- Ingresos totales generados

### Análisis de Rentabilidad

La ganancia total se calcula como:
```
Ganancia = Ventas - Compras - Gastos
```

Un negocio es rentable cuando la ganancia es positiva.

### Porcentaje de Ganancia

Se calcula:
```
% Ganancia = (Ganancia / Ventas) × 100
```

Ejemplo: Si vendes $100 y ganas $20, tienes 20% de ganancia.

---

## 💡 Consejos Operativos

### Gestión Diaria

1. **Mañana:** Revisa el Dashboard para ver nivel de stock
2. **Durante el día:** 
   - Registra todas las ventas
   - Actualiza detalles de productos si es necesario
3. **Fin de día:** 
   - Verifica todas las transacciones
   - Compara dinero en caja con reportes

### Control de Inventory

- Revisa regularmente artículos con bajo stock
- Mantén relación de contactos de proveedores
- Negocia mejores precios basándote en histórico

### Análisis Financiero

- Identifica productos más rentables
- Elimina productos que no venden
- Ajusta precios según demanda

---

## ⚠️ Restricciones

- ❌ No puedes vender más cantidad de la disponible
- ❌ No puedes crear dos artículos con el mismo nombre
- ❌ No puedes crear dos proveedores con el mismo nombre
- ❌ Email debe ser único en el sistema

---

## 🆘 Solución de Problemas

### Olvidé mi contraseña

Como no hay función de "recuperar", contacta al administrador para que resetee tu cuenta.

### No puedo registrar una venta

Posibles causas:
- No hay stock suficiente del artículo
- El artículo está marcado como inactivo

### El dashboard se congela

- Recarga la página (F5)
- Limpia el caché del navegador
- Cierra sesión y vuelve a ingresar

### No puedo agregar un nuevo artículo

Verifica:
- El nombre no exista ya en el sistema
- Todos los campos requeridos estén completos
- La conexión a internet está activa

---

## 📞 Ayuda

Para problemas técnicos, comunícate con el administrador del sistema.

¡Gracias por usar Kiosko Ariel! 🏪✨
