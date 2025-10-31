from flask import Flask, request, jsonify

app = Flask(__name__)

#criar a rota raiz

@app.route('/.')
def home():
    return jsonify([{'mensagem':'Bem-vindo ao APi do Joaquim em Flask!'}, 
                    {'dica':'Estou Aprendendo a criar APIs com Flask e Insomnia para teste'}])

#EXEMPLO DE ROUTA de GET

@app.route('/usuarios', methods = ['GET'])
def listar_usuraios():
   
    usuarios = [
        {'id':1, 'nome':'joaquim'},
        {'id':2, 'nome':'menianga'},
        {'id':3, 'nome':'eliseu'}
    ]
    return jsonify(usuarios)

#Exemplo usando o GET com parametro

@app.route('/usuarios/<int:id>', methods=['GET'])
def buscar_usuarios(id):
    usuarios={
        1:'Alberto', 
        2:'Rosa',
        3:'Miguel'
    }
    if id in usuarios:
        return jsonify({'id':id, 'nome':usuarios[id]})
    return jsonify({'erro':'Usuario não encontrado'}), 404

#EXEMPLO DE ROUTA POST QUE RECEBE DADO JSON
@app.route('/criar', methods=['POST'])
def criar_dados():
    dados=request.json()
    return jsonify({
       'usuario':dados,
        'id':1, 'nome':'joaquim'
    }), 201
    
if __name__=='__main__':
    app.run(debug=True)