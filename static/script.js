document.addEventListener('DOMContentLoaded', function() {
    console.log("Script.js carregado");

    const userForm = document.getElementById('userForm');
    const userTable = document.getElementById('userTable');
    const saveBtn = document.getElementById('saveBtn');
    const cancelBtn = document.getElementById('cancelBtn');
    const errorMessage = document.getElementById('errorMessage');
    let editingUserId = null;

    // Carregar lista de usuários
    loadUsers();

    // Manipular envio do formulário
    userForm.addEventListener('submit', function(e) {
        e.preventDefault();

        const username = document.getElementById('username').value;
        const password = document.getElementById('password').value;
        const level = parseInt(document.getElementById('level').value);

        const data = {
            action: editingUserId ? 'update' : 'create',
            username: username,
            level: level
        };

        if (password) {
            data.password = password;
        }

        if (editingUserId) {
            data.id = editingUserId;
        }

        fetch('/api/users', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        })
        .then(response => response.json())
        .then(result => {
            if (result.success) {
                resetForm();
                loadUsers();
                errorMessage.style.display = 'none';
            } else {
                errorMessage.textContent = 'Erro ao salvar usuário';
                errorMessage.style.display = 'block';
            }
        })
        .catch(error => {
            console.error('Erro:', error);
            errorMessage.textContent = 'Erro ao conectar ao servidor';
            errorMessage.style.display = 'block';
        });
    });

    // Botão cancelar
    cancelBtn.addEventListener('click', resetForm);

    // Carregar lista de usuários
    function loadUsers() {
        console.log("Carregando lista de usuários");
        fetch('/api/users', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ action: 'list' })
        })
        .then(response => {
            console.log("Resposta recebida:", response.status);
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            return response.json();
        })
        .then(users => {
            console.log("Usuários recebidos:", users);
            userTable.innerHTML = '';
            users.forEach(user => {
                const row = userTable.insertRow();
                row.insertCell(0).textContent = user[0]; // ID
                row.insertCell(1).textContent = user[1]; // Username
                row.insertCell(2).textContent = getLevelName(user[2]); // Level

                const actionsCell = row.insertCell(3);
                const editBtn = document.createElement('button');
                editBtn.textContent = 'Editar';
                editBtn.className = 'edit-btn';
                editBtn.onclick = () => editUser(user);

                const deleteBtn = document.createElement('button');
                deleteBtn.textContent = 'Excluir';
                deleteBtn.className = 'delete-btn';
                deleteBtn.onclick = () => deleteUser(user[0]);

                actionsCell.appendChild(editBtn);
                actionsCell.appendChild(deleteBtn);
            });
        })
        .catch(error => {
            console.error('Erro:', error);
            errorMessage.textContent = 'Erro ao carregar usuários';
            errorMessage.style.display = 'block';
        });
    }

    // Editar usuário
    function editUser(user) {
        console.log("Editando usuário:", user);
        editingUserId = user[0];
        document.getElementById('username').value = user[1];
        document.getElementById('password').value = '';
        document.getElementById('level').value = user[2];
        saveBtn.textContent = 'Atualizar';
    }

    // Excluir usuário
    function deleteUser(userId) {
        console.log("Excluindo usuário:", userId);
        if (confirm('Tem certeza que deseja excluir este usuário?')) {
            fetch('/api/users', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    action: 'delete',
                    id: userId
                })
            })
            .then(response => response.json())
            .then(result => {
                if (result.success) {
                    loadUsers();
                    errorMessage.style.display = 'none';
                } else {
                    errorMessage.textContent = 'Erro ao excluir usuário';
                    errorMessage.style.display = 'block';
                }
            })
            .catch(error => {
                console.error('Erro:', error);
                errorMessage.textContent = 'Erro ao conectar ao servidor';
                errorMessage.style.display = 'block';
            });
        }
    }

    // Resetar formulário
    function resetForm() {
        console.log("Resetando formulário");
        editingUserId = null;
        userForm.reset();
        saveBtn.textContent = 'Salvar';
    }

    // Obter nome do nível
    function getLevelName(level) {
        const levels = {
            1: 'Usuário Básico',
            2: 'Usuário Avançado',
            3: 'Administrador'
        };
        return levels[level] || 'Desconhecido';
    }
});
