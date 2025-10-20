# Manual de Uso do ECCLESIAFLOW RECEPÇÃO - Versão Full-Stack

Este manual detalha o uso dos principais módulos do sistema ECCLESIAFLOW RECEPÇÃO na versão **Full-Stack (Flask + SQLite)**.

## 1. Acesso e Login

O sistema agora utiliza autenticação real via API.

1.  **Selecione a Igreja** no dropdown.
2.  Insira seu **Usuário** e **Senha**.
3.  Clique em **Entrar**.

### Credenciais de Demonstração

| Igreja | Usuário | Senha | Perfil |
| :--- | :--- | :--- | :--- |
| Igreja Matriz Alpha | `portaria1` | `123` | Portaria |
| Igreja Matriz Alpha | `dirigente1` | `123` | Dirigente |
| Igreja Matriz Alpha | `midia1` | `123` | Mídia |
| Igreja Matriz Alpha | `intercessao1` | `123` | Intercessão |
| Congregação Beta | `portaria2` | `123` | Portaria |
| Congregação Beta | `dirigente2` | `123` | Dirigente |

## 2. Módulos e Dashboards

### 2.1. 📢 Avisos (CRUD)

*   **Funcionalidade**: Criação, edição e exclusão de avisos para a igreja.
*   **Fixar Aviso**: Use a checkbox "Fixar este aviso" para destacá-lo (borda amarela).
*   **Uso**: Qualquer usuário logado pode criar/gerenciar avisos.

### 2.2. 👥 Visitantes (CRUD)

*   **Funcionalidade**: Cadastro de visitantes com nome, telefone e tags.
*   **Integração WhatsApp**: O botão "💬 WhatsApp" abre o WhatsApp Web com uma mensagem automática para o visitante.
*   **Uso**: Principalmente pelo perfil **Portaria**.

### 2.3. 🎵 Louvores (Solicitação e Aprovação)

*   **Funcionalidade**: Fluxo de solicitação, aprovação e visualização de louvores.
*   **Solicitação**: Preencha os detalhes (Tom, BPM, Duração) e salve. O louvor entra como **Pendente**.
*   **Aprovação (Dirigente)**: O perfil **Dirigente** pode usar os botões "✅ Aprovar" ou "❌ Rejeitar" na lista de louvores pendentes.
*   **Visualização (Mídia)**: O perfil **Mídia** visualiza apenas os louvores **Aprovados** com todos os detalhes técnicos.

### 2.4. 🙏 Oração (Pedidos e Acompanhamento)

*   **Funcionalidade**: Envio e gestão de pedidos de oração.
*   **Privacidade**: Escolha entre "Restrito" (apenas intercessão) e "Compartilhável".
*   **Acompanhamento (Intercessão)**: O perfil **Intercessão** pode usar o botão "✅ Marcar como Orado" para acompanhar os pedidos.

### 2.5. ⚙️ Configurações

*   **Contatos (CRUD)**: Gerencie a lista de contatos por categoria (Dirigente, Mídia, Intercessão).
*   **Mensagens Automáticas (CRUD)**: Edite o template e as tags das mensagens automáticas (ex: `post_service`, `follow_up_1`). Use `[NOME]` para personalização.
*   **Uso**: Principalmente pelo perfil **Dirigente**.

