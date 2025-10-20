from datetime import datetime
from src.models import db

class AutoMessage(db.Model):
    """
    Modelo para representar mensagens automáticas (isoladas por tenant).
    """
    __tablename__ = 'auto_messages'
    
    id = db.Column(db.Integer, primary_key=True)
    tenant_id = db.Column(db.String(50), db.ForeignKey('tenants.id'), nullable=False)
    message_type = db.Column(db.String(50), nullable=False)  # 'post_service', 'follow_up_1', etc.
    template = db.Column(db.Text, nullable=False)
    tags = db.Column(db.String(200), nullable=True)  # Tags separadas por vírgula
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Índice composto para garantir message_type único por tenant
    __table_args__ = (
        db.UniqueConstraint('tenant_id', 'message_type', name='unique_tenant_message_type'),
    )
    
    def __repr__(self):
        return f'<AutoMessage {self.message_type} - Tenant {self.tenant_id}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'tenant_id': self.tenant_id,
            'message_type': self.message_type,
            'template': self.template,
            'tags': self.tags,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }

