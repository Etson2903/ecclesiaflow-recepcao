from flask import Blueprint, request, jsonify
from src.models import db, Praise, Tenant
from datetime import datetime

praise_bp = Blueprint('praise', __name__)

@praise_bp.route('/praises/<tenant_id>', methods=['GET'])
def get_praises(tenant_id):
    """
    Retorna todos os louvores de um tenant específico.
    Query params opcionais:
    - status=pendente|aprovado|rejeitado: Filtrar por status
    """
    # Verificar se o tenant existe
    tenant = Tenant.query.get(tenant_id)
    if not tenant:
        return jsonify({'error': 'Tenant not found'}), 404
    
    # Filtrar por status se solicitado
    status = request.args.get('status')
    
    if status:
        praises = Praise.query.filter_by(tenant_id=tenant_id, status=status).order_by(Praise.timestamp.desc()).all()
    else:
        praises = Praise.query.filter_by(tenant_id=tenant_id).order_by(Praise.timestamp.desc()).all()
    
    return jsonify([praise.to_dict() for praise in praises]), 200

@praise_bp.route('/praises/<tenant_id>/<int:praise_id>', methods=['GET'])
def get_praise(tenant_id, praise_id):
    """
    Retorna um louvor específico de um tenant.
    """
    praise = Praise.query.filter_by(id=praise_id, tenant_id=tenant_id).first()
    if not praise:
        return jsonify({'error': 'Praise not found'}), 404
    return jsonify(praise.to_dict()), 200

@praise_bp.route('/praises', methods=['POST'])
def create_praise():
    """
    Cria um novo louvor para um tenant específico.
    Corpo da requisição (JSON):
    {
        "tenant_id": "VC-2024-001",
        "title": "Título do Louvor",
        "requester": "Nome do Solicitante",
        "key": "C" (opcional),
        "bpm": 120 (opcional),
        "duration": 4.5 (opcional)
    }
    """
    data = request.get_json()
    
    if not data or 'tenant_id' not in data or 'title' not in data or 'requester' not in data:
        return jsonify({'error': 'tenant_id, title, and requester are required'}), 400
    
    # Verificar se o tenant existe
    tenant = Tenant.query.get(data['tenant_id'])
    if not tenant:
        return jsonify({'error': 'Tenant not found'}), 404
    
    new_praise = Praise(
        tenant_id=data['tenant_id'],
        title=data['title'],
        requester=data['requester'],
        key=data.get('key'),
        bpm=data.get('bpm'),
        duration=data.get('duration'),
        status='pendente'
    )
    
    db.session.add(new_praise)
    db.session.commit()
    
    return jsonify(new_praise.to_dict()), 201

@praise_bp.route('/praises/<tenant_id>/<int:praise_id>/approve', methods=['POST'])
def approve_praise(tenant_id, praise_id):
    """
    Aprova um louvor específico de um tenant.
    Corpo da requisição (JSON):
    {
        "approver": "Nome do Aprovador"
    }
    """
    praise = Praise.query.filter_by(id=praise_id, tenant_id=tenant_id).first()
    if not praise:
        return jsonify({'error': 'Praise not found'}), 404
    
    data = request.get_json()
    approver = data.get('approver', 'Sistema') if data else 'Sistema'
    
    praise.status = 'aprovado'
    praise.approver = approver
    praise.approval_timestamp = datetime.utcnow()
    
    db.session.commit()
    
    return jsonify(praise.to_dict()), 200

@praise_bp.route('/praises/<tenant_id>/<int:praise_id>/reject', methods=['POST'])
def reject_praise(tenant_id, praise_id):
    """
    Rejeita um louvor específico de um tenant.
    """
    praise = Praise.query.filter_by(id=praise_id, tenant_id=tenant_id).first()
    if not praise:
        return jsonify({'error': 'Praise not found'}), 404
    
    praise.status = 'rejeitado'
    
    db.session.commit()
    
    return jsonify(praise.to_dict()), 200

@praise_bp.route('/praises/<tenant_id>/<int:praise_id>', methods=['PUT'])
def update_praise(tenant_id, praise_id):
    """
    Atualiza um louvor específico de um tenant.
    """
    praise = Praise.query.filter_by(id=praise_id, tenant_id=tenant_id).first()
    if not praise:
        return jsonify({'error': 'Praise not found'}), 404
    
    data = request.get_json()
    
    if 'title' in data:
        praise.title = data['title']
    if 'requester' in data:
        praise.requester = data['requester']
    if 'key' in data:
        praise.key = data['key']
    if 'bpm' in data:
        praise.bpm = data['bpm']
    if 'duration' in data:
        praise.duration = data['duration']
    
    db.session.commit()
    
    return jsonify(praise.to_dict()), 200

@praise_bp.route('/praises/<tenant_id>/<int:praise_id>', methods=['DELETE'])
def delete_praise(tenant_id, praise_id):
    """
    Deleta um louvor específico de um tenant.
    """
    praise = Praise.query.filter_by(id=praise_id, tenant_id=tenant_id).first()
    if not praise:
        return jsonify({'error': 'Praise not found'}), 404
    
    db.session.delete(praise)
    db.session.commit()
    
    return jsonify({'message': 'Praise deleted successfully'}), 200

