from datetime import datetime
from src.models import db

class Tenant(db.Model):
    """
    Modelo para representar uma igreja (tenant) no sistema multi-tenant.
    """
    __tablename__ = 'tenants'
    
    id = db.Column(db.String(50), primary_key=True)  # Ex: VC-2024-001
    name = db.Column(db.String(200), nullable=False)
    license_key = db.Column(db.String(100), nullable=False)
    license_end = db.Column(db.DateTime, nullable=False)
    status = db.Column(db.String(20), nullable=False)  # 'demo', 'active', 'expired'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relacionamentos
    users = db.relationship('User', backref='tenant', lazy=True, cascade='all, delete-orphan')
    visitors = db.relationship('Visitor', backref='tenant', lazy=True, cascade='all, delete-orphan')
    praises = db.relationship('Praise', backref='tenant', lazy=True, cascade='all, delete-orphan')
    prayers = db.relationship('Prayer', backref='tenant', lazy=True, cascade='all, delete-orphan')
    contacts = db.relationship('Contact', backref='tenant', lazy=True, cascade='all, delete-orphan')
    auto_messages = db.relationship('AutoMessage', backref='tenant', lazy=True, cascade='all, delete-orphan')
    notices = db.relationship('Notice', backref='tenant', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Tenant {self.id} - {self.name}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'license_key': self.license_key,
            'license_end': self.license_end.isoformat(),
            'status': self.status,
            'created_at': self.created_at.isoformat()
        }

