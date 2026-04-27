# config.py

# Tu URL de Render (asegúrate de que termine en /api/v1/products)
API_URL = "https://smartcart-b2b.onrender.com/api/v1/products"

# Lista de productos que quieres que el bot busque automáticamente
# Puedes agregar todos los que quieras aquí siguiendo el mismo formato
PRODUCTOS_A_MONITOREAR = [
    {
        "id": "EAN-7801610001072", # Ejemplo: Aceite de Maravilla
        "name": "Aceite de Maravilla 1L",
        "categoria_id": "C-10",
        "categoria_nombre": "Abarrotes",
        "url_jumbo": "https://www.jumbo.cl/aceite-naturas-maravilla-1-l/p"
    }
]
