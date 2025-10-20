from flask import Blueprint, request, jsonify
from src.models import db, Contact, Tenant

contact_bp = Blueprint('contact', __name__)

@contact_bp.route('/contacts/<tenant_id>', methods=['GET'])
def get_contacts(tenant_id):
    """
    Retorna todos os contatos de um tenant específico.
    Query params opcionais:
    - category=dirigente|midia|intercessao|outro: Filtrar por categoria
    """
    # Verificar se o tenant existe
    tenant = Tenant.query.get(tenant_id)
    if not tenant:
        return jsonify({'error': 'Tenant not found'}), 404
    
    # Filtrar por categoria se solicitado
    category = request.args.get('category')
    
    if category:
        contacts = Contact.query.filter_by(tenant_id=tenant_id, category=category).order_by(Contact.name).all()
    else:
        contacts = Contact.query.filter_by(tenant_id=tenant_id).order_by(Contact.category, Contact.name).all()
    
    return jsonify([contact.to_dict() for contact in contacts]), 200

@contact_bp.route('/contacts/<tenant_id>/<int:contact_id>', methods=['GET'])
def get_contact(tenant_id, contact_id):
    """
    Retorna um contato específico de um tenant.
    """
    contact = Contact.query.filter_by(id=contact_id, tenant_id=tenant_id).first()
    if not contact:
        return jsonify({'error': 'Contact not found'}), 404
    return jsonify(contact.to_dict()), 200

@contact_bp.route('/contacts', methods=['POST'])
def create_contact():
    """
    Cria um novo contato para um tenant específico.
    Corpo da requisição (JSON):
    {
        "tenant_id": "VC-2024-001",
        "name": "Nome do Contato",
        "phone": "5511987654321",
        "category": "dirigente|midia|intercessao|outro"
    }
    """
    data = request.get_json()
    
    if not data or 'tenant_id' not in data or 'name' not in data or 'phone' not in data or 'category' not in data:
        return jsonify({'error': 'tenant_id, name, phone, and category are required'}), 400
    
    # Verificar se o tenant existe
    tenant = Tenant.query.get(data['tenant_id'])
    if not tenant:
        return jsonify({'error': 'Tenant not found'}), 404
    
    new_contact = Contact(
        tenant_id=data['tenant_id'],
        name=data['name'],
        phone=data['phone'],
        category=data['category']
    )
    
    db.session.add(new_contact)
    db.session.commit()
    
    return jsonify(new_contact.to_dict()), 201

@contact_bp.route('/contacts/<tenant_id>/<int:contact_id>', methods=['PUT'])
def update_contact(tenant_id, contact_id):
    """
    Atualiza um contato específico de um tenant.
    """
    contact = Contact.query.filter_by(id=contact_id, tenant_id=tenant_id).first()
    if not contact:
        return jsonify({'error': 'Contact not found'}), 404
    
    data = request.get_json()
    
    if 'name' in data:
        contact.name = data['name']
    if 'phone' in data:
        contact.phone = data['phone']
    if 'category' in data:
        contact.category = data['category']
    
    db.session.commit()
    
    return jsonify(contact.to_dict()), 200

@contact_bp.route('/contacts/<tenant_id>/<int:contact_id>', methods=['DELETE'])
def delete_contact(tenant_id, contact_id):
    """
    Deleta um contato específico de um tenant.
    """
    contact = Contact.query.filter_by(id=contact_id, tenant_id=tenant_id).first()
    if not contact:
        return jsonify({'error': 'Contact not found'}), 404
    
    db.session.delete(contact)
    db.session.commit()
    
    return jsonify({'message': 'Contact deleted successfully'}), 200

