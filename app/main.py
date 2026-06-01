from fastapi import FastAPI

from app.core.database import Base, engine
from app.models.autor import Autor
from app.models.livro import Livro
from app.routers.autor import router as autor_router
from app.routers.livro import router as livro_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Biblioteca",
    description="API simples de biblioteca usando FastAPI, SQLAlchemy e SQLite",
    version="2.0"
)

app.include_router(autor_router)
app.include_router(livro_router)


@app.get("/")
def inicio():
    return {
        "mensagem": "API da biblioteca funcionando com banco de dados"
    }