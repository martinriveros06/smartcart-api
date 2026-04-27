from fastapi import FastAPI
from contextlib import asynccontextmanager
from database import client
from routes.products import router as products_router
# 1. Herramienta nueva para servir HTML
from fastapi.responses import FileResponse 

@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        await client.admin.command('ping')
        print("✅ ¡Conexión a MongoDB Atlas establecida con éxito!")
    except Exception as e:
        print(f"❌ Error al conectar a MongoDB: {e}")
    yield
    client.close()
    print("🔌 Conexión a MongoDB cerrada de forma segura.")

app = FastAPI(
    title="SmartCart API",
    description="API de Inteligencia y Comparación de Precios de Supermercados",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(products_router)

# 2. Tu nuevo endpoint visual
@app.get("/dashboard")
async def get_dashboard():
    return FileResponse("frontend/index.html")

@app.get("/")
async def root():
    return {"mensaje": "Bienvenido a la API de SmartCart. Motor y FastAPI funcionando al 100%."}