from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.models.livro import Livro
from app.schemas.livro import LivroCriar, LivroResposta

router = APIRouter(
    prefix="/livros",
    tags=["Livros"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=list[LivroResposta])
def listar_livros(db: Session = Depends(get_db)):
    return db.query(Livro).all()


@router.post("/", response_model=LivroResposta)
def criar_livro(livro: LivroCriar, db: Session = Depends(get_db)):
    novo_livro = Livro(
        titulo=livro.titulo,
        paginas=livro.paginas,
        disponivel=livro.disponivel,
        autor_id=livro.autor_id
    )

    db.add(novo_livro)
    db.commit()
    db.refresh(novo_livro)

    return novo_livro