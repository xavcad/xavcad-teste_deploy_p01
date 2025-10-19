#!/bin/bash

# Script de deploy para VPS
echo "Iniciando deploy..."

# Atualizar sistema
sudo apt update && sudo apt upgrade -y

# Instalar Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER

# Instalar Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/download/v2.20.0/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Clonar repositório (substitua pela sua URL)
# git clone https://github.com/seu-usuario/seu-repo.git
# cd seu-repo

# Configurar variáveis de ambiente
cp .env.production .env

# Executar aplicação
docker-compose up -d

echo "Deploy concluído! Aplicação rodando na porta 8000"