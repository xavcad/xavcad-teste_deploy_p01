# Deploy no Render (100% Gratuito)

## Passos:

### 1. Preparar o projeto
- Certifique-se que tem os arquivos: `app_flask.py`, `requirements_prod.txt`, `.env.production`

### 2. Subir para GitHub
```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/seu-usuario/seu-repo.git
git push -u origin main
```

### 3. No Render.com
1. Criar conta gratuita
2. Conectar GitHub
3. Escolher "Web Service"
4. Selecionar seu repositório

### 4. Configurações no Render:
- **Build Command**: `pip install -r requirements_prod.txt`
- **Start Command**: `gunicorn app_flask:app --bind 0.0.0.0:$PORT`
- **Environment**: Python 3

### 5. Variáveis de Ambiente:
```
ENV=production
SECRET_KEY=sua_chave_secreta_aqui_32_chars
DB_NAME=users.db
LOG_LEVEL=INFO
ALLOWED_ORIGINS=https://seu-app.onrender.com
```

### 6. Deploy automático!
- Render faz deploy automaticamente
- Seu app ficará em: https://seu-app.onrender.com