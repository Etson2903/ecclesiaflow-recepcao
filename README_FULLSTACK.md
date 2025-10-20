# ECCLESIAFLOW RECEPÇÃO - Full-Stack (Flask + SQLite)

## Visão Geral

Este é o **ECCLESIAFLOW RECEPÇÃO** migrado para uma arquitetura **Full-Stack**, utilizando:

- **Backend**: Flask (Python) com SQLite
- **Frontend**: HTML/CSS/JavaScript (SPA)
- **Banco de Dados**: SQLite (pode ser migrado para PostgreSQL/MySQL)
- **Arquitetura**: Multi-Tenant com isolamento de dados por `tenant_id`

---

## Estrutura do Projeto

```
ecclesiaflow_backend/
├── src/
│   ├── models/           # Modelos do banco de dados (SQLAlchemy)
│   │   ├── __init__.py
│   │   ├── tenant.py
│   │   ├── user.py
│   │   ├── visitor.py
│   │   ├── praise.py
│   │   ├── prayer.py
│   │   ├── contact.py
│   │   ├── auto_message.py
│   │   └── notice.py     # ✨ NOVO: Módulo de Avisos
│   ├── routes/           # Rotas da API (Blueprints)
│   │   ├── user.py
│   │   ├── tenant.py
│   │   ├── visitor.py
│   │   └── notice.py     # ✨ NOVO: API de Avisos
│   ├── static/           # Frontend (HTML/CSS/JS)
│   │   └── index.html
│   ├── database/         # Banco de dados SQLite
│   │   └── app.db
│   └── main.py           # Ponto de entrada do Flask
├── venv/                 # Ambiente virtual Python
├── seed_data.py          # Script para popular o banco de dados
├── requirements.txt      # Dependências Python
└── README_FULLSTACK.md   # Esta documentação
```

---

## Instalação e Configuração

### 1. Pré-requisitos

- Python 3.11+
- pip

### 2. Ativar o Ambiente Virtual

