from flask import Blueprint, request, jsonify
from src.models import db, Tenant
from datetime import datetime, timedelta

tenant_bp = Blueprint('tenant', __name__)

@tenant_bp.route('/tenants', methods=['GET'])
def get_tenants():
    """
    Retorna a lista de todos os tenants (igrejas) cadastrados.
    """
    tenants = Tenant.query.all()
    return jsonify([tenant.to_dict() for tenant in tenants]), 200

@tenant_bp.route('/tenants/<tenant_id>', methods=['GET'])
def get_tenant(tenant_id):
    """
    Retorna os detalhes de um tenant específico.
    """
    tenant = Tenant.query.get(tenant_id)
    if not tenant:
        return jsonify({'error': 'Tenant not found'}), 404
    return jsonify(tenant.to_dict()), 200

@tenant_bp.route('/tenants', methods=['POST'])
def create_tenant():
    """
    Cria um novo tenant (igreja) no sistema.
    Corpo da requisição (JSON):
    {
        "name": "Nome da Igreja",
        "license_key": "DEMO-001" (opcional),
        "status": "demo" (opcional, padrão: demo)
    }
    """
    data = request.get_json()
    
    if not data or 'name' not in data:
        return jsonify({'error': 'Name is required'}), 400
    
    # Gerar tenant_id único
    year = datetime.now().year
    count = Tenant.query.filter(Tenant.id.like(f'VC-{year}-%')).count()
    tenant_id = f'VC-{year}-{str(count + 1).zfill(3)}'
    
    # Configurar licença
    license_key = data.get('license_key', f'DEMO-{str(count + 1).zfill(3)}')
    status = data.get('status', 'demo')
    
    if status == 'demo' or license_key.startswith('DEMO'):
        license_end = datetime.utcnow() + timedelta(days=15)
        status = 'demo'
    elif license_key.startswith('ACTIVE'):
        license_end = datetime.utcnow() + timedelta(days=365)
        status = 'active'
    else:
        license_end = datetime.utcnow() + timedelta(days=15)
        status = 'demo'
    
    new_tenant = Tenant(
        id=tenant_id,
        name=data['name'],
        license_key=license_key,
        license_end=license_end,
        status=status
    )
    
    db.session.add(new_tenant)
    db.session.commit()
    
    return jsonify(new_tenant.to_dict()), 201

@tenant_bp.route('/tenants/<tenant_id>/renew', methods=['POST'])
def renew_tenant_license(tenant_id):
    """
    Renova a licença de um tenant por 1 ano.
    """
    tenant = Tenant.query.get(tenant_id)
    if not tenant:
        return jsonify({'error': 'Tenant not found'}), 404
    
    # Renovar por 1 ano a partir da data atual ou da data de vencimento (se ainda ativa)
    if tenant.license_end > datetime.utcnow():
        tenant.license_end = tenant.license_end + timedelta(days=365)
    else:
        tenant.license_end = datetime.utcnow() + timedelta(days=365)
    
    tenant.status = 'active'
    tenant.license_key = f'ACTIVE-{tenant_id.split("-")[2]}-{datetime.now().year}'
    
    db.session.commit()
    
    return jsonify(tenant.to_dict()), 200

@tenant_bp.route('/tenants/<tenant_id>/activate', methods=['POST'])
def activate_tenant_license(tenant_id):
    """
    Ativa uma licença de um tenant com uma chave fornecida.
    Corpo da requisição (JSON):
    {
        "license_key": "ACTIVE-001-2024"
    }
    """
    tenant = Tenant.query.get(tenant_id)
    if not tenant:
        return jsonify({'error': 'Tenant not found'}), 404
    
    data = request.get_json()
    if not data or 'license_key' not in data:
        return jsonify({'error': 'License key is required'}), 400
    
    license_key = data['license_key']
    
    if license_key.upper().startswith('ACTIVE'):
        tenant.license_key = license_key
        tenant.license_end = datetime.utcnow() + timedelta(days=365)
        tenant.status = 'active'
    elif license_key.upper().startswith('DEMO'):
        tenant.license_key = license_key
        tenant.license_end = datetime.utcnow() + timedelta(days=15)
        tenant.status = 'demo'
    else:
        return jsonify({'error': 'Invalid license key format'}), 400
    
    db.session.commit()
    
    return jsonify(tenant.to_dict()), 200

