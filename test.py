import pyodbc

from app.shared.database.databaseMSSQL import get_connection

try:
    get_connection()
except pyodbc.Error as e:
    print(e.args)