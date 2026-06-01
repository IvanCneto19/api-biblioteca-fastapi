from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.models.autor import Autor
from app.schemas.autor import AutorCriar, AutorResposta

router = APIRouter(
    prefix="/autores",
    tags=["Autores"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=list[AutorResposta])
def listar_autores(db: Session = Depends(get_db)):
    return db.query(Autor).all()


@router.post("/", response_model=AutorResposta)
def criar_autor(autor: AutorCriar, db: Session = Depends(get_db)):
    novo_autor = Autor(
        nome=autor.nome,
        idade=autor.idade,
        nacionalidade=autor.nacionalidade
    )

    db.add(novo_autor)
    db.commit()
    db.refresh(novo_autor)

    return novo_autor