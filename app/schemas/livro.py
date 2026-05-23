from pydantic import BaseModel


class Livro(BaseModel):
    id: int
    titulo: str
    paginas: int
    disponivel: bool
    autor_id: int