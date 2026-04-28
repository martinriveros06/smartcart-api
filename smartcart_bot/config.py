# config.py

# Tu URL de Render (asegúrate de que termine en /api/v1/products)
API_URL = "https://smartcart-b2b.onrender.com/api/v1/products"

# Lista de productos que quieres que el bot busque automáticamente
# Puedes agregar todos los que quieras aquí siguiendo el mismo formato
PRODUCTOS_A_MONITOREAR = [
    # ABARROTES
    {"id": "EAN-7801610001072", "name": "Aceite Maravilla 1L", "categoria_id": "C-10", "categoria_nombre": "Abarrotes"},
    {"id": "EAN-7801111000001", "name": "Arroz Grado 1", "categoria_id": "C-10", "categoria_nombre": "Abarrotes"},
    {"id": "EAN-7801111000002", "name": "Fideos Espirales", "categoria_id": "C-10", "categoria_nombre": "Abarrotes"},
    
    # LACTEOS
    {"id": "EAN-7801222000004", "name": "Leche Nido 5+ 700g", "categoria_id": "C-20", "categoria_nombre": "Lacteos"},
    {"id": "EAN-7801222000001", "name": "Leche Entera 1L", "categoria_id": "C-20", "categoria_nombre": "Lacteos"},
    {"id": "EAN-7801222000002", "name": "Yogurt Batido Frutilla", "categoria_id": "C-20", "categoria_nombre": "Lacteos"},

    # CARNES Y HUEVOS
    {"id": "EAN-7801333000001", "name": "Huevos Blancos 12", "categoria_id": "C-30", "categoria_nombre": "Carnes y Huevos"},
    {"id": "EAN-7801333000002", "name": "Pechuga de Pollo", "categoria_id": "C-30", "categoria_nombre": "Carnes y Huevos"},

    # FRUTAS Y VERDURAS
    {"id": "EAN-7801444000001", "name": "Platano", "categoria_id": "C-40", "categoria_nombre": "Frutas y Verduras"},
    {"id": "EAN-7801444000002", "name": "Palta Hass", "categoria_id": "C-40", "categoria_nombre": "Frutas y Verduras"},

    # BEBIDAS ENERGÉTICAS
    {"id": "EAN-9000000000001", "name": "Red Bull 250ml", "categoria_id": "C-60", "categoria_nombre": "Bebidas"},
    {"id": "EAN-9000000000002", "name": "Monster Energy 473ml", "categoria_id": "C-60", "categoria_nombre": "Bebidas"},
    
    # SNACKS
    {"id": "EAN-9000000000003", "name": "Papas Fritas Lays 200g", "categoria_id": "C-10", "categoria_nombre": "Abarrotes"},
    {"id": "EAN-9000000000004", "name": "Ramitas Saladas", "categoria_id": "C-10", "categoria_nombre": "Abarrotes"},
    
    # AGUAS Y BEBIDAS
    {"id": "EAN-9000000000005", "name": "Bebida Cola Zero 1.5L", "categoria_id": "C-60", "categoria_nombre": "Bebidas"},
    {"id": "EAN-9000000000006", "name": "Agua Mineral Sin Gas 1.5L", "categoria_id": "C-60", "categoria_nombre": "Bebidas"},

    # LIMPIEZA
    {"id": "EAN-7801555000001", "name": "Detergente Ropa", "categoria_id": "C-50", "categoria_nombre": "Limpieza"},
    {"id": "EAN-7801555000002", "name": "Papel Higienico 8 un", "categoria_id": "C-50", "categoria_nombre": "Limpieza"}
]
