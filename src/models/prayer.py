from datetime import datetime
from src.models import db

class Prayer(db.Model):
    """
    Modelo para representar pedidos de oração (isolados por tenant).
    """
    __tablename__ = 'prayers'
    
    id = db.Column(db.Integer, primary_key=True)
    tenant_id = db.Column(db.String(50), db.ForeignKey('tenants.id'), nullable=False)
    name = db.Column(db.String(200), nullable=True)
    phone = db.Column(db.String(20), nullable=True)
    request = db.Column(db.Text, nullable=False)
    privacy = db.Column(db.String(20), nullable=False, default='private')  # 'private', 'public'
    status = db.Column(db.String(20), nullable=False, default='pendente')  # 'pendente', 'orado'
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Prayer {self.id} - Tenant {self.tenant_id}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'tenant_id': self.tenant_id,
            'name': self.name,
            'phone': self.phone,
            'request': self.request,
            'privacy': self.privacy,
            'status': self.status,
            'timestamp': self.timestamp.isoformat()
        }

