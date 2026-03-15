
#Se importaron dos librerias flask y flask_resful
#flask permite montar la computadora como servidor
#flask_resful permite montar una API
from flask import Flask
from flask_restful import Api, Resource
from rutas import crear_rutas

#Generar un objeto tipo flask
app = Flask(__name__)

#Se genera un objeto tipo API con el argumento de un objeto tipo app
#EL argumento que espera recibir es el objeto Flask
api = Api(app)

crear_rutas(api)

#La API sera el programa que se comunique con el dispositivo fisico

#Del objeto app se ejecuta el metodo run

app.run(port=8080, debug=True)

# 127.0.0.1 -> LoopBack | IP Local (Es el numero con el cual la computadora se refiere a ella misma. De manera sencilla
# La computadora sola se pregunta y sola se responde)
