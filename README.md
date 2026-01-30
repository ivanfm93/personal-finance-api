# API de Gestión de Finanzas Personales

API RESTful desarrollada con **Python** y **FastAPI**. Este proyecto simula un sistema de control de gastos e ingresos personales, permitiendo realizar operaciones CRUD (Crear, Leer, Actualizar, Borrar) y persistencia de datos con SQLite.

## 🛠️ Tecnologías Utilizadas

* **Python 3.12** - Lenguaje principal.
* **FastAPI** - Framework web moderno y rápido.
* **SQLAlchemy** - ORM para la gestión de la base de datos.
* **Uvicorn** - Servidor ASGI.
* **Pydantic** - Validación de datos robusta.

## 💻 Instalación y Ejecución Local

1.  **Clonar el repositorio:**
    ```bash
    git clone [https://github.com/ivanfm93/api-finanzas-portfolio.git](https://github.com/ivanfm93/api-finanzas-portfolio.git)
    cd api-finanzas-portfolio
    ```

2.  **Crear y activar entorno virtual:**
    ```bash
    python -m venv .venv
    # Windows:
    .\.venv\Scripts\activate
    # Mac/Linux:
    source .venv/bin/activate
    ```

3.  **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Ejecutar el servidor:**
    ```bash
    uvicorn main:app --reload
    ```

5.  **Abrir la documentación:**
    Visita `http://127.0.0.1:8000/docs` en tu navegador.

## 🔗 Endpoints Disponibles

| Método | Endpoint | Descripción |
| :--- | :--- | :--- |
| `GET` | `/transactions/` | Obtiene el listado de todas las transacciones. |
| `GET` | `/transactions/{transaction_id}` | Busca una transacción por su ID. |
| `POST` | `/transactions/` | Registra un nuevo ingreso o gasto. |
| `PUT` | `/transactions/{transaction_id}` | Actualiza una transacción existente. |
| `DELETE` | `/transactions/{transaction_id}` | Elimina una transacción. |

---