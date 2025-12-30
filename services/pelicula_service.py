from sqlalchemy.exc import SQLAlchemyError
from database import Session
from models.pelicula import Pelicula

def obtener_todos():
    session = Session()
    try:
        return session.query(Pelicula).all()
    finally:
        session.close()


def crear(datos):
    session = Session()
    try:
        pelicula = Pelicula(
            titulo=datos["titulo"],
            genero=datos["genero"],
            calificacion=datos["calificacion"]
        )

        session.add(pelicula)
        session.commit()          # 🔥 AQUÍ SE GUARDA
        session.refresh(pelicula)
        return pelicula

    except SQLAlchemyError as e:
        session.rollback()
        raise e

    finally:
        session.close()
