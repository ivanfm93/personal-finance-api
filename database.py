import os # Importar el modulo del sistema operativo para manejar rutas de archivos (Asegurar decirle a la API que la base de datos siempre esta en la misma carpeta que el codigo)
from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker # Importar la herramienta para crear sesiones
from sqlalchemy.ext.declarative import declarative_base # Importar la clase base para nuestros modelos

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
"""
__file__: contiene la ruta de este archivo (database.py)
abspath: obtiene la ruta absoluta
dirname: se queda solo con la carpeta
"""

DB_URL = f"sqlite:///{os.path.join(BASE_DIR, 'finanzas.db')}"
"""
construir la ruta de conexion
join:une la ruta de la carpeta con el nombre del archivo finanzas.db
"""

engine = create_engine(DB_URL, connect_args={"check_same_thread": False})
"""
SOLO SQLITE
check_same_thread": False    permite a SQLite aceptar peticiones desde distintos hilos (importante por FastAPI)
"""

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
"""
autocommit=False       por seguridad, no guardar cambios hasta que hagamos db.commit() explícitamente
autoflush=False        no enviar datos a medias a la DB hasta que esten listos
"""

Base = declarative_base()