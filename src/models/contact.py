from datetime import datetime
from src.models import db

class Contact(db.Model):
    """
    Modelo para representar contatos da igreja (isolados por tenant).
    """
    __tablename__ = 'contacts'
    
    id = db.Column(db.Integer, primary_key=True)
    tenant_id = db.Column(db.String(50), db.ForeignKey('tenants.id'), nullable=False)
    name = db.Column(db.String(200), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    category = db.Column(db.String(50), nullable=False)  # 'dirigente', 'midia', 'intercessao', 'outro'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Contact {self.name} - {self.category} - Tenant {self.tenant_id}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'tenant_id': self.tenant_id,
            'name': self.name,
            'phone': self.phone,
            'category': self.category,
            'created_at': self.created_at.isoformat()
        }

