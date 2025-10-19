# Resumo do Projeto

## Visão Geral
Este é um projeto de sistema de autenticação e gerenciamento de usuários desenvolvido em Python, utilizando um servidor HTTP personalizado e banco de dados SQLite.

## Componentes Principais

### Backend
- **P01.py**: Servidor HTTP principal que gerencia todas as requisições
  - Implementa sistema de login
  - API para gerenciamento de usuários (CRUD)
  - Serviço de arquivos estáticos
  - Configurações de segurança e CORS

### Banco de Dados
- **database.py**: Módulo de gerenciamento do banco de dados
  - Tabela de usuários com campos: id, username, password, level, created_at
  - Funções para CRUD de usuários
  - Sistema de hash de senhas usando pbkdf2_sha256
  - Usuário admin padrão criado automaticamente

### Frontend
- **login.html**: Página de login
- **register.html**: Página de registro
- **index.html**: Página inicial
- **static/**: Diretório para arquivos estáticos (CSS, JS, etc.)

## Funcionalidades
1. Sistema de autenticação
   - Login de usuários
   - Níveis de acesso
   - Senhas criptografadas

2. Gerenciamento de Usuários
   - Criação de novos usuários
   - Atualização de dados
   - Exclusão de usuários
   - Listagem de usuários

3. Segurança
   - Hash de senhas
   - Headers de segurança
   - Configurações de CORS
   - Logging de operações

## Tecnologias Utilizadas
- Python
- SQLite
- HTML
- HTTP Server
- Passlib (para hash de senhas)

## Configuração
- Arquivo `.env` para configurações
- Porta padrão: 8000
- Host padrão: localhost
- Banco de dados: users.db 