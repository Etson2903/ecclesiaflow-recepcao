from datetime import datetime
from src.models import db

class User(db.Model):
    """
    Modelo para representar usuários do sistema (isolados por tenant).
    """
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    tenant_id = db.Column(db.String(50), db.ForeignKey('tenants.id'), nullable=False)
    username = db.Column(db.String(80), nullable=False)
    password = db.Column(db.String(200), nullable=False)  # Em produção, usar hash (bcrypt)
    role = db.Column(db.String(50), nullable=False)  # 'portaria', 'dirigente', 'midia', 'intercessao'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Índice composto para garantir username único por tenant
    __table_args__ = (
        db.UniqueConstraint('tenant_id', 'username', name='unique_tenant_username'),
    )
    
    def __repr__(self):
        return f'<User {self.username} - Tenant {self.tenant_id}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'tenant_id': self.tenant_id,
            'username': self.username,
            'role': self.role,
            'created_at': self.created_at.isoformat()
        }

