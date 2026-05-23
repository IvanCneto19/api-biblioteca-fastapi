from pydantic import BaseModel


class Autor(BaseModel):
    id: int
    nome: str
    idade: int
    nacionalidade: str