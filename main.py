# importaciones
import sqlite3
import os
from colorama import Fore,init, Style
from datetime import datetime
# from pathlib import Path

# configuracion
RUTA_DB = "inventario.db"
CARPETA_LOGS = "logs"
RUTA_LOG = f"{CARPETA_LOGS}/inventario.log"

os.makedirs(CARPETA_LOGS, exist_ok=True)

def registrar_log(nivel, mensaje):
    """agregar una linea de archivo .log"""
    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linea = f"{fecha_hora} | {nivel} | {mensaje}\n"
    with open(RUTA_LOG,"a",encoding="utf-8") as archivo:
            archivo.write(linea)

# Los mensajes con colorama
def mostrar_exito(texto):
                  print(Fore.GREEN + f"✔ {texto}")  # ✔ producto agregado correctamente
def mostrar_error(texto):
        print(Fore.RED + f"✘ {texto}")
def mostrar_aviso(texto):
        print(Fore.YELLOW + f"! {texto}")


# Base de datos
def ejecutar_consulta(sql, parametros = (), traer_datos=False):
        conexion = sqlite3.connect(RUTA_DB)
        try:
            cursor = conexion.cursor()
            cursor.execute(sql, parametros)

            if traer_datos:
                        return cursor.fetchall ()
            conexion.commit()
            return cursor.rowcount
        except sqlite3.Error as error:
            mostrar_error(f"Error en la base de datos: {error}")
            registrar_log("ERROR", f"Base de datos: {error}")
            return [] if traer_datos else 0
        finally:
                conexion.close()


          

        
                