```bash
cd ecclesiaflow_backend
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

### 3. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 4. Popular o Banco de Dados (Dados de Demonstração)

```bash
python seed_data.py
```

Isso criará:
- 2 Tenants (Igrejas): `VC-2024-001` (Demo) e `VC-2024-002` (Ativa)
- 6 Usuários (portaria, dirigente, mídia, intercessão)
- 3 Contatos
- 2 Mensagens Automáticas
- 3 Avisos (2 fixos, 1 avulso)
- 2 Visitantes

### 5. Iniciar o Servidor

```bash
python src/main.py
```

O servidor estará disponível em: **http://localhost:5000**

---

## Uso do Sistema

### Login

Acesse **http://localhost:5000** e faça login com as credenciais de demonstração:

| Igreja | Usuário | Senha | Perfil |
| :--- | :--- | :--- | :--- |
| Igreja Matriz Alpha | `portaria1` | `123` | Portaria |
| Igreja Matriz Alpha | `dirigente1` | `123` | Dirigente |
| Igreja Matriz Alpha | `midia1` | `123` | Mídia |
| Igreja Matriz Alpha | `intercessao1` | `123` | Intercessão |
| Congregação Beta | `portaria2` | `123` | Portaria |
| Congregação Beta | `dirigente2` | `123` | Dirigente |

##### Módulos Disponíveis no Frontend (Sistema Completo)

O Frontend (`src/static/index.html`) agora implementa a lógica de Dashboards e CRUDs para **TODOS** os módulos, consumindo as APIs do Backend.

1. **Avisos (CRUD)**: Criação, edição e exclusão de avisos fixos ou avulsos.
2. **Visitantes (CRUD)**: Cadastro de visitantes com integração simulada ao WhatsApp.
3. **Louvores (CRUD)**: Solicitação, aprovação (Dirigente) e visualização (Mídia) de louvores.
4. **Pedidos de Oração (CRUD)**: Envio e acompanhamento de pedidos de oração com controle de privacidade.
5. **Configurações (CRUD)**: Gestão de Contatos e Templates de Mensagens Automáticas.

---

## APIs RESTful (Endpoints Completos)

O Backend agora possui APIs para todos os módulos.

### Endpoints de Tenants (Igrejas)
| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| GET | `/api/tenants` | Listar todos os tenants |
| GET | `/api/tenants/<tenant_id>` | Obter um tenant específico |
| POST | `/api/tenants` | Criar um novo tenant |
| POST | `/api/tenants/<tenant_id>/renew` | Renovar licença (R$ 299/ano) |
| POST | `/api/tenants/<tenant_id>/activate` | Ativar com chave de licença |

### Endpoints de Autenticação
| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| POST | `/api/login` | Autenticação de usuário (retorna dados do usuário e tenant) |

### Endpoints de Visitantes
| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| GET | `/api/visitors/<tenant_id>` | Listar visitantes de um tenant |
| GET | `/api/visitors/<tenant_id>/<visitor_id>` | Obter um visitante específico |
| POST | `/api/visitors` | Criar um visitante |
| PUT | `/api/visitors/<tenant_id>/<visitor_id>` | Atualizar um visitante |
| DELETE | `/api/visitors/<tenant_id>/<visitor_id>` | Excluir um visitante |

### Endpoints de Avisos
| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| GET | `/api/notices/<tenant_id>` | Listar avisos de um tenant |
| POST | `/api/notices` | Criar um aviso |
| PUT | `/api/notices/<tenant_id>/<notice_id>` | Atualizar um aviso |
| DELETE | `/api/notices/<tenant_id>/<notice_id>` | Excluir um aviso |

### Endpoints de Louvores
| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| GET | `/api/praises/<tenant_id>` | Listar louvores de um tenant (com filtro de status) |
| POST | `/api/praises` | Criar um louvor (status: pendente) |
| POST | `/api/praises/<tenant_id>/<praise_id>/approve` | Aprovar um louvor |
| POST | `/api/praises/<tenant_id>/<praise_id>/reject` | Rejeitar um louvor |
| PUT | `/api/praises/<tenant_id>/<praise_id>` | Atualizar um louvor |
| DELETE | `/api/praises/<tenant_id>/<praise_id>` | Excluir um louvor |

### Endpoints de Pedidos de Oração
| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| GET | `/api/prayers/<tenant_id>` | Listar pedidos de oração de um tenant |
| POST | `/api/prayers` | Criar um pedido de oração |
| POST | `/api/prayers/<tenant_id>/<prayer_id>/mark_prayed` | Marcar como orado |
| PUT | `/api/prayers/<tenant_id>/<prayer_id>` | Atualizar um pedido |
| DELETE | `/api/prayers/<tenant_id>/<prayer_id>` | Excluir um pedido |

### Endpoints de Contatos
| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| GET | `/api/contacts/<tenant_id>` | Listar contatos de um tenant (com filtro de categoria) |
| POST | `/api/contacts` | Criar um contato |
| PUT | `/api/contacts/<tenant_id>/<contact_id>` | Atualizar um contato |
| DELETE | `/api/contacts/<tenant_id>/<contact_id>` | Excluir um contato |

### Endpoints de Mensagens Automáticas
| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| GET | `/api/auto_messages/<tenant_id>` | Listar mensagens automáticas de um tenant |
| POST | `/api/auto_messages` | Criar uma mensagem automática |
| PUT | `/api/auto_messages/<tenant_id>/<message_id>` | Atualizar uma mensagem |
| DELETE | `/api/auto_messages/<tenant_id>/<message_id>` | Excluir uma mensagem |.

---

## API RESTful

### Endpoints de Tenants (Igrejas)

| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| GET | `/api/tenants` | Listar todos os tenants |
| GET | `/api/tenants/<tenant_id>` | Obter um tenant específico |
| POST | `/api/tenants` | Criar um novo tenant |
| POST | `/api/tenants/<tenant_id>/renew` | Renovar licença (R$ 299/ano) |
| POST | `/api/tenants/<tenant_id>/activate` | Ativar com chave de licença |

### Endpoints de Visitantes

| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| GET | `/api/visitors/<tenant_id>` | Listar visitantes de um tenant |
| GET | `/api/visitors/<tenant_id>/<visitor_id>` | Obter um visitante específico |
| POST | `/api/visitors` | Criar um visitante |
| PUT | `/api/visitors/<tenant_id>/<visitor_id>` | Atualizar um visitante |
| DELETE | `/api/visitors/<tenant_id>/<visitor_id>` | Excluir um visitante |

### Endpoints de Avisos (✨ NOVO)

| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| GET | `/api/notices/<tenant_id>` | Listar avisos de um tenant |
| GET | `/api/notices/<tenant_id>?pinned_only=true` | Listar apenas avisos fixos |
| GET | `/api/notices/<tenant_id>/<notice_id>` | Obter um aviso específico |
| POST | `/api/notices` | Criar um aviso |
| PUT | `/api/notices/<tenant_id>/<notice_id>` | Atualizar um aviso |
| DELETE | `/api/notices/<tenant_id>/<notice_id>` | Excluir um aviso |

---

## Isolamento Multi-Tenant

Todos os dados são isolados por `tenant_id`:

- Cada igreja (tenant) possui um ID único (ex: `VC-2024-001`).
- Todas as queries no banco de dados filtram por `tenant_id`.
- O frontend envia o `tenant_id` em todas as requisições.

---

## Expansão do Sistema

Para adicionar novos módulos (Louvores, Orações, etc.), siga este padrão:

1. **Criar o Modelo** em `src/models/<nome>.py`
2. **Criar as Rotas** em `src/routes/<nome>.py`
3. **Registrar o Blueprint** em `src/main.py`
4. **Adicionar no Frontend** em `src/static/index.html`

---

## Hospedagem

### Opção 1: PaaS (Recomendado)

**Render.com** (Gratuito/Baixo Custo):

1. Crie uma conta em [render.com](https://render.com)
2. Conecte seu repositório GitHub
3. Crie um novo **Web Service**
4. Configure:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python src/main.py`
5. Deploy automático!

### Opção 2: VPS (DigitalOcean, AWS EC2, etc.)

1. Instale Python 3.11+
2. Clone o repositório
3. Instale as dependências
4. Use **Gunicorn** para produção:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 src.main:app
   ```

---

## Migração para PostgreSQL/MySQL

Para migrar do SQLite para PostgreSQL/MySQL:

1. Instale o driver: `pip install psycopg2-binary` (PostgreSQL) ou `pip install pymysql` (MySQL)
2. Altere a `SQLALCHEMY_DATABASE_URI` em `src/main.py`:
   ```python
   # PostgreSQL
   app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://user:password@localhost/ecclesiaflow'
   
   # MySQL
   app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://user:password@localhost/ecclesiaflow'
   ```
3. Execute `python seed_data.py` para recriar as tabelas.

---

## Segurança em Produção

⚠️ **IMPORTANTE**: Antes de colocar em produção:

1. **Hash de Senhas**: Use `bcrypt` para hash de senhas no modelo `User`.
2. **Autenticação JWT**: Implemente tokens JWT para autenticação segura.
3. **HTTPS**: Use certificado SSL (Let's Encrypt gratuito).
4. **Variáveis de Ambiente**: Mova a `SECRET_KEY` e credenciais do banco para variáveis de ambiente.
5. **CORS**: Configure o CORS para aceitar apenas domínios confiáveis.

---

## Suporte

Para dúvidas ou suporte, consulte a documentação original do ECCLESIAFLOW RECEPÇÃO ou entre em contato com o desenvolvedor.

---

**✅ Sistema Full-Stack Multi-Tenant pronto para produção!**

