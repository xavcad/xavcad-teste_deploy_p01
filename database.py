import sqlite3
from passlib.hash import pbkdf2_sha256

def init_db():
    """Inicializa o banco de dados e cria a tabela de usuários."""
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    # Criar tabela de usuários
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        level INTEGER NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')

    # Criar usuário admin padrão se não existir
    cursor.execute("SELECT * FROM users WHERE username = 'admin'")
    if not cursor.fetchone():
        hashed_password = pbkdf2_sha256.hash("admin123")
        cursor.execute("INSERT INTO users (username, password, level) VALUES (?, ?, ?)",
                      ('admin', hashed_password, 3))

    conn.commit()
    conn.close()

def verify_password(password, hashed):
    """Verifica se a senha corresponde ao hash armazenado."""
    return pbkdf2_sha256.verify(password, hashed)

def get_user(username):
    """Obtém um usuário pelo nome de usuário."""
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()
    conn.close()
    return user

def create_user(username, password, level):
    """
    Cria um novo usuário.

    Args:
        username (str): Nome de usuário
        password (str): Senha do usuário
        level (int): Nível de acesso (1-3)
    """
    if not isinstance(level, int) or level not in [1, 2, 3]:
        return False

    try:
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        hashed_password = pbkdf2_sha256.hash(password)
        cursor.execute("INSERT INTO users (username, password, level) VALUES (?, ?, ?)",
                      (username, hashed_password, level))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def update_user(user_id, username, password, level):
    """
    Atualiza um usuário existente.

    Args:
        user_id (int): ID do usuário
        username (str): Novo nome de usuário
        password (str): Nova senha (opcional)
        level (int): Novo nível de acesso
    """
    try:
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        if password:
            hashed_password = pbkdf2_sha256.hash(password)
            cursor.execute("UPDATE users SET username = ?, password = ?, level = ? WHERE id = ?",
                          (username, hashed_password, level, user_id))
        else:
            cursor.execute("UPDATE users SET username = ?, level = ? WHERE id = ?",
                          (username, level, user_id))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def delete_user(user_id):
    """Exclui um usuário pelo ID."""
    try:
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
        conn.commit()
        return True
    finally:
        conn.close()

def list_users():
    """Lista todos os usuários (exceto senhas)."""
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, level FROM users")
    users = cursor.fetchall()
    conn.close()
    return users
