from sqlalchemy import Column, Integer, String

from app.core.database import Base


class Autor(Base):
    __tablename__ = "autores"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String)
    idade = Column(Integer)
    nacionalidade = Column(String)