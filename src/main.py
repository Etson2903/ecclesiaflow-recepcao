import os
import sys
# DON'T CHANGE THIS !!!
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from flask import Flask, send_from_directory
from flask_cors import CORS
from src.models import db, Tenant, User, Visitor, Praise, Prayer, Contact, AutoMessage, Notice

# Importar as rotas (blueprints)
from src.routes.user import user_bp
from src.routes.tenant import tenant_bp
from src.routes.visitor import visitor_bp
from src.routes.notice import notice_bp
from src.routes.auth import auth_bp
from src.routes.praise import praise_bp
from src.routes.prayer import prayer_bp
from src.routes.contact import contact_bp
from src.routes.auto_message import auto_message_bp

app = Flask(__name__, static_folder=os.path.join(os.path.dirname(__file__), 'static'))
app.config['SECRET_KEY'] = 'ecclesiaflow-secret-key-2024'

# Habilitar CORS para permitir requisições do frontend
CORS(app)

# Registrar blueprints
app.register_blueprint(user_bp, url_prefix='/api')
app.register_blueprint(tenant_bp, url_prefix='/api')
app.register_blueprint(visitor_bp, url_prefix='/api')
app.register_blueprint(notice_bp, url_prefix='/api')
app.register_blueprint(auth_bp, url_prefix='/api')
app.register_blueprint(praise_bp, url_prefix='/api')
app.register_blueprint(prayer_bp, url_prefix='/api')
app.register_blueprint(contact_bp, url_prefix='/api')
app.register_blueprint(auto_message_bp, url_prefix='/api')

# Configuração do banco de dados SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(os.path.dirname(__file__), 'database', 'app.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()
    print("Banco de dados criado com sucesso!")

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve(path):
    static_folder_path = app.static_folder
    if static_folder_path is None:
            return "Static folder not configured", 404

    if path != "" and os.path.exists(os.path.join(static_folder_path, path)):
        return send_from_directory(static_folder_path, path)
    else:
        index_path = os.path.join(static_folder_path, 'index.html')
        if os.path.exists(index_path):
            return send_from_directory(static_folder_path, 'index.html')
        else:
            return "index.html not found", 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

