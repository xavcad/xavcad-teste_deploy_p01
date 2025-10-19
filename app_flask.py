from flask import Flask, request, jsonify, send_from_directory, render_template_string
import os
import logging
from dotenv import load_dotenv
from database import init_db, verify_password, get_user, create_user, update_user, delete_user, list_users
from flask_cors import CORS

# Carregar variáveis de ambiente
env = os.getenv('ENV', 'production')
load_dotenv(f'.env.{env}')

app = Flask(__name__)
CORS(app, origins=os.getenv('ALLOWED_ORIGINS', '*').split(','))

# Configurações
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your_secret_key_here')

# Configurar logging
logging.basicConfig(
    level=getattr(logging, os.getenv('LOG_LEVEL', 'INFO')),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.route('/')
def login_page():
    return send_from_directory('.', 'login.html')

@app.route('/register')
def register_page():
    return send_from_directory('.', 'register.html')

@app.route('/index')
def index_page():
    return send_from_directory('.', 'index.html')

@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory('static', filename)

@app.route('/login', methods=['POST'])
def login():
    try:
        # Suportar tanto JSON quanto form data
        if request.is_json:
            data = request.get_json()
        else:
            data = request.form
            
        username = data.get('username')
        password = data.get('password')

        user = get_user(username)
        if user and verify_password(password, user[2]):
            return jsonify({'success': True, 'level': user[3]})
        else:
            return jsonify({'success': False, 'message': 'Usuário ou senha inválidos'}), 401
    except Exception as e:
        logger.error(f"Erro no login: {str(e)}")
        return jsonify({'success': False, 'message': 'Erro interno'}), 500

@app.route('/api/users', methods=['POST'])
def users_api():
    try:
        data = request.get_json()
        action = data.get('action')

        if action == 'list':
            users = list_users()
            return jsonify(users)
        elif action == 'create':
            success = create_user(data['username'], data['password'], data['level'])
            return jsonify({'success': success})
        elif action == 'update':
            success = update_user(data['id'], data['username'], data.get('password'), data['level'])
            return jsonify({'success': success})
        elif action == 'delete':
            success = delete_user(data['id'])
            return jsonify({'success': success})
        else:
            return jsonify({'success': False, 'message': 'Ação inválida'}), 400
    except Exception as e:
        logger.error(f"Erro na API: {str(e)}")
        return jsonify({'success': False, 'message': 'Erro interno'}), 500

if __name__ == '__main__':
    init_db()
    port = int(os.getenv('PORT', 8000))
    app.run(host='0.0.0.0', port=port, debug=False)