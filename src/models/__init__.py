from flask_sqlalchemy import SQLAlchemy

# Instância central do SQLAlchemy
db = SQLAlchemy()

# Importar todos os modelos para garantir que sejam registrados
from src.models.tenant import Tenant
from src.models.user import User
from src.models.visitor import Visitor
from src.models.praise import Praise
from src.models.prayer import Prayer
from src.models.contact import Contact
from src.models.auto_message import AutoMessage
from src.models.notice import Notice

