import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from alembic import command
from alembic.config import Config

from database import engine, Base
from models import pelicula


print("📦 Cargando variables de entorno...")
load_dotenv()

DATABASE_URL = (
    f"mysql+pymysql://{os.getenv('DB_USER')}:{os.getenv('DB_PASS')}"
    f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)

engine = create_engine(DATABASE_URL)

alembic_cfg = Config("alembic.ini")

try:
    with engine.connect() as conn:
        result = conn.execute(
            text("SHOW TABLES LIKE 'alembic_version'")
        ).fetchone()

        if result:
            print("⚠️ Tabla alembic_version detectada")
            conn.execute(text("DROP TABLE alembic_version"))
            conn.commit()
            print("🧹 Tabla alembic_version eliminada")

    print("📌 Sincronizando estado base...")
    command.stamp(alembic_cfg, "base")

    print("🛠️ Generando migración automática...")
    command.revision(
        alembic_cfg,
        message="init",
        autogenerate=True
    )

    print("🚀 Aplicando migraciones...")
    command.upgrade(alembic_cfg, "head")

    print("✅ Migración completada con éxito")

except Exception as e:
    print("❌ Error durante la migración")
    print(e)

    #inspector = inspect(engine)

    # 🧹 Verificar tabla alembic_version
    #if "alembic_version" in inspector.get_table_names():
     #   print("⚠️ Tabla alembic_version detectada")
      #  with engine.connect() as conn:
       #     conn.exec_driver_sql("DROP TABLE alembic_version")
        #    conn.commit()
         #   print("🧹 Tabla alembic_version eliminada")

   # alembic_cfg = Config("alembic.ini")
    #alembic_cfg.set_main_option("sqlalchemy.url", DATABASE_URL)

    #print("🛠️ Generando migración automática...")
    #command.revision(
     #   alembic_cfg,
      #  message="auto migration",
       # autogenerate=True
    #)

    

#if __name__ == "__main__":
 #   try:
  #      run_migrations()
    


def crear_tablas():
    print("🛠️ Creando tablas en la base de datos...")
    Base.metadata.create_all(bind=engine)
    print("✅ Tablas creadas correctamente")


if __name__ == "__main__":
    crear_tablas()
    
    