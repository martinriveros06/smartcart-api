from fastapi import APIRouter, HTTPException
from typing import List
from database import product_collection
from models.product import ProductModel

# Creamos el router que agrupará estos endpoints
router = APIRouter(
    prefix="/api/v1",
    tags=["Products & Reports"]
)

# 1. Crear producto (Endpoint extra para poder inyectar datos a la DB)
@router.post("/products", response_model=ProductModel)
async def create_product(product: ProductModel):
    # Convertimos el modelo a diccionario, respetando el alias "_id"
    product_dict = product.model_dump(by_alias=True)
    
    # Verificamos si ya existe para no duplicar
    existing = await product_collection.find_one({"_id": product_dict["_id"]})
    if existing:
        raise HTTPException(status_code=400, detail="El producto con este EAN ya existe")
        
    await product_collection.insert_one(product_dict)
    return product

# 2. Obtener producto por ID (Criterio 8.1 de tu rúbrica)
@router.get("/products/{id}", response_model=ProductModel)
async def get_product(id: str):
    product = await product_collection.find_one({"_id": id})
    if product:
        return product
    raise HTTPException(status_code=404, detail="Producto no encontrado")

# 3. Búsqueda por categoría ordenada por precio ascendente (Criterio 8.2)
@router.get("/products/category/{cat_id}", response_model=List[ProductModel])
async def get_products_by_category(cat_id: str):
    # Buscamos por categoría y ordenamos por el precio actual (1 = ascendente)
    cursor = product_collection.find({"category.id": cat_id}).sort("price_history.current_price", 1)
    products = await cursor.to_list(length=50)
    return products

# 4. Agregación para reporte B2B de promedio de precios (Criterio 8.4)
@router.get("/reports/averages")
async def get_price_averages():
    # Pipeline de agregación tal cual lo exige el informe
    pipeline = [
        { "$unwind": "$price_history" },
        { "$group": { 
            "_id": "$price_history.supermarket", 
            "avgPrice": { "$avg": "$price_history.current_price" } 
        }}
    ]
    cursor = product_collection.aggregate(pipeline)
    result = await cursor.to_list(length=None)
    return result

# 5. Búsqueda inteligente por nombre (Filtro para el Dashboard)
@router.get("/search", response_model=List[ProductModel])
async def search_products_by_name(q: str = ""):
    if not q:
        # Si no escriben nada, devolvemos los últimos 20 productos
        cursor = product_collection.find().limit(20)
    else:
        # Usamos un Regex (expresión regular) para buscar coincidencias
        # $options: "i" hace que no importe si es mayúscula o minúscula
        query = {"name": {"$regex": q, "$options": "i"}}
        cursor = product_collection.find(query)
    
    products = await cursor.to_list(length=50)
    return products