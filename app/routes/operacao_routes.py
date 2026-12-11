from flask import Blueprint, jsonify, request
from app.decorators import token_required
from app.models.operacao import Operacao
from pydantic import ValidationError
from app.utils import calcular_posicao
from app import db

operacao_bp = Blueprint('operacao_bp', __name__, url_prefix='/operacoes')

@operacao_bp.route('/', methods=['POST'])
@token_required
def create_operacao(usuario_id):
    try:
        operacao = Operacao(**request.get_json())
    except ValidationError as e:
        return jsonify({"error": e.errors()}), 400
    except Exception:
        return jsonify({"error": "Erro inesperado durante a requisicao"}), 400

    ticker = operacao.ticker.upper()

    if operacao.tipo == "venda":
        historico = list(db.operacoes.find({"usuario_id": usuario_id, "ticker": ticker}).sort("data", 1))

        posicao = calcular_posicao(historico)

        if posicao["quantidade"] < operacao.quantidade:
            return jsonify({"error": "Quantidade insuficiente em carteira"}), 400

    documento = operacao.model_dump(mode='json')
    documento["ticker"] = ticker
    documento["usuario_id"] = usuario_id

    resultado = db.operacoes.insert_one(documento)

    return jsonify({"message": "Operacao criada com sucesso!",
                    "id": str(resultado.inserted_id)}), 201

@operacao_bp.route('/', methods=['GET'])
@token_required
def get_operacao(usuario_id):
    filtro = {"usuario_id": usuario_id}

    ticker = request.args.get('ticker')
    if ticker:
        filtro["ticker"] = ticker.upper()

    operacoes = list(db.operacoes.find(filtro).sort("data", 1))

    for operacao in operacoes:
        operacao["_id"] = str(operacao["_id"])
    
    return jsonify(operacoes)