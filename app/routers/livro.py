from fastapi import APIRouter

from app.schemas.livro import Livro

router = APIRouter(
    prefix="/livros",
    tags=["Livros"]
)

# Banco de dados fake
livros = []


@router.get("/")
def listar_livros():
    return livros


@router.post("/")
def criar_livro(livro: Livro):
    livros.append(livro)

    return {
        "mensagem": "Livro cadastrado com sucesso",
        "livro": livro
    }


@router.get("/{livro_id}")
def buscar_livro(livro_id: int):
    for livro in livros:
        if livro.id == livro_id:
            return livro

    return {
        "erro": "Livro não encontrado"
    }


@router.put("/{livro_id}")
def atualizar_livro(livro_id: int, novo_livro: Livro):
    for index, livro in enumerate(livros):
        if livro.id == livro_id:
            livros[index] = novo_livro

            return {
                "mensagem": "Livro atualizado com sucesso",
                "livro": novo_livro
            }

    return {
        "erro": "Livro não encontrado"
    }


@router.delete("/{livro_id}")
def deletar_livro(livro_id: int):
    for livro in livros:
        if livro.id == livro_id:
            livros.remove(livro)

            return {
                "mensagem": "Livro removido com sucesso"
            }

    return {
        "erro": "Livro não encontrado"
    }