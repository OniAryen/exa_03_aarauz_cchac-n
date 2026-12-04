""" ================================================================================================
Institute....: Universidad Técnica Nacional
Campus.......: Pacífico
Career.......: Tecnologías de Información
Period.......: 3-2025
Document.....: app.py
Goals........: Exam #3
Professor....: Jorge Ruiz (york)
Student......: César Chacón & Aryen Arauz
================================================================================================"""

# -------------------------------------------------------
# Import libraries API service support
# -------------------------------------------------------
from datetime import datetime
import random

from flask import Flask, jsonify, abort, make_response, request
from flask_cors import CORS


# -------------------------------------------------------
# Create flask application
# -------------------------------------------------------
app = Flask(__name__)
CORS(app)

# -------------------------------------------------------
# Make the WSGI interface available at the top level so
# fastcgi can get it.
# -------------------------------------------------------
wsgi_app = app.wsgi_app


# -------------------------------------------------------
# Create connection with MongoDB
# -------------------------------------------------------
from pymongo import MongoClient

def contextDB():
    conex = MongoClient(host=['127.0.0.1:27017'], username='admin', password='parda99*')
    conexDB = conex.articulos_db
    return conexDB


# -------------------------------------------------------
# Create local API functions
# -------------------------------------------------------
def token():
    ahora = datetime.now()
    antes = datetime.strptime("1970-01-01", "%Y-%m-%d")
    return str(hex(abs((ahora - antes).seconds) * random.randrange(10000000)).split('x')[-1]).upper()

# -------------------------------------------------------
# Date and time record formula
# Format: YYYY-MM-DD HH:MM:SS (for example, 2026-12-04 15:30:00)
# datetime.now() gets the current date and time,
# strftime() converts it to the text format above.
# -------------------------------------------------------
def fechaActual():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# -------------------------------------------------------
# Error control, httpRequest rules
# -------------------------------------------------------
@app.errorhandler(400)
def bad_request(error):
    return make_response(jsonify({'error': 'Bad request....!'}), 400)

@app.errorhandler(401)
def unauthorized(error):
    return make_response(jsonify({'error': 'Unauthorized....!'}), 401)

@app.errorhandler(403)
def forbiden(error):
    return make_response(jsonify({'error': 'Forbidden....!'}), 403)

@app.errorhandler(404)
def not_found(error):
    return make_response(jsonify({'error': 'Not found....!'}), 404)

@app.errorhandler(500)
def not_found(error):
    return make_response(jsonify({'error': 'Internal Server Error....!'}), 500)


# --------------------------------------------------
# About route
# --------------------------------------------------
@app.route('/acerca-de', methods=['GET'])
def acerca_de():
    data = {
        'titulo': 'Acerca de la API de Artículos',
        'version': '1.0',
        'descripcion': 'API REST en Python para crear, listar, modificar, eliminar y comentar artículos almacenados en MongoDB.',
        'formula_fecha': 'datetime.now().strftime("%Y-%m-%d %H:%M:%S")',
        'integrantes': [
            {'nombre': 'César Chacón', 'carne': '11109', 'correo': 'cechaconva@utn.ac.cr'},
            {'nombre': 'Aryen Arauz', 'carne': '22209', 'correo': 'ararauzca@utn.ac.cr'}
        ],
        'universidad': 'Universidad Técnica Nacional',
        'carrera': 'Ingeniería en Tecnologías de Información',
        'tecnologias': ['Python', 'Flask', 'flask-cors', 'pymongo', 'MongoDB'],
        'servidor': {
            'host': '0.0.0.0',
            'puerto': 5000,
            'url_local': 'http://127.0.0.1:5000'
        },
        'base_de_datos': 'articulos_db',
        'coleccion': 'articulos',
        'endpoints': [
            'POST /articulos',
            'GET /articulos',
            'GET /articulos/<id>',
            'PUT /articulos/<id>',
            'DELETE /articulos/<id>',
            'POST /articulos/<id>/comentarios',
            'GET /acerca-de'
        ]
    }
    return jsonify(data), 200


if __name__ == '__main__':
    HOST = '0.0.0.0'
    PORT = 5000
    app.run(host=HOST, port=PORT, debug=True)