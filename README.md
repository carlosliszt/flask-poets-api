# Flask Backend - API de Poesias

Backend completo em Flask/Python seguindo o padrão **MVCS (Model-View-Controller-Service)** para o sistema de gerenciamento de poetas, livros e poemas.

## 🏗️ Arquitetura MVCS

O projeto segue a arquitetura em camadas:

```
┌─────────────────────────────────────────┐
│         ROUTES (Router Layer)           │  ← Definição de rotas HTTP
├─────────────────────────────────────────┤
│           MIDDLEWARES                   │  ← Autenticação JWT
├─────────────────────────────────────────┤
│      CONTROLLERS (View Layer)           │  ← Processamento de requisições HTTP
├─────────────────────────────────────────┤
│       SERVICES (Business Logic)         │  ← Lógica de negócio
├─────────────────────────────────────────┤
│         DAO (Data Access)               │  ← Acesso ao banco de dados
├─────────────────────────────────────────┤
│         MODELS (Entities)               │  ← Entidades/Modelos de dados
├─────────────────────────────────────────┤
│         DATABASE (MySQL)                │  ← Banco de dados
└─────────────────────────────────────────┘
```

## 📁 Estrutura do Projeto

```
flask_backend/
├── app.py                      # Aplicação principal Flask
├── config.py                   # Configurações
├── database.py                 # Conexão com banco de dados
├── middlewares.py              # Middlewares (autenticação JWT)
├── requirements.txt            # Dependências Python
├── .env                        # Variáveis de ambiente
├── models/                     # MODELS - Entidades de domínio
│   ├── __init__.py
│   ├── user.py                # Modelo de Usuário
│   ├── poet.py                # Modelo de Poeta
│   ├── book.py                # Modelo de Livro
│   └── poem.py                # Modelo de Poema
├── dao/                        # DAO - Data Access Objects
│   ├── __init__.py
│   ├── user_dao.py            # Acesso a dados de Usuários
│   ├── poet_dao.py            # Acesso a dados de Poetas
│   ├── book_dao.py            # Acesso a dados de Livros
│   └── poem_dao.py            # Acesso a dados de Poemas
├── services/                   # SERVICES - Lógica de Negócio
│   ├── __init__.py
│   ├── auth_service.py        # Serviço de Autenticação
│   ├── user_service.py        # Serviço de Usuários
│   ├── poet_service.py        # Serviço de Poetas
│   ├── book_service.py        # Serviço de Livros
│   └── poem_service.py        # Serviço de Poemas
├── controllers/                # CONTROLLERS - Processamento HTTP
│   ├── __init__.py
│   ├── auth_controller.py     # Controlador de Autenticação
│   ├── user_controller.py     # Controlador de Usuários
│   ├── poet_controller.py     # Controlador de Poetas
│   ├── book_controller.py     # Controlador de Livros
│   └── poem_controller.py     # Controlador de Poemas
└── routes/                     # ROUTES - Roteamento
    ├── __init__.py
    ├── auth_routes.py         # Rotas de Autenticação
    ├── user_routes.py         # Rotas de Usuários
    ├── poet_routes.py         # Rotas de Poetas
    ├── book_routes.py         # Rotas de Livros
    └── poem_routes.py         # Rotas de Poemas
```

## 🔄 Fluxo de uma Requisição

```
1. Cliente HTTP
   ↓
2. ROUTE (Define rota e método HTTP)
   ↓
3. MIDDLEWARE (Verifica autenticação se necessário)
   ↓
4. CONTROLLER (Processa requisição HTTP, valida entrada)
   ↓
5. SERVICE (Executa lógica de negócio, validações)
   ↓
6. DAO (Acessa banco de dados)
   ↓
7. MODEL (Converte dados em objetos/dicionários)
   ↓
8. Retorna resposta ao cliente
```

## 📋 Requisitos

- Python 3.8+
- MySQL 5.7+
- pip (gerenciador de pacotes Python)

## 🚀 Instalação

1. **Navegue até o diretório do backend Flask:**
```bash
cd flask_backend
```

2. **Crie um ambiente virtual (recomendado):**
```bash
python -m venv venv
```

3. **Ative o ambiente virtual:**

Windows:
```bash
venv\Scripts\activate
```

Linux/Mac:
```bash
source venv/bin/activate
```

4. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

5. **Configure o banco de dados:**
- Crie o banco de dados MySQL executando o script `docs/schema.sql`
- Configure as variáveis de ambiente no arquivo `.env`

6. **Execute a aplicação:**
```bash
python app.py
```

O servidor estará rodando em `http://localhost:5000`

## 🔗 Endpoints da API

### Autenticação
- `POST /api/auth/register` - Registrar novo usuário
- `POST /api/auth/login` - Login de usuário
- `GET /api/auth/me` - Obter usuário atual

### Usuários
- `GET /api/users` - Listar todos os usuários (autenticado)
- `GET /api/users/:id` - Obter usuário por ID (autenticado)
- `PUT /api/users/:id` - Atualizar usuário (autenticado)
- `DELETE /api/users/:id` - Deletar usuário (autenticado)

### Poetas
- `GET /api/poets` - Listar todos os poetas
- `GET /api/poets/:id` - Obter poeta por ID
- `GET /api/poets/:id/books` - Obter poeta com seus livros
- `POST /api/poets` - Criar novo poeta (autenticado)
- `PUT /api/poets/:id` - Atualizar poeta (autenticado)
- `DELETE /api/poets/:id` - Deletar poeta (autenticado)

### Livros
- `GET /api/books` - Listar todos os livros
- `GET /api/books/:id` - Obter livro por ID
- `GET /api/books/:id/poems` - Obter livro com seus poemas
- `POST /api/books` - Criar novo livro (autenticado)
- `PUT /api/books/:id` - Atualizar livro (autenticado)
- `DELETE /api/books/:id` - Deletar livro (autenticado)

### Poemas
- `GET /api/poems` - Listar todos os poemas
- `GET /api/poems/:id` - Obter poema por ID
- `POST /api/poems` - Criar novo poema (autenticado)
- `PUT /api/poems/:id` - Atualizar poema (autenticado)
- `DELETE /api/poems/:id` - Deletar poema (autenticado)

## 🔐 Autenticação

A API usa JWT (JSON Web Tokens) para autenticação. Para acessar rotas protegidas:

1. Faça login ou registre-se para obter um token
2. Inclua o token no header das requisições:
```
Authorization: Bearer <seu-token>
```

## 📝 Formato das Respostas

Todas as respostas seguem o formato:

**Sucesso:**
```json
{
  "success": true,
  "data": { ... },
  "message": "Mensagem de sucesso"
}
```

**Erro:**
```json
{
  "success": false,
  "message": "Mensagem de erro"
}
```

## 🛠️ Tecnologias Utilizadas

- **Flask** - Framework web
- **PyMySQL** - Driver MySQL para Python
- **PyJWT** - JSON Web Tokens
- **bcrypt** - Hashing de senhas
- **Flask-CORS** - Cross-Origin Resource Sharing
- **python-dotenv** - Gerenciamento de variáveis de ambiente

## 📄 Licença

Este projeto foi criado para fins educacionais.
