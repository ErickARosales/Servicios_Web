#Recursos del servidor disponibles
from flask_restful import Resource
from flask import make_response, render_template

#CREACION DE RECURSOS - Para crear un recursos se hara mediante calses y objetos

class HolaMundo(Resource):
#Los recursos pueden ejecutar dos acciones  -> metodos
    def get(self):
        return {'hello': 'world'}
#Otra calse que sera un Recurso
class PantallaInicio(Resource):
    def get(self):
        #Renderizamos el conrtenido del archivi html
        contenido = render_template('index.html')
        #Retornamos el contenido renderizado en una respuesta
        return make_response(contenido)