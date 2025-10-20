from flask import Blueprint, request, jsonify
from src.models import db, Prayer, Tenant

prayer_bp = Blueprint('prayer', __name__)

@prayer_bp.route('/prayers/<tenant_id>', methods=['GET'])
def get_prayers(tenant_id):
    """
    Retorna todos os pedidos de oração de um tenant específico.
    Query params opcionais:
    - status=pendente|orado: Filtrar por status
    """
    # Verificar se o tenant existe
    tenant = Tenant.query.get(tenant_id)
    if not tenant:
        return jsonify({'error': 'Tenant not found'}), 404
    
    # Filtrar por status se solicitado
    status = request.args.get('status')
    
    if status:
        prayers = Prayer.query.filter_by(tenant_id=tenant_id, status=status).order_by(Prayer.timestamp.desc()).all()
    else:
        prayers = Prayer.query.filter_by(tenant_id=tenant_id).order_by(Prayer.timestamp.desc()).all()
    
    return jsonify([prayer.to_dict() for prayer in prayers]), 200

@prayer_bp.route('/prayers/<tenant_id>/<int:prayer_id>', methods=['GET'])
def get_prayer(tenant_id, prayer_id):
    """
    Retorna um pedido de oração específico de um tenant.
    """
    prayer = Prayer.query.filter_by(id=prayer_id, tenant_id=tenant_id).first()
    if not prayer:
        return jsonify({'error': 'Prayer not found'}), 404
    return jsonify(prayer.to_dict()), 200

@prayer_bp.route('/prayers', methods=['POST'])
def create_prayer():
    """
    Cria um novo pedido de oração para um tenant específico.
    Corpo da requisição (JSON):
    {
        "tenant_id": "VC-2024-001",
        "name": "Nome do Solicitante" (opcional),
        "phone": "5511987654321" (opcional),
        "request": "Pedido de oração",
        "privacy": "private|public" (opcional, padrão: private)
    }
    """
    data = request.get_json()
    
    if not data or 'tenant_id' not in data or 'request' not in data:
        return jsonify({'error': 'tenant_id and request are required'}), 400
    
    # Verificar se o tenant existe
    tenant = Tenant.query.get(data['tenant_id'])
    if not tenant:
        return jsonify({'error': 'Tenant not found'}), 404
    
    new_prayer = Prayer(
        tenant_id=data['tenant_id'],
        name=data.get('name'),
        phone=data.get('phone'),
        request=data['request'],
        privacy=data.get('privacy', 'private'),
        status='pendente'
    )
    
    db.session.add(new_prayer)
    db.session.commit()
    
    return jsonify(new_prayer.to_dict()), 201

@prayer_bp.route('/prayers/<tenant_id>/<int:prayer_id>/mark_prayed', methods=['POST'])
def mark_prayer_as_prayed(tenant_id, prayer_id):
    """
    Marca um pedido de oração como orado.
    """
    prayer = Prayer.query.filter_by(id=prayer_id, tenant_id=tenant_id).first()
    if not prayer:
        return jsonify({'error': 'Prayer not found'}), 404
    
    prayer.status = 'orado'
    
    db.session.commit()
    
    return jsonify(prayer.to_dict()), 200

@prayer_bp.route('/prayers/<tenant_id>/<int:prayer_id>', methods=['PUT'])
def update_prayer(tenant_id, prayer_id):
    """
    Atualiza um pedido de oração específico de um tenant.
    """
    prayer = Prayer.query.filter_by(id=prayer_id, tenant_id=tenant_id).first()
    if not prayer:
        return jsonify({'error': 'Prayer not found'}), 404
    
    data = request.get_json()
    
    if 'name' in data:
        prayer.name = data['name']
    if 'phone' in data:
        prayer.phone = data['phone']
    if 'request' in data:
        prayer.request = data['request']
    if 'privacy' in data:
        prayer.privacy = data['privacy']
    
    db.session.commit()
    
    return jsonify(prayer.to_dict()), 200

@prayer_bp.route('/prayers/<tenant_id>/<int:prayer_id>', methods=['DELETE'])
def delete_prayer(tenant_id, prayer_id):
    """
    Deleta um pedido de oração específico de um tenant.
    """
    prayer = Prayer.query.filter_by(id=prayer_id, tenant_id=tenant_id).first()
    if not prayer:
        return jsonify({'error': 'Prayer not found'}), 404
    
    db.session.delete(prayer)
    db.session.commit()
    
    return jsonify({'message': 'Prayer deleted successfully'}), 200

