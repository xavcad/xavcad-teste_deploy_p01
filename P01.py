from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import sqlite3
from urllib.parse import parse_qs, urlparse
import os
import logging
from dotenv import load_dotenv
from database import init_db, verify_password, get_user, create_user, update_user, delete_user, list_users

# Carregar variáveis de ambiente
env = os.getenv('ENV', 'development')
load_dotenv(f'.env.{env}')

# Configurar logging
logging.basicConfig(
    level=getattr(logging, os.getenv('LOG_LEVEL', 'DEBUG')),
    filename=os.getenv('LOG_FILE', 'app.log'),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Configurações do servidor
SERVER_HOST = os.getenv('SERVER_HOST', 'localhost')
SERVER_PORT = int(os.getenv('SERVER_PORT', '8000'))
DB_NAME = os.getenv('DB_NAME', 'users.db')
SECRET_KEY = os.getenv('SECRET_KEY', 'your_secret_key_here')
SESSION_TIMEOUT = int(os.getenv('SESSION_TIMEOUT', '3600'))

# Configurações de CORS
ALLOWED_ORIGINS = os.getenv('ALLOWED_ORIGINS', 'http://localhost:8000,http://127.0.0.1:8000').split(',')

class MCPHandler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.add_cors_headers()
        self.add_security_headers()
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        self.add_cors_headers()
        self.add_security_headers()

        # Mapeamento de extensões para tipos MIME
        mime_types = {
            '.html': 'text/html',
            '.js': 'application/javascript',
            '.css': 'text/css'
        }

        # Extrair a extensão do arquivo
        _, ext = os.path.splitext(self.path)

        # Verificar se é um arquivo estático
        if ext in mime_types:
            try:
                # Determinar o caminho do arquivo
                if self.path.startswith('/static/'):
                    file_path = os.path.join('static', self.path[8:])
                else:
                    file_path = self.path.lstrip('/')

                if not os.path.exists(file_path):
                    self.send_error(404)
                    return

                with open(file_path, 'rb') as file:
                    self.send_response(200)
                    self.send_header('Content-type', mime_types[ext])
                    self.end_headers()
                    self.wfile.write(file.read())
            except Exception as e:
                logger.error(f"Erro ao servir arquivo: {str(e)}")
                self.send_error(500)
        else:
            # Rotas da aplicação
            if self.path == '/':
                self.serve_file('login.html')
            elif self.path == '/register':
                self.serve_file('register.html')
            elif self.path == '/index':
                self.serve_file('index.html')
            else:
                self.send_error(404)

    def do_POST(self):
        self.add_cors_headers()
        self.add_security_headers()

        if self.path == '/login':
            self.handle_login()
        elif self.path == '/api/users':
            self.handle_users_api()
        else:
            self.send_error(404)

    def serve_file(self, filename):
        try:
            if not os.path.exists(filename):
                self.send_error(404)
                return

            with open(filename, 'rb') as file:
                self.send_response(200)
                self.send_header('Content-type', 'text/html')
                self.end_headers()
                self.wfile.write(file.read())
        except Exception as e:
            logger.error(f"Erro ao servir arquivo: {str(e)}")
            self.send_error(500)

    def handle_login(self):
        try:
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = parse_qs(post_data.decode('utf-8'))

            username = data.get('username', [''])[0]
            password = data.get('password', [''])[0]

            user = get_user(username)
            if user and verify_password(password, user[2]):
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                response = {'success': True, 'level': user[3]}
                self.wfile.write(json.dumps(response).encode())
            else:
                self.send_response(401)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                response = {'success': False, 'message': 'Usuário ou senha inválidos'}
                self.wfile.write(json.dumps(response).encode())
        except Exception as e:
            logger.error(f"Erro no processo de login: {str(e)}")
            self.send_error(500)

    def handle_users_api(self):
        try:
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))

            action = data.get('action')

            if action == 'list':
                users = list_users()
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(users).encode())
            elif action == 'create':
                if not all(k in data for k in ['username', 'password', 'level']):
                    self.send_error(400, "Campos obrigatórios faltando")
                    return
                success = create_user(data['username'], data['password'], data['level'])
                self.send_response(200 if success else 400)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                response = {'success': success}
                self.wfile.write(json.dumps(response).encode())
            elif action == 'update':
                success = update_user(data['id'], data['username'], data.get('password'), data['level'])
                self.send_response(200 if success else 400)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                response = {'success': success}
                self.wfile.write(json.dumps(response).encode())
            elif action == 'delete':
                success = delete_user(data['id'])
                self.send_response(200 if success else 400)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                response = {'success': success}
                self.wfile.write(json.dumps(response).encode())
            else:
                self.send_error(400)
        except Exception as e:
            logger.error(f"Erro na API de usuários: {str(e)}")
            self.send_error(500)

    def add_cors_headers(self):
        origin = self.headers.get('Origin')
        if origin in ALLOWED_ORIGINS:
            self.send_header('Access-Control-Allow-Origin', origin)
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.send_header('Access-Control-Max-Age', '86400')

    def add_security_headers(self):
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('X-Frame-Options', 'DENY')
        self.send_header('X-XSS-Protection', '1; mode=block')
        self.send_header('Content-Security-Policy', "default-src 'self'")

def run_server():
    # Inicializa o banco de dados
    init_db()

    # Configuração do servidor
    server_address = (SERVER_HOST, SERVER_PORT)
    httpd = HTTPServer(server_address, MCPHandler)

    print(f"Servidor MCP rodando em http://{SERVER_HOST}:{SERVER_PORT}")
    print("Pressione Ctrl+C para encerrar o servidor")

    # Inicia o servidor
    httpd.serve_forever()

if __name__ == '__main__':
    run_server()
