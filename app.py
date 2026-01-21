from flask import Flask, request, jsonify
from services import criar_despesa, listar_despesas, buscar_despesa_por_id
from validacoes import validar_despesa

app = Flask(__name__)

despesas = []


@app.route('/despesas', methods=['POST'])
def post_despesa():
    dados = request.json
    erros = validar_despesa(dados)

    if erros:
        return jsonify({
            'status': 'erro',
            'mensagens': erros
        }), 400

    despesa = criar_despesa(dados)

    return jsonify({
        'status': 'sucesso',
        'dados': despesa
    }), 201


@app.route('/despesas/<int:id>', methods=['GET'])
def get_despesa(id):
    despesa = buscar_despesa_por_id(id)

    if not despesa:
        return jsonify({
            'status': 'erro',
            'mensagem': 'Despesa não encontrada'
        }), 404

    return jsonify({
        'status': 'sucesso',
        'dados': despesa
    }), 200


@app.route('/despesas', methods=['GET'])
def get_despesas():
    return jsonify(listar_despesas()), 200


if __name__ == '__main__':
    app.run(debug=True)
