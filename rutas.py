#Rutas de acceso a los recursos
#Tener el objeto API
from recursos import *


def crear_rutas(api):
    # Quiero que se pueda acceder a este recurso por medio de una ruta
    # 1.- El recurso que va ejecutar
    # 2.- La direccion del recurso
    api.add_resource(HolaMundo, '/hola')

    # Ruta de inicio
    api.add_resource(PantallaInicio, '/')



