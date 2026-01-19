from sqlalchemy.exc import SQLAlchemyError
from database import Session
from models.pelicula import Pelicula

# ========================
# SERVICIO (READ)
# ========================
def obtener_todos():
    session = Session()
    try:
        return session.query(Pelicula).all()
    finally:
        session.close()

# ========================
# SERVICIO (READ POR ID)
# ========================
def obtener_por_id(pelicula_id: int):  # [NUEVO]
    session = Session()
    try:
        pelicula = session.query(Pelicula).filter(
            Pelicula.id == pelicula_id
        ).first()

        return pelicula  # puede ser objeto o None

    except SQLAlchemyError as e:
        print("❌ Error al obtener película por ID:", e)
        return None

    finally:
        session.close()

# ========================
# SERVICIO (CREATE)
# ========================
def crear(datos: dict):
    session = Session()
    try:
        pelicula = Pelicula(
            titulo=datos["titulo"],
            genero=datos["genero"],
            calificacion=datos["calificacion"]
        )

        session.add(pelicula)
        session.commit()
        session.refresh(pelicula)  # 👈 importante

        return pelicula   # 👈 devuelve el objeto creado

    except SQLAlchemyError as e:
        session.rollback()
        raise e

    finally:
        session.close()
        
        

def actualizar(pelicula_id: int, datos: dict):
    session = Session()
    try:
        pelicula = session.get(Pelicula, pelicula_id)

        if not pelicula:
            return None

        pelicula.titulo = datos["titulo"]
        pelicula.genero = datos["genero"]
        pelicula.calificacion = datos["calificacion"]

        session.commit()
        session.refresh(pelicula)
        
        return pelicula

    except SQLAlchemyError as e:
        session.rollback()
        print("❌ Error al actualizar:", e)
        return None

    finally:
        session.close()
        
        

def eliminar(pelicula_id: int) -> bool:
    session = Session()
    try:
        pelicula = session.get(Pelicula, pelicula_id)  # SQLAlchemy 2.0 OK

        if not pelicula:
            return False

        session.delete(pelicula)
        session.commit()   # 🔥 ESTO ES LO QUE TE FALTABA

        return True

    except Exception as e:
        print("ERROR AL ELIMINAR:", e)
        session.rollback()
        return False

    finally:
        session.close()
        
        
# if __name__ == "__main__":    
#     ok = eliminar(5)
#     print("Eliminado:", ok)

# if __name__ == "__main__":  # [NUEVO]
#     pelicula = obtener_por_id(8)

#     if pelicula:
#         print("🎬 Película encontrada:")
#         print(
#             pelicula.id,
#             pelicula.titulo,
#             pelicula.genero,
#             pelicula.calificacion
#         )
#     else:
#         print("⚠️ Película no encontrada")