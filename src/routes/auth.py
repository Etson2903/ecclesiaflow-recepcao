from flask import Blueprint, request, jsonify
from src.models import db, User, Tenant

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    """
    Autentica um usuário e retorna os dados do usuário e do tenant.
    Corpo da requisição (JSON):
    {
        "tenant_id": "VC-2024-001",
        "username": "portaria1",
        "password": "123"
    }
    """
    data = request.get_json()
    
    if not data or 'tenant_id' not in data or 'username' not in data or 'password' not in data:
        return jsonify({'error': 'tenant_id, username, and password are required'}), 400
    
    # Verificar se o tenant existe
    tenant = Tenant.query.get(data['tenant_id'])
    if not tenant:
        return jsonify({'error': 'Tenant not found'}), 404
    
    # Buscar o usuário no tenant
    user = User.query.filter_by(tenant_id=data['tenant_id'], username=data['username']).first()
    if not user:
        return jsonify({'error': 'Invalid credentials'}), 401
    
    # Verificar a senha (em produção, usar bcrypt para hash)
    if user.password != data['password']:
        return jsonify({'error': 'Invalid credentials'}), 401
    
    # Retornar dados do usuário e do tenant
    return jsonify({
        'user': user.to_dict(),
        'tenant': tenant.to_dict()
    }), 200

