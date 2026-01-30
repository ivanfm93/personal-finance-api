from pydantic import BaseModel
from typing import Optional

class TransactionBase(BaseModel):        # definir los campos comunes
    title: str
    amount: float
    category: str
    is_income: bool
    description: Optional[str] = None    # con None se hace que este campo no sea obligatorio enviarlo

class TransactionCreate(TransactionBase):
    """
    Se usara solo para crear y actualizar datos
    
    Aunque actualmente hereda todos los campos de TransactionBase sin cambios,
    la función de esta clase es garantizar la escalabilidad.

    Un ejemplo sería añadir una contraseña en el futuro pero que no debe devolverse al leer los datos
    """


class TransactionResponse(TransactionBase):
    id: int                              # usar el ID generado por la DB
    class Config:
        """
        Pydantic espera diccionarios pero la db devuelve objetos.
        Configuración esencial para que pydantic entienda los objetos de SQLAlchemy
        """
        from_attributes = True