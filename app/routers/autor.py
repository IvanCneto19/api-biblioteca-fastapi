from fastapi import APIRouter

from app.schemas.autor import Autor

router = APIRouter(
    prefix="/autores",
    tags=["Autores"]
)

# Banco de dados fake
autores = []


@router.get("/")
def listar_autores():
    return autores


@router.post("/")
def criar_autor(autor: Autor):
    autores.append(autor)

    return {
        "mensagem": "Autor cadastrado com sucesso",
        "autor": autor
    }


@router.get("/{autor_id}")
def buscar_autor(autor_id: int):
    for autor in autores:
        if autor.id == autor_id:
            return autor

    return {
        "erro": "Autor não encontrado"
    }


@router.put("/{autor_id}")
def atualizar_autor(autor_id: int, novo_autor: Autor):
    for index, autor in enumerate(autores):
        if autor.id == autor_id:
            autores[index] = novo_autor

            return {
                "mensagem": "Autor atualizado com sucesso",
                "autor": novo_autor
            }

    return {
        "erro": "Autor não encontrado"
    }


@router.delete("/{autor_id}")
def deletar_autor(autor_id: int):
    for autor in autores:
        if autor.id == autor_id:
            autores.remove(autor)

            return {
                "mensagem": "Autor removido com sucesso"
            }

    return {
        "erro": "Autor não encontrado"
    }