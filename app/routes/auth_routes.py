from flask import Blueprint, jsonify, request, current_app
from app.models.usuario import UsuarioCreate, LoginPayLoad
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta, timezone
from pydantic import ValidationError
from app import db
import jwt

auth_bp = Blueprint('auth_bp', __name__, url_prefix='/auth')

@auth_bp.route('/registrar', methods=['POST'])
def registrar():
    try:
        raw_data = request.get_json()
        user_data = UsuarioCreate(**raw_data)
    except ValidationError as e:
        return jsonify({"error": e.errors()}), 400
    except Exception:
        return jsonify({"error": "Erro durante a requisicao dos dados"}), 400

    existente = db.usuarios.find_one({"email": user_data.email})

    if existente:
        return jsonify({"error": "Email ja cadastrado"}), 400

    documento = {
        "nome": user_data.nome,
        "email": user_data.email,
        "senha_hash": generate_password_hash(user_data.senha)
    }

    resultado = db.usuarios.insert_one(documento)
    return jsonify({
        "message": "Usuario criado com sucesso", 
        "id": str(resultado.inserted_id)
    }), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    try:
        raw_data_login = request.get_json()
        login_data = LoginPayLoad(**raw_data_login)
    except ValidationError as e:
        return jsonify({"error": e.errors()}), 400
    except Exception:
        return jsonify({"error": "Erro durante a requisicao dos dados"}), 400

    usuario = db.usuarios.find_one({"email": login_data.email})

    if not usuario or not check_password_hash(usuario['senha_hash'], login_data.senha):
        return jsonify({"error": "Credenciais invalidas"}), 401
    token = jwt.encode(
        {
            "sub": str(usuario["_id"]),
            "exp": datetime.now(timezone.utc) + timedelta(minutes=30)
        },
        current_app.config['SECRET_KEY'],
        algorithm="HS256"
    )

    return jsonify({"access_token": token}), 200
    

