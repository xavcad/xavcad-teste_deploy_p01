# Deploy Local

## Passos para executar localmente:

1. Instalar dependências:
```bash
pip install -r requirements.txt
```

2. Configurar variáveis de ambiente:
```bash
# Criar arquivo .env
SERVER_HOST=localhost
SERVER_PORT=8000
DB_NAME=users.db
SECRET_KEY=sua_chave_secreta_aqui
LOG_LEVEL=INFO
LOG_FILE=app.log
ALLOWED_ORIGINS=http://localhost:8000,http://127.0.0.1:8000
```

3. Executar a aplicação:
```bash
python P01.py
```

4. Acessar: http://localhost:8000
   - Usuário padrão: admin
   - Senha padrão: admin123