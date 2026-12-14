from flask import Flask
from pymongo import MongoClient

db = None

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')
    global db

    try:
        client = MongoClient(app.config['MONGO_URI'])
        db = client.get_default_database()
    except Exception as e:
        print(f"Erro ao fazer conexao com o banco de dados: {e}")

    from .routes.main_routes import main_bp
    from .routes.auth_routes import auth_bp
    from .routes.operacao_routes import operacao_bp
    from .routes.carteira_routes import carteira_bp
    app.register_blueprint(operacao_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(carteira_bp)
    return app