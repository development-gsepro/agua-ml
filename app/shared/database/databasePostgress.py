import os
import psycopg2
from psycopg2.extensions import connection

def get_connection() -> connection:
    try:
        """Crea y retorna la conexión a PostgreSQL"""
        return psycopg2.connect(
            host=os.getenv("POSTGRES_HOST"),
            port=os.getenv("POSTGRES_PORT"),
            dbname=os.getenv("POSTGRES_DB"),
            user=os.getenv("POSTGRES_USER"),
            password=os.getenv("POSTGRES_PASSWORD"),
        )
    except Exception as e:
        # input("Se cerro el tunel, vuelve a conectar...")
        pass
        # get_connection()