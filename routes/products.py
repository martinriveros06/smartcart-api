from fastapi import APIRouter, HTTPException
from typing import List
from database import product_collection
from models.product import ProductModel

# Creamos el router que agrupará estos endpoints
router = APIRouter(
    prefix="/api/v1",
    tags=["Products & Reports"]
)

# 1. Crear o Actualizar producto (Sincronización inteligente)
@router.post("/products", response_model=ProductModel)
async def create_product(product: ProductModel):
    # Convertimos el modelo a diccionario
    product_dict = product.model_dump(by_alias=True)
    
    # Extraemos el primer (y único) registro de precio que manda el bot en este turno
    nuevo_precio = product_dict["price_history"][0]
    
    # Usamos update_one con upsert:
    # Si el EAN no existe, lo crea. Si existe, agrega el nuevo precio al array.
    await product_collection.update_one(
        {"_id": product_dict["_id"]},
        {
            "$set": {
                "name": product_dict["name"],
                "category": product_dict["category"],
                "attributes": product_dict.get("attributes", [])
            },
            # $addToSet agrega al array solo si el objeto no es idéntico, 
            # ideal para no duplicar si corres el bot dos veces seguidas.
            "$addToSet": {
                "price_history": nuevo_precio
            }
        },
        upsert=True
    )
    
    return product

# 2. Obtener producto por ID
@router.get("/products/{id}", response_model=ProductModel)
async def get_product(id: str):
    product = await product_collection.find_one({"_id": id})
    if product:
        return product
    raise HTTPException(status_code=404, detail="Producto no encontrado")

# 3. Búsqueda por categoría ordenada
@router.get("/products/category/{cat_id}", response_model=List[ProductModel])
async def get_products_by_category(cat_id: str):
    cursor = product_collection.find({"category.id": cat_id}).sort("price_history.current_price", 1)
    products = await cursor.to_list(length=50)
    return products

# 4. Agregación para reporte B2B
@router.get("/reports/averages")
async def get_price_averages():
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

# 5. Búsqueda inteligente por nombre
@router.get("/search", response_model=List[ProductModel])
async def search_products_by_name(q: str = ""):
    if not q:
        cursor = product_collection.find().limit(20)
    else:
        query = {"name": {"$regex": q, "$options": "i"}}
        cursor = product_collection.find(query)
    
    products = await cursor.to_list(length=50)
    return products