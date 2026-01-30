from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

# imports locales 
import models   # definición de tablas SQL (ORM)
import schemas  # esquemas de validación (Pydantic)
from database import engine, SessionLocal # configuración de la DB


models.Base.metadata.create_all(bind=engine)    # SQLAlchemy lee los modelos en models.py y genera el SQL (crea tabla si no existe)

app = FastAPI(
    title="Ejemplo API de finanzas personales",
    description="API REST para el control de finanzas personales. Demostración de arquitectura FastAPI + SQLAlchemy + Pydantic." )


#------------------------
# Dependencias
# -----------------------

def get_db():
    """
    Generador de sesiones de la base de datos
    Abre una conexión y la cierra al terminar
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# -----------------------
# Rutas
# -----------------------

@app.get("/transactions/", response_model=List[schemas.TransactionResponse])
def read_transactions(db: Session = Depends(get_db)):
    """
    Obtiene el listado completo de transacciones registradas.
    """
    return db.query(models.TransactionDB).all()  # db.query(...) -> SELECT * FROM transactions  //  .all() -> devuelve una lista con todas las filas


@app.post("/transactions/", response_model=schemas.TransactionResponse, status_code=status.HTTP_201_CREATED)
def create_transaction(transaction: schemas.TransactionCreate, db: Session = Depends(get_db)):
    """
    Registra un nuevo ingreso o gasto.
    valida los datos de entrada con TransactionCreate.
    Guarda en base de datos.
    Retorna el objeto creado con el ID generado con TransactionResponse.
    """
    new_transaction = models.TransactionDB(**transaction.dict()) ##Convertir el esquema Pydantic a un modelo SQLAlchemy. El ** extrae los datos y los pasa como argumentos sueltos (title=___, amount=___, etc.)

    db.add(new_transaction)
    db.commit()
    db.refresh(new_transaction) #recargar para obtener el ID generado por la db

    return new_transaction


@app.get("/transactions/{transaction_id}", response_model=schemas.TransactionResponse)
def read_transaction(transaction_id: int, db: Session = Depends(get_db)):
    """
    Buscar la transaccion por su ID
    """
    #Crear y evaluar variable transaction con operador morsa y verificar si devuelve None en la misma línea
    if (transaction := db.query(models.TransactionDB).filter(models.TransactionDB.id == transaction_id).first()) is None:  
        raise HTTPException(status_code=404, detail="No se encuentra dicha transaccion")
    
    return transaction



@app.put("/transactions/{transaction_id}", response_model=schemas.TransactionResponse)
def update_transaction(transaction_id: int, transaction_update: schemas.TransactionCreate, db: Session = Depends(get_db)):
    """
    Actualizar datos de transaccion
    """
    #Crear y evaluar variable transaction con operador morsa y verificar si devuelve None en la misma línea
    if (transaction := db.query(models.TransactionDB).filter(models.TransactionDB.id == transaction_id).first()) is None:  
        raise HTTPException(status_code=404, detail="No se encuentra dicha transaccion")
    
    transaction.title = transaction_update.title
    transaction.amount = transaction_update.amount
    transaction.category = transaction_update.category
    transaction.is_income = transaction_update.is_income
    transaction.description = transaction_update.description

    db.commit() 
    db.refresh(transaction) #Refrescar para devolver los datos ya actualizados
    return transaction


@app.delete("/transactions/{transaction_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_transaction(transaction_id: int, db: Session = Depends(get_db)):
    """
    Elminar una transaccion
    """
    #Crear y evaluar variable transaction con operador morsa y verificar si devuelve None en la misma línea
    if (transaction := db.query(models.TransactionDB).filter(models.TransactionDB.id == transaction_id).first()) is None:  
        raise HTTPException(status_code=404, detail="No se encuentra dicha transaccion")
    

    db.delete(transaction)
    db.commit()
    
    return None     #Sin el return la funcion devolvería None igualmente, puesta para mejor claridad y coherencia con el status 204