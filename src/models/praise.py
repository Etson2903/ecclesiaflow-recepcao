from datetime import datetime
from src.models import db

class Praise(db.Model):
    """
    Modelo para representar louvores solicitados (isolados por tenant).
    """
    __tablename__ = 'praises'
    
    id = db.Column(db.Integer, primary_key=True)
    tenant_id = db.Column(db.String(50), db.ForeignKey('tenants.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    requester = db.Column(db.String(200), nullable=False)
    key = db.Column(db.String(10), nullable=True)  # Tom (ex: C, Dm)
    bpm = db.Column(db.Integer, nullable=True)
    duration = db.Column(db.Float, nullable=True)  # Duração em minutos
    status = db.Column(db.String(20), nullable=False, default='pendente')  # 'pendente', 'aprovado', 'rejeitado'
    approver = db.Column(db.String(50), nullable=True)
    approval_timestamp = db.Column(db.DateTime, nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Praise {self.title} - Tenant {self.tenant_id}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'tenant_id': self.tenant_id,
            'title': self.title,
            'requester': self.requester,
            'key': self.key,
            'bpm': self.bpm,
            'duration': self.duration,
            'status': self.status,
            'approver': self.approver,
            'approval_timestamp': self.approval_timestamp.isoformat() if self.approval_timestamp else None,
            'timestamp': self.timestamp.isoformat()
        }

