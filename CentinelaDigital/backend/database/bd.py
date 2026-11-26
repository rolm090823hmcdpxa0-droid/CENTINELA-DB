import pymysql
import pymysql.connections

# Evita que PyMySQL moderno envíe 'utf8mb4' a versiones antiguas de MySQL
pymysql.connections.Connection.set_character_set = lambda self, charset, collation=None: None

def obtener_conexion():
    conexion = pymysql.connect(
        host='localhost',
        user='root',
        password='123',
        database='centinela_db',
        cursorclass=pymysql.cursors.DictCursor
    )
    with conexion.cursor() as cursor:
        cursor.execute("SET NAMES 'utf8'")
    return conexion