import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

# Obtener la URI de MongoDB
MONGO_URL = os.getenv("MONGODB_URL")

# Inicializar el cliente asíncrono de MongoDB
client = AsyncIOMotorClient(MONGO_URL)

# Seleccionar la base de datos (se creará sola cuando insertemos algo)
database = client.smartcart_db

# Seleccionar la colección principal (nuestra tabla de productos)
product_collection = database.get_collection("products")
