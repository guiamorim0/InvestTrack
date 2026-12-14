from flask import Blueprint, jsonify
from app.decorators import token_required
from app.utils import calcular_posicao
from app import db

carteira_bp = Blueprint('carteira_bp', __name__, url_prefix='/carteira')

@carteira_bp.route('/', methods=['GET'])
@token_required
def get_carteira(usuario_id):
    operacoes_usuario = list(db.operacoes.find({"usuario_id": usuario_id}).sort("data", 1))

    grupos = {}
    for operacao in operacoes_usuario:
        ticker = operacao["ticker"]
        if ticker not in grupos:
            grupos[ticker] = []
        grupos[ticker].append(operacao)

    carteira = []

    for ticker, operacoes_do_ticker in grupos.items():
        posicao = calcular_posicao(operacoes_do_ticker)

        if posicao["quantidade"] > 0:
            posicao["ticker"] = ticker
            carteira.append(posicao)

    return jsonify(carteira)

@carteira_bp.route('/<string:ticker>', methods=['GET'])
@token_required
def get_ticker(usuario_id, ticker):
    ticker = ticker.upper()

    posicao_operacoes_ticker = list(db.operacoes.find({"usuario_id": usuario_id, "ticker": ticker}).sort("data", 1))

    if not posicao_operacoes_ticker:
        return jsonify({"error": "Lista precisa estar preenchida"}), 404

    posicao = calcular_posicao(posicao_operacoes_ticker)

    posicao["ticker"] = ticker

    return jsonify(posicao)  
