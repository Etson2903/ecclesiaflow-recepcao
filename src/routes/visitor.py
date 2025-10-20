from flask import Blueprint, request, jsonify
from src.models import db, Visitor, Tenant

visitor_bp = Blueprint('visitor', __name__)

@visitor_bp.route('/visitors/<tenant_id>', methods=['GET'])
def get_visitors(tenant_id):
    """
    Retorna todos os visitantes de um tenant específico.
    """
    # Verificar se o tenant existe
    tenant = Tenant.query.get(tenant_id)
    if not tenant:
        return jsonify({'error': 'Tenant not found'}), 404
    
    visitors = Visitor.query.filter_by(tenant_id=tenant_id).all()
    return jsonify([visitor.to_dict() for visitor in visitors]), 200

@visitor_bp.route('/visitors/<tenant_id>/<int:visitor_id>', methods=['GET'])
def get_visitor(tenant_id, visitor_id):
    """
    Retorna um visitante específico de um tenant.
    """
    visitor = Visitor.query.filter_by(id=visitor_id, tenant_id=tenant_id).first()
    if not visitor:
        return jsonify({'error': 'Visitor not found'}), 404
    return jsonify(visitor.to_dict()), 200

@visitor_bp.route('/visitors', methods=['POST'])
def create_visitor():
    """
    Cria um novo visitante para um tenant específico.
    Corpo da requisição (JSON):
    {
        "tenant_id": "VC-2024-001",
        "name": "Nome do Visitante",
        "phone": "5511987654321",
        "tags": "novo, jovem" (opcional)
    }
    """
    data = request.get_json()
    
    if not data or 'tenant_id' not in data or 'name' not in data or 'phone' not in data:
        return jsonify({'error': 'tenant_id, name, and phone are required'}), 400
    
    # Verificar se o tenant existe
    tenant = Tenant.query.get(data['tenant_id'])
    if not tenant:
        return jsonify({'error': 'Tenant not found'}), 404
    
    new_visitor = Visitor(
        tenant_id=data['tenant_id'],
        name=data['name'],
        phone=data['phone'],
        tags=data.get('tags', '')
    )
    
    db.session.add(new_visitor)
    db.session.commit()
    
    return jsonify(new_visitor.to_dict()), 201

@visitor_bp.route('/visitors/<tenant_id>/<int:visitor_id>', methods=['PUT'])
def update_visitor(tenant_id, visitor_id):
    """
    Atualiza um visitante específico de um tenant.
    Corpo da requisição (JSON):
    {
        "name": "Novo Nome" (opcional),
        "phone": "5511999999999" (opcional),
        "tags": "atualizado" (opcional)
    }
    """
    visitor = Visitor.query.filter_by(id=visitor_id, tenant_id=tenant_id).first()
    if not visitor:
        return jsonify({'error': 'Visitor not found'}), 404
    
    data = request.get_json()
    
    if 'name' in data:
        visitor.name = data['name']
    if 'phone' in data:
        visitor.phone = data['phone']
    if 'tags' in data:
        visitor.tags = data['tags']
    
    db.session.commit()
    
    return jsonify(visitor.to_dict()), 200

@visitor_bp.route('/visitors/<tenant_id>/<int:visitor_id>', methods=['DELETE'])
def delete_visitor(tenant_id, visitor_id):
    """
    Deleta um visitante específico de um tenant.
    """
    visitor = Visitor.query.filter_by(id=visitor_id, tenant_id=tenant_id).first()
    if not visitor:
        return jsonify({'error': 'Visitor not found'}), 404
    
    db.session.delete(visitor)
    db.session.commit()
    
    return jsonify({'message': 'Visitor deleted successfully'}), 200

