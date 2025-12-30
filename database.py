from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os

# 📦 Cargar variables del archivo .env
load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# 🔗 Construcción de la URL de conexión
DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASS}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# ⚙️ Crear engine (conexión)
engine = create_engine(
    DATABASE_URL,
    echo=True,          # Muestra SQL en consola (útil en desarrollo)
    future=True
)

# 🧠 Manejo de sesiones
Session = sessionmaker(bind=engine)

# 🧱 Base para modelos
Base = declarative_base()

# 🧪 Prueba de conexión
def test_connection():
    try:
        with engine.connect() as connection:
            print("✅ Conexión exitosa a la base de datos MySQL")
    except Exception as e:
        print("❌ Error al conectar a la base de datos")
        print(e)


# ▶ Ejecutar prueba directamente
if __name__ == "__main__":
    test_connection()
