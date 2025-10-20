import os
import sys
sys.path.insert(0, os.path.dirname(__file__))

from src.main import app
from src.models import db, Tenant, User, Visitor, Contact, AutoMessage, Notice
from datetime import datetime, timedelta

def seed_database():
    with app.app_context():
        # Limpar dados existentes
        db.drop_all()
        db.create_all()
        
        print("Criando dados de demonstração...")
        
        # Criar Tenants (Igrejas)
        tenant1 = Tenant(
            id='VC-2024-001',
            name='Igreja Matriz Alpha',
            license_key='DEMO-001',
            license_end=datetime.utcnow() + timedelta(days=15),
            status='demo'
        )
        
        tenant2 = Tenant(
            id='VC-2024-002',
            name='Congregação Beta',
            license_key='ACTIVE-002',
            license_end=datetime.utcnow() + timedelta(days=365),
            status='active'
        )
        
        db.session.add(tenant1)
        db.session.add(tenant2)
        db.session.commit()
        print("✓ Tenants criados")
        
        # Criar Usuários para Igreja Matriz Alpha
        user1 = User(tenant_id='VC-2024-001', username='portaria1', password='123', role='portaria')
        user2 = User(tenant_id='VC-2024-001', username='dirigente1', password='123', role='dirigente')
        user3 = User(tenant_id='VC-2024-001', username='midia1', password='123', role='midia')
        user4 = User(tenant_id='VC-2024-001', username='intercessao1', password='123', role='intercessao')
        
        # Criar Usuários para Congregação Beta
        user5 = User(tenant_id='VC-2024-002', username='portaria2', password='123', role='portaria')
        user6 = User(tenant_id='VC-2024-002', username='dirigente2', password='123', role='dirigente')
        
        db.session.add_all([user1, user2, user3, user4, user5, user6])
        db.session.commit()
        print("✓ Usuários criados")
        
        # Criar Contatos para Igreja Matriz Alpha
        contact1 = Contact(tenant_id='VC-2024-001', name='Pr. João Silva', phone='5511988887777', category='dirigente')
        contact2 = Contact(tenant_id='VC-2024-001', name='Equipe Mídia Alpha', phone='5511999998888', category='midia')
        contact3 = Contact(tenant_id='VC-2024-001', name='Equipe Intercessão', phone='5511977776666', category='intercessao')
        
        db.session.add_all([contact1, contact2, contact3])
        db.session.commit()
        print("✓ Contatos criados")
        
        # Criar Mensagens Automáticas para Igreja Matriz Alpha
        msg1 = AutoMessage(
            tenant_id='VC-2024-001',
            message_type='post_service',
            template='Olá [NOME], que bom te ter conosco hoje! Que Deus te abençoe.',
            tags='visitante'
        )
        
        msg2 = AutoMessage(
            tenant_id='VC-2024-001',
            message_type='follow_up_1',
            template='Passando para saber como você está após o culto. Gostaria de conversar?',
            tags='visitante'
        )
        
        db.session.add_all([msg1, msg2])
        db.session.commit()
        print("✓ Mensagens automáticas criadas")
        
        # Criar Avisos para Igreja Matriz Alpha
        notice1 = Notice(
            tenant_id='VC-2024-001',
            title='Culto de Celebração - Domingo',
            content='Neste domingo teremos um culto especial de celebração às 19h. Todos estão convidados!',
            is_pinned=True
        )
        
        notice2 = Notice(
            tenant_id='VC-2024-001',
            title='Reunião de Oração',
            content='Toda terça-feira às 20h temos reunião de oração. Participe!',
            is_pinned=False
        )
        
        notice3 = Notice(
            tenant_id='VC-2024-001',
            title='Campanha de Doação',
            content='Estamos arrecadando alimentos para famílias carentes. Traga sua contribuição!',
            is_pinned=True
        )
        
        db.session.add_all([notice1, notice2, notice3])
        db.session.commit()
        print("✓ Avisos criados")
        
        # Criar Visitantes de exemplo
        visitor1 = Visitor(
            tenant_id='VC-2024-001',
            name='Maria Santos',
            phone='5511987654321',
            tags='novo, jovem'
        )
        
        visitor2 = Visitor(
            tenant_id='VC-2024-001',
            name='José Oliveira',
            phone='5511976543210',
            tags='visitante'
        )
        
        db.session.add_all([visitor1, visitor2])
        db.session.commit()
        print("✓ Visitantes criados")
        
        print("\n✅ Banco de dados populado com sucesso!")
        print("\n📊 Resumo:")
        print(f"  - Tenants: {Tenant.query.count()}")
        print(f"  - Usuários: {User.query.count()}")
        print(f"  - Contatos: {Contact.query.count()}")
        print(f"  - Mensagens Automáticas: {AutoMessage.query.count()}")
        print(f"  - Avisos: {Notice.query.count()}")
        print(f"  - Visitantes: {Visitor.query.count()}")

if __name__ == '__main__':
    seed_database()

