#!/bin/bash
# Se ejecuta una vez al crear la instancia (cloud-init). Registro: /var/log/user-data.log
exec > /var/log/user-data.log 2>&1
set -euxo pipefail

# Swap de 2 GB
if ! swapon --show | grep -q /swapfile; then
  fallocate -l 2G /swapfile
  chmod 600 /swapfile
  mkswap /swapfile
  swapon /swapfile
  echo '/swapfile none swap sw 0 0' >> /etc/fstab
fi

# Docker (repositorio oficial)
export DEBIAN_FRONTEND=noninteractive
apt-get update
apt-get install -y ca-certificates curl git
install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo $VERSION_CODENAME) stable" > /etc/apt/sources.list.d/docker.list
apt-get update
apt-get install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin
systemctl enable --now docker

# App
# Disco de datos: esperar, formatear SOLO si no tiene sistema de archivos, montar por UUID en /data
DEV="/dev/disk/by-id/nvme-Amazon_Elastic_Block_Store_$(echo ${volume_id} | tr -d -)"
for i in $(seq 1 60); do [ -e "$DEV" ] && break; sleep 5; done
[ -e "$DEV" ]
if ! blkid "$DEV" >/dev/null 2>&1; then mkfs.ext4 -L datos "$DEV"; fi
mkdir -p /data
UUID=$(blkid -s UUID -o value "$DEV")
grep -q "$UUID" /etc/fstab || echo "UUID=$UUID /data ext4 defaults,nofail 0 2" >> /etc/fstab
mountpoint -q /data || mount /data
mkdir -p /data/postgres

# Idempotente: si ya existe /opt/aprende no se repite nada.
if [ -d /opt/aprende ]; then exit 0; fi
git clone --branch "${repo_branch}" "${repo_url}" /opt/aprende
cd /opt/aprende/cloud/deploy
cat > .env <<ENVEOF
DOMINIO=${dominio}
EMAIL_ACME=${email_acme}
POSTGRES_PASSWORD=${postgres_password}
SECRET_KEY=${jwt_secret}
REGISTRATION_OPEN=1
PGDATA_DIR=/data/postgres
RUNNER_WORKERS=2
RUNNER_MEM=1g
BACKUP_BUCKET=${bucket}
AWS_REGION=${region}
ENVEOF
chmod 600 .env
docker compose up -d --build
