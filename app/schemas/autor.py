from pydantic import BaseModel


class AutorBase(BaseModel):
    nome: str
    idade: int
    nacionalidade: str


class AutorCriar(AutorBase):
    pass


class AutorResposta(AutorBase):
    id: int

    class Config:
        from_attributes = True