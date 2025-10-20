from datetime import datetime
from src.models import db

class Visitor(db.Model):
    """
    Modelo para representar visitantes cadastrados (isolados por tenant).
    """
    __tablename__ = 'visitors'
    
    id = db.Column(db.Integer, primary_key=True)
    tenant_id = db.Column(db.String(50), db.ForeignKey('tenants.id'), nullable=False)
    name = db.Column(db.String(200), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    tags = db.Column(db.String(200), nullable=True)  # Tags separadas por vírgula
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Visitor {self.name} - Tenant {self.tenant_id}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'tenant_id': self.tenant_id,
            'name': self.name,
            'phone': self.phone,
            'tags': self.tags,
            'timestamp': self.timestamp.isoformat()
        }

