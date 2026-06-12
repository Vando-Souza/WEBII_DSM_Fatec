# -*- coding: utf-8 -*-
# Título: Exercícios Flask
# Descrição: Implementação das rotas de API, validações e retornos JSON da lista.
# Data: 28/04/2026
# __author__ = "Vando de Souza Silva"
# __email__ = "vando.silva@aluno.cps.sp.gov.br"
# __turma__ = "DSM - 2º Semestre / Noturno"
# __version__ = "1.0.0"

from flask import Blueprint, render_template

paginas = Blueprint('paginas', __name__, template_folder='templates')

@paginas.route('/')
def home():
    return render_template('paginas/layout.html', title='Página Inicial')