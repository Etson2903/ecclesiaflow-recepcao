from flask import Blueprint, request, jsonify
from src.models import db, Notice, Tenant

notice_bp = Blueprint('notice', __name__)

@notice_bp.route('/notices/<tenant_id>', methods=['GET'])
def get_notices(tenant_id):
    """
    Retorna todos os avisos de um tenant específico.
    Query params opcionais:
    - pinned_only=true: Retorna apenas avisos fixos
    """
    # Verificar se o tenant existe
    tenant = Tenant.query.get(tenant_id)
    if not tenant:
        return jsonify({'error': 'Tenant not found'}), 404
    
    # Filtrar por avisos fixos se solicitado
    pinned_only = request.args.get('pinned_only', 'false').lower() == 'true'
    
    if pinned_only:
        notices = Notice.query.filter_by(tenant_id=tenant_id, is_pinned=True).order_by(Notice.created_at.desc()).all()
    else:
        notices = Notice.query.filter_by(tenant_id=tenant_id).order_by(Notice.is_pinned.desc(), Notice.created_at.desc()).all()
    
    return jsonify([notice.to_dict() for notice in notices]), 200

@notice_bp.route('/notices/<tenant_id>/<int:notice_id>', methods=['GET'])
def get_notice(tenant_id, notice_id):
    """
    Retorna um aviso específico de um tenant.
    """
    notice = Notice.query.filter_by(id=notice_id, tenant_id=tenant_id).first()
    if not notice:
        return jsonify({'error': 'Notice not found'}), 404
    return jsonify(notice.to_dict()), 200

@notice_bp.route('/notices', methods=['POST'])
def create_notice():
    """
    Cria um novo aviso para um tenant específico.
    Corpo da requisição (JSON):
    {
        "tenant_id": "VC-2024-001",
        "title": "Título do Aviso",
        "content": "Conteúdo do aviso",
        "is_pinned": false (opcional, padrão: false)
    }
    """
    data = request.get_json()
    
    if not data or 'tenant_id' not in data or 'title' not in data or 'content' not in data:
        return jsonify({'error': 'tenant_id, title, and content are required'}), 400
    
    # Verificar se o tenant existe
    tenant = Tenant.query.get(data['tenant_id'])
    if not tenant:
        return jsonify({'error': 'Tenant not found'}), 404
    
    new_notice = Notice(
        tenant_id=data['tenant_id'],
        title=data['title'],
        content=data['content'],
        is_pinned=data.get('is_pinned', False)
    )
    
    db.session.add(new_notice)
    db.session.commit()
    
    return jsonify(new_notice.to_dict()), 201

@notice_bp.route('/notices/<tenant_id>/<int:notice_id>', methods=['PUT'])
def update_notice(tenant_id, notice_id):
    """
    Atualiza um aviso específico de um tenant.
    Corpo da requisição (JSON):
    {
        "title": "Novo Título" (opcional),
        "content": "Novo Conteúdo" (opcional),
        "is_pinned": true (opcional)
    }
    """
    notice = Notice.query.filter_by(id=notice_id, tenant_id=tenant_id).first()
    if not notice:
        return jsonify({'error': 'Notice not found'}), 404
    
    data = request.get_json()
    
    if 'title' in data:
        notice.title = data['title']
    if 'content' in data:
        notice.content = data['content']
    if 'is_pinned' in data:
        notice.is_pinned = data['is_pinned']
    
    db.session.commit()
    
    return jsonify(notice.to_dict()), 200

@notice_bp.route('/notices/<tenant_id>/<int:notice_id>', methods=['DELETE'])
def delete_notice(tenant_id, notice_id):
    """
    Deleta um aviso específico de um tenant.
    """
    notice = Notice.query.filter_by(id=notice_id, tenant_id=tenant_id).first()
    if not notice:
        return jsonify({'error': 'Notice not found'}), 404
    
    db.session.delete(notice)
    db.session.commit()
    
    return jsonify({'message': 'Notice deleted successfully'}), 200

