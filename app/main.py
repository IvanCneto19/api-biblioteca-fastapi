from fastapi import FastAPI

from app.routers.autor import router as autor_router
from app.routers.livro import router as livro_router

app = FastAPI(
    title="API Biblioteca",
    description="API simples de biblioteca usando FastAPI",
    version="1.0"
)

app.include_router(autor_router)
app.include_router(livro_router)


@app.get("/")
def inicio():
    return {
        "mensagem": "API da biblioteca funcionando com sucesso"
    }