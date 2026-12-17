""" Modulo para la creación de tablas de base de datos """

import sqlite3
from tkinter import messagebox
from querys import CREATE_TAB
import os
from dotenv import load_dotenv


# cargar variables de entorno desde el archivo .env
load_dotenv()

# obtener la ruta de la base de datos desde las variables de entorno
database_path = os.getenv("DATABASE_PATH")


""" Crear la tabla de empleados en la base de datos """
def crear_tab_empleados():
    # Creacion de la conexion y Base de
    connection = sqlite3.connect(database_path)

    try:
        # Cracion del cursor
        cursor = connection.cursor()

        # Ejecucion de la instruccion para la creacion de la tabla staff
        cursor.execute(CREATE_TAB)

    # Imprimir excepcion en caso de existir
    except sqlite3.Error as e:
        messagebox.showerror("Error",f"""Error al ejecutar la query {e}""")

    finally:
        cursor.close()
        connection.close()

# Creacion de la tabla de empleados al ejecutar el modulo
crear_tab_empleados()