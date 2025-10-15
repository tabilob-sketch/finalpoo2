# persistencia/conexion.py
# Abre conexiones a MySQL usando config.py

import mysql.connector
from config import DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME

def get_connection(db_name: str | None = DB_NAME):
    """
    Crea una conexión nueva a MySQL.
    - db_name=None: conecta SIN seleccionar BD (útil para crearla).
    - autocommit=False: los DAO controlan commit/rollback.
    """
    kwargs = dict(host=DB_HOST, port=DB_PORT, user=DB_USER, password=DB_PASSWORD, autocommit=False)
    if db_name:
        kwargs["database"] = db_name
    return mysql.connector.connect(**kwargs)
