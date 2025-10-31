from flask import Flask, make_response, jsonify, request
from bancodados import Estudantes 

app = Flask(__name__)

@app.route('/estudantes', methods=['GET'])
def solicitar_lista_estudantes():
    return make_response(
        jsonify(Estudantes)
    )
    
@app.route('/estudantes', methods=['POST'])

def criar_novo_estudante():
    novo_estudante = request.json
    return make_response (
        jsonify(novo_estudante)
    )


app.run

