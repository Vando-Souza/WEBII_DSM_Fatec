# -*- coding: utf-8 -*-
# Título: Exercícios Flask
# Descrição: Implementação das rotas de API, validações e retornos JSON da lista.
# Data: 28/04/2026
# __author__ = "Vando de Souza Silva"
# __email__ = "vando.silva@aluno.cps.sp.gov.br"
# __turma__ = "DSM - 2º Semestre / Noturno"
# __version__ = "1.0.0"

from flask import Blueprint, jsonify, request

rotas = Blueprint('rotas', __name__)

@rotas.route('/message', methods=['GET'])
def message():
    return "Cadastro Salvo com sucesso"

@rotas.route('/message/<int:status>', methods=['GET'])
def message_status(status):
    mensagens = {
        200: "200 OK: Sucesso geral.",
        201: "201 Created: Sucesso na criação.",
        400: "400 Bad Request: Erro do cliente (sintaxe).",
        401: "401 Unauthorized: Falta autenticação.",
        404: "404 Not Found: Recurso não encontrado.",
        500: "500 Internal Server Error: Erro no servidor."
    }
    
    resposta = mensagens.get(status, f"{status}")
    return resposta, status


@rotas.route('/auth/login', methods=['POST'])
def login():
    usuario = request.form.get('usuario')
    senha = request.form.get('senha')
    
    if usuario == "genivaldo" and senha == "jerusa":
        return "200 OK", 200
    else:
        return "401 Unauthorized", 401

@rotas.route('/valida_cpf', methods=['POST']) 
def valida_cpf():
    nome = request.form.get('nome')
    cpf = request.form.get('cpf')
    
    if cpf and len(cpf.replace(".", "").replace("-", "")) == 11:
        return jsonify({'status': 200, 'mensagem': "CPF Válido"}), 200
    else:
        return jsonify({'status': 400, 'mensagem': "400 Bad Request: Erro do cliente (sintaxe)."}), 400

@rotas.route('/convert/celsius/<float:temp>', methods=['GET'])
def convert_celsius(temp):
    fahrenheit = temp * 1.8 + 32
    return jsonify({
        'celsius_original': temp,
        'fahrenheit_convertido': fahrenheit
    }), 200

@rotas.route('/search', methods=['GET'])
def search():
    q = request.args.get('q')
    
    if q:
        return f"Você pesquisou por: {q}"
    else:
        return "Parâmetro de busca obrigatório", 400

@rotas.route('/api/register', methods=['POST'])
def register():
    nome = request.form.get('nome')
    idade = request.form.get('idade')
    
    if not idade:
        return jsonify({"erro": "Idade é obrigatória"}), 400
        
    if int(idade) < 18:
        return jsonify({"erro": "Cadastro permitido apenas para maiores de idade"}), 403
    else:
        return f"Usuário {nome} cadastrado", 201

@rotas.route('/products', methods=['GET'])
def products():
    produtos = [
        {"id": 1, "nome": "Teclado Mecânico", "preco": 250.00},
        {"id": 2, "nome": "Mouse Gamer", "preco": 150.00},
        {"id": 3, "nome": "Monitor 144hz", "preco": 1200.00}
    ]
    
    if not produtos:
        return "", 204 
        
    return jsonify(produtos)

@rotas.route('/admin/dashboard', methods=['GET'])
def admin_dashboard():
    api_key = request.headers.get('X-Api-Key')
    
    if api_key == "secret123":
        return "Acesso ao painel administrativo liberado", 200
    else:
        return "401 Unauthorized", 401