from flask import Flask, jsonify, request
import mysql.connector
from dotenv import load_dotenv
import os

app = Flask(__name__)

load_dotenv()
def conectar():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        use_pure=True
    )

@app.route('/')
def home():
    return 'API Controle Financeiro com MySQL'

@app.route('/transacoes', methods=['POST'])
def criar_transacao():
    dados = request.json
    descricao = dados.get('descricao')
    valor = dados.get('valor')
    tipo = dados.get('tipo')

    conexao = conectar()
    cursor = conexao.cursor()

    sql = "INSERT INTO transacoes (descricao, valor, tipo) VALUES (%s, %s, %s)"
    cursor.execute(sql, (descricao, valor, tipo))
    conexao.commit()

    cursor.close()
    conexao.close()

    return jsonify({'mensagem': 'Transação criada com sucesso'}), 201

@app.route('/transacoes', methods=['GET'])
def listar_transacoes():
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)

    cursor.execute("SELECT * FROM transacoes")
    resultados = cursor.fetchall()

    cursor.close()
    conexao.close()

    return jsonify(resultados)

@app.route('/saldo', methods=['GET'])
def obter_saldo():
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)

    cursor.execute("SELECT tipo, SUM(valor) as total FROM transacoes GROUP BY tipo")
    resultados = cursor.fetchall()

    entradas = next((r['total'] for r in resultados if r['tipo'] == 'entrada'), 0)
    saidas = next((r['total'] for r in resultados if r['tipo'] == 'saida'), 0)
    saldo = entradas - saidas

    cursor.close()
    conexao.close()

    return jsonify({
        'entradas': float(entradas),
        'saidas': float(saidas),
        'saldo': float(saldo)
    })

if __name__ == '__main__':
    app.run(debug=True)