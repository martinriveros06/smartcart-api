from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

# Modelo para el "Attribute Pattern" (Atributos dinámicos como peso, volumen, talla)
class ProductAttribute(BaseModel):
    k: str = Field(..., description="Nombre del atributo (ej. 'volumen')")
    v: str = Field(..., description="Valor del atributo (ej. '1 Litro')")

# Modelo para la Categoría (Extended Reference Pattern)
class Category(BaseModel):
    id: str = Field(..., description="ID de la categoría (ej. 'C-10')")
    name: str = Field(..., description="Nombre de la categoría (ej. 'Abarrotes')")

# Modelo para el historial de precios y el "Bucket Pattern"
class PriceHistory(BaseModel):
    supermarket: str = Field(..., description="Nombre del supermercado (ej. 'Jumbo', 'Santa Isabel')")
    current_price: float = Field(..., description="Precio actual del producto")
    last_updated: datetime = Field(default_factory=datetime.utcnow, description="Fecha de última actualización")
    history_bucket: str = Field(..., description="Referencia al balde histórico (ej. 'history_jumbo_2026')")

# Modelo principal del Producto
class ProductModel(BaseModel):
    id: str = Field(..., alias="_id", description="Código de barras EAN o identificador único")
    name: str = Field(..., description="Nombre del producto")
    category: Category
    attributes: Optional[List[ProductAttribute]] = []
    price_history: List[PriceHistory] = []

    class Config:
        populate_by_name = True
        json_schema_extra = {
            "example": {
                "_id": "EAN-780123456789",
                "name": "Aceite Maravilla 1L",
                "category": { "id": "C-10", "name": "Abarrotes" },
                "attributes": [
                    { "k": "marca", "v": "Natura" },
                    { "k": "volumen", "v": "1 Litro" }
                ],
                "price_history": [
                    {
                        "supermarket": "Jumbo",
                        "current_price": 2500,
                        "history_bucket": "history_jumbo_2026"
                    }
                ]
            }
        }
