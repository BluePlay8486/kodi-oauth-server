from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.routes.auth_routes import router as auth_router
from src.utils.cache import cache

app = FastAPI(
    title="Kodi OAuth Server",
    version="1.0.0",
    description="Servidor OAuth personalizado para integrar Google Drive ao Kodi."
)

# CORS — permite CloudDrive + navegadores externos
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Pode restringir depois
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rotas
app.include_router(auth_router)


@app.get("/")
async def root():
    return {
        "status": "online",
        "service": "Kodi OAuth Server",
        "cache_items": len(cache)
}
