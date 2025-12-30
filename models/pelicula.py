from sqlalchemy import Column, Integer, String
from database import Base



class Pelicula(Base):
    __tablename__ = "peliculas"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(150), nullable=False)
    genero = Column(String(50), nullable=False)
    calificacion = Column(Integer, nullable=False)

    def __repr__(self):
        return f"<Pelicula(titulo='{self.titulo}', calificacion={self.calificacion})>"