from pydantic import BaseModel


class LivroBase(BaseModel):
    titulo: str
    paginas: int
    disponivel: bool
    autor_id: int


class LivroCriar(LivroBase):
    pass


class LivroResposta(LivroBase):
    id: int

    class Config:
        from_attributes = True