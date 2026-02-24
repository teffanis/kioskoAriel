"""
Script para cargar datos de prueba en la base de datos de Kiosko Ariel
Para ejecutar desde el backend: python seed_data.py
"""

from app import app, db, Articulo, Proveedor, Usuario

def seed_data():
    with app.app_context():
        # Limpiar datos existentes (opcional)
        # db.drop_all()
        # db.create_all()

        print("Cargando datos de prueba...")

        # Crear proveedores
        proveedores = [
            Proveedor(
                nombre="Distribuidora Dulces SA",
                contacto="Juan García",
                telefono="555-0101",
                email="juan@dulces.com",
                direccion="Av. Principal 123"
            ),
            Proveedor(
                nombre="Bebidas del Sur",
                contacto="María López",
                telefono="555-0102",
                email="maria@bebidas.com",
                direccion="Calle Secundaria 456"
            ),
            Proveedor(
                nombre="Snacks Premium",
                contacto="Carlos Rodríguez",
                telefono="555-0103",
                email="carlos@snacks.com",
                direccion="Plaza Mayor 789"
            )
        ]

        for proveedor in proveedores:
            existing = Proveedor.query.filter_by(nombre=proveedor.nombre).first()
            if not existing:
                db.session.add(proveedor)
        
        db.session.commit()
        print("✓ Proveedores creados")

        # Crear artículos
        articulos = [
            Articulo(
                nombre="Caramelos Frutales",
                descripcion="Caramelos duros de frutas variadas",
                cantidad=50,
                precio_compra=1.50,
                precio_venta=2.50,
                categoria="Golosinas",
                proveedor_id=Proveedor.query.filter_by(nombre="Distribuidora Dulces SA").first().id
            ),
            Articulo(
                nombre="Chocolate Amargo",
                descripcion="Chocolate de calidad premium",
                cantidad=30,
                precio_compra=2.00,
                precio_venta=3.50,
                categoria="Golosinas",
                proveedor_id=Proveedor.query.filter_by(nombre="Distribuidora Dulces SA").first().id
            ),
            Articulo(
                nombre="Gomitas Ácidas",
                descripcion="Gomitas de sabor ácido",
                cantidad=40,
                precio_compra=0.80,
                precio_venta=1.50,
                categoria="Golosinas",
                proveedor_id=Proveedor.query.filter_by(nombre="Distribuidora Dulces SA").first().id
            ),
            Articulo(
                nombre="Refresco Naranja 500ml",
                descripcion="Bebida refrescante de naranja",
                cantidad=60,
                precio_compra=1.00,
                precio_venta=2.00,
                categoria="Bebidas",
                proveedor_id=Proveedor.query.filter_by(nombre="Bebidas del Sur").first().id
            ),
            Articulo(
                nombre="Jugo Multifruta 250ml",
                descripcion="Jugo natural de múltiples frutas",
                cantidad=45,
                precio_compra=0.75,
                precio_venta=1.50,
                categoria="Bebidas",
                proveedor_id=Proveedor.query.filter_by(nombre="Bebidas del Sur").first().id
            ),
            Articulo(
                nombre="Papas Clásicas",
                descripcion="Papas fritas clásicas saladas",
                cantidad=35,
                precio_compra=1.20,
                precio_venta=2.20,
                categoria="Snacks",
                proveedor_id=Proveedor.query.filter_by(nombre="Snacks Premium").first().id
            ),
            Articulo(
                nombre="Mix de Frutos Secos",
                descripcion="Mezcla de frutos secos variados",
                cantidad=25,
                precio_compra=3.00,
                precio_venta=5.50,
                categoria="Snacks",
                proveedor_id=Proveedor.query.filter_by(nombre="Snacks Premium").first().id
            ),
            Articulo(
                nombre="Chicles Menta",
                descripcion="Chicles de menta sin azúcar",
                cantidad=2,
                precio_compra=0.50,
                precio_venta=1.00,
                categoria="Golosinas",
                proveedor_id=Proveedor.query.filter_by(nombre="Distribuidora Dulces SA").first().id
            ),
        ]

        for articulo in articulos:
            existing = Articulo.query.filter_by(nombre=articulo.nombre).first()
            if not existing:
                db.session.add(articulo)
        
        db.session.commit()
        print("✓ Artículos creados")

        print("\n✅ Datos de prueba cargados exitosamente!")
        print("\nResumen:")
        print(f"  - Proveedores: {Proveedor.query.count()}")
        print(f"  - Artículos: {Articulo.query.count()}")
        print(f"  - Usuarios: {Usuario.query.count()}")

if __name__ == "__main__":
    seed_data()
