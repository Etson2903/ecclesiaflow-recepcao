from flask import Blueprint, request, jsonify
from src.models import db, AutoMessage, Tenant

auto_message_bp = Blueprint('auto_message', __name__)

@auto_message_bp.route('/auto_messages/<tenant_id>', methods=['GET'])
def get_auto_messages(tenant_id):
    """
    Retorna todas as mensagens automáticas de um tenant específico.
    """
    # Verificar se o tenant existe
    tenant = Tenant.query.get(tenant_id)
    if not tenant:
        return jsonify({'error': 'Tenant not found'}), 404
    
    auto_messages = AutoMessage.query.filter_by(tenant_id=tenant_id).order_by(AutoMessage.message_type).all()
    
    return jsonify([msg.to_dict() for msg in auto_messages]), 200

@auto_message_bp.route('/auto_messages/<tenant_id>/<int:message_id>', methods=['GET'])
def get_auto_message(tenant_id, message_id):
    """
    Retorna uma mensagem automática específica de um tenant.
    """
    auto_message = AutoMessage.query.filter_by(id=message_id, tenant_id=tenant_id).first()
    if not auto_message:
        return jsonify({'error': 'Auto message not found'}), 404
    return jsonify(auto_message.to_dict()), 200

@auto_message_bp.route('/auto_messages', methods=['POST'])
def create_auto_message():
    """
    Cria uma nova mensagem automática para um tenant específico.
    Corpo da requisição (JSON):
    {
        "tenant_id": "VC-2024-001",
        "message_type": "post_service|follow_up_1|...",
        "template": "Olá [NOME], ...",
        "tags": "visitante, novo" (opcional)
    }
    """
    data = request.get_json()
    
    if not data or 'tenant_id' not in data or 'message_type' not in data or 'template' not in data:
        return jsonify({'error': 'tenant_id, message_type, and template are required'}), 400
    
    # Verificar se o tenant existe
    tenant = Tenant.query.get(data['tenant_id'])
    if not tenant:
        return jsonify({'error': 'Tenant not found'}), 404
    
    # Verificar se já existe uma mensagem com o mesmo tipo para o tenant
    existing = AutoMessage.query.filter_by(tenant_id=data['tenant_id'], message_type=data['message_type']).first()
    if existing:
        return jsonify({'error': 'Message type already exists for this tenant'}), 409
    
    new_auto_message = AutoMessage(
        tenant_id=data['tenant_id'],
        message_type=data['message_type'],
        template=data['template'],
        tags=data.get('tags')
    )
    
    db.session.add(new_auto_message)
    db.session.commit()
    
    return jsonify(new_auto_message.to_dict()), 201

@auto_message_bp.route('/auto_messages/<tenant_id>/<int:message_id>', methods=['PUT'])
def update_auto_message(tenant_id, message_id):
    """
    Atualiza uma mensagem automática específica de um tenant.
    """
    auto_message = AutoMessage.query.filter_by(id=message_id, tenant_id=tenant_id).first()
    if not auto_message:
        return jsonify({'error': 'Auto message not found'}), 404
    
    data = request.get_json()
    
    if 'template' in data:
        auto_message.template = data['template']
    if 'tags' in data:
        auto_message.tags = data['tags']
    
    db.session.commit()
    
    return jsonify(auto_message.to_dict()), 200

@auto_message_bp.route('/auto_messages/<tenant_id>/<int:message_id>', methods=['DELETE'])
def delete_auto_message(tenant_id, message_id):
    """
    Deleta uma mensagem automática específica de um tenant.
    """
    auto_message = AutoMessage.query.filter_by(id=message_id, tenant_id=tenant_id).first()
    if not auto_message:
        return jsonify({'error': 'Auto message not found'}), 404
    
    db.session.delete(auto_message)
    db.session.commit()
    
    return jsonify({'message': 'Auto message deleted successfully'}), 200

