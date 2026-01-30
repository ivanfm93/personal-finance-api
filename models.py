from sqlalchemy import Column, Integer, String, Float, Boolean
from database import Base

class TransactionDB(Base):
    """
    modelo ORM que representa la tabla de transacciones en la base de datos
    hereda de Base, por lo que SQLAlchemy sabe que esto debe convertirse en una tabla
    """
    __tablename__ = "transactions"                  # el nombre que tendra la tabla en el archivo .db
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)              # indexado para busquedas rápidas
    amount = Column(Float)
    category = Column(String)                       # pondrá si es ocio, alquiler, etc.
    is_income = Column(Boolean, default=False)      # True para ingreso y False para gasto (por defecto sera gasto)
    description = Column(String, nullable=True)     # texto opcional