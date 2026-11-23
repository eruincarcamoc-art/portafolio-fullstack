# Desplegar Aprende Código en AWS (opción más barata)

Una sola máquina (EC2 t4g.small, por defecto Spot) con todo en Docker: Caddy (HTTPS automático), API, runner, PostgreSQL y copias
diarias a S3.

## Costo esperado (us-east-1)
| Concepto | USD/mes |
|---|---|
| EC2 t4g.small Spot (el precio varía; on-demand sería ~12,3) | ~3,6 |
| IPv4 pública (Elastic IP) | ~3,65 |
| Discos EBS gp3: 10 GB sistema + 10 GB datos | ~1,6 |
| S3 (copias, 14 días) | céntimos |
| **Total** | **~8,9** (con on-demand: ~18) |

## Lo que necesitas
- Cuenta de AWS y un usuario con permisos para EC2, S3 e IAM; [AWS CLI](https://aws.amazon.com/cli/) con `aws configure`.
- [Terraform](https://developer.hashicorp.com/terraform/install) 1.5 o superior.
- Un dominio (o subdominio) cuyo DNS puedas editar.
- El código de la app en un repositorio git que la instancia pueda clonar (si es privado, usa una URL con token o
  una deploy key; lo más simple es un repo público).
- Tu IP pública (busca "cuál es mi IP") para permitir SSH solo a ti.
- Opcional: un par de claves EC2 (consola AWS > EC2 > Pares de claves) para entrar por SSH.

## 1. Crear la infraestructura
```bash
cd cloud/deploy/terraform
terraform init
terraform plan  -var dominio=aprende.midominio.com -var ssh_cidr=203.0.113.7/32 \
                -var repo_url=https://github.com/TU_USUARIO/aprende-codigo.git -var key_name=mi-clave
terraform apply -var dominio=aprende.midominio.com -var ssh_cidr=203.0.113.7/32 \
                -var repo_url=https://github.com/TU_USUARIO/aprende-codigo.git -var key_name=mi-clave
```
Otras variables: `root_disk_gb`, `data_disk_gb`, `region` (por defecto `us-east-1`), `email_acme`, `repo_branch`, `instance_type`, `disk_gb`.
Para no repetirlas, ponlas en un archivo `terraform.tfvars` (no lo subas a git).

Al terminar muestra `ip_publica` y `bucket_copias`. Las claves de la base de datos y de firma de tokens se generan
solas y quedan en `/opt/aprende/cloud/deploy/.env` dentro del servidor.

## 2. DNS
En tu proveedor de DNS crea un registro **A**: `aprende.midominio.com` -> la `ip_publica`. Hazlo ANTES o justo
después del apply; Caddy obtiene el certificado de Let's Encrypt cuando el DNS ya apunta a la IP (tarda 1-5 min).

La primera construcción de imágenes tarda 10-20 minutos. Para seguirla: `ssh -i mi-clave.pem ubuntu@IP` y
`tail -f /var/log/user-data.log`. Cuando acabe, abre `https://aprende.midominio.com`.

## 3. Crear el primer administrador
```bash
ssh -i mi-clave.pem ubuntu@IP
cd /opt/aprende/cloud/deploy
sudo docker compose exec api python -m app.admin --help      # ver subcomandos disponibles
sudo docker compose exec api python -m app.admin create correo@ejemplo.com --name "Tu nombre" --admin
```
Otros subcomandos: `reset`, `list`, `progress`, `delete`. Para cerrar el registro público, pon
`REGISTRATION_OPEN=0` en `.env` y ejecuta `sudo docker compose up -d`.

## Instancia Spot: qué pasa en una interrupción
Spot usa capacidad sobrante de AWS a mucho menor precio. Si AWS la necesita, la instancia se **detiene** (no se
borra): la app se cae unos minutos y vuelve sola al arrancar la máquina (Docker y los contenedores arrancan solos).
No se pierden datos: el disco EBS y la Elastic IP se conservan. El precio spot varía según la demanda. Para usar
on-demand (sin interrupciones, ~18 USD/mes) aplica con `-var use_spot=false` (recrea la instancia: restaura
una copia después, ver sección 4, o haz el cambio antes de tener datos).

## Disco de datos separado
La base de datos vive en un disco EBS aparte de 10 GB (cifrado, montado en `/data`), protegido con
`prevent_destroy`. Sobrevive a recrear la instancia (cambiar `use_spot` o `instance_type`): la nueva máquina lo
monta sin formatearlo, así que no se pierden datos. `terraform destroy` fallará a propósito en este disco. Para
borrarlo a conscientemente: quita el bloque `lifecycle { prevent_destroy = true }` del recurso `aws_ebs_volume.datos`
en `terraform/main.tf` y vuelve a ejecutar `terraform destroy`.

## 4. Copias de seguridad y restaurar
Cada día a las 03:00 UTC se sube `aprende-AAAAMMDD-HHMMSS.sql.gz` al bucket; S3 borra solas las de más de 14 días.
Comprobar: `sudo docker compose logs backup`. Listar: `aws s3 ls s3://BUCKET/` (desde tu PC con tus credenciales).

Restaurar (en el servidor):
```bash
cd /opt/aprende/cloud/deploy
sudo docker compose run --rm --entrypoint sh backup -c \
  'apk add --no-cache aws-cli >/dev/null; aws s3 cp s3://BUCKET/ARCHIVO.sql.gz /tmp/c.sql.gz'   # o descárgala a mano
sudo docker compose stop api runner
# Con la copia ya en /tmp/c.sql.gz del servidor:
sudo docker compose exec -T postgres psql -U aprende -d postgres -c "DROP DATABASE aprende;" -c "CREATE DATABASE aprende;"
gunzip -c /tmp/c.sql.gz | sudo docker compose exec -T postgres psql -U aprende -d aprende
sudo docker compose start api runner
```
Más simple: descarga el archivo desde tu PC con `aws s3 cp`, súbelo con `scp` a `/tmp/c.sql.gz` y usa las tres
últimas líneas. El servidor solo puede escribir en el bucket (rol mínimo), por eso la lectura se hace desde tu PC.

## 5. Actualizar la app
```bash
ssh -i mi-clave.pem ubuntu@IP
cd /opt/aprende && sudo git pull
cd cloud/deploy && sudo docker compose up -d --build
```
Las migraciones de la base de datos las aplica la API al arrancar (revisa `docker compose logs api`).

## 6. Agrandar a t4g.medium (4 GB, ~24,6 USD/mes la instancia)
Si ves lentitud o errores de memoria: cambia `instance_type` y aplica.
```bash
terraform apply -var instance_type=t4g.medium ...(mismas variables)
```
La instancia se detiene y arranca de nuevo (1-2 min sin servicio); datos e IP se conservan. Después puedes subir
`RUNNER_WORKERS=3` y `RUNNER_MEM=2g` en `.env` y `sudo docker compose up -d`.

## 7. Apagar todo
```bash
terraform destroy   # mismas variables
```
Antes quita `prevent_destroy` del disco de datos (ver arriba). Borra instancia, discos, IP y bucket (el bucket debe estar vacío o fallará: vacíalo antes con
`aws s3 rm s3://BUCKET/ --recursive`). Haz antes una copia final si quieres conservar los datos. Borra también el
registro DNS.

## Problemas típicos
- **No hay HTTPS**: el DNS aún no apunta a la IP, o los puertos 80/443 no llegan. `sudo docker compose logs caddy`.
- **El runner no ejecuta código**: nsjail necesita `SYS_ADMIN` y `seccomp=unconfined` (ya puestos en el compose).
- **Sin memoria**: vuelve a la sección 6.
- **SSH no entra**: tu IP cambió; actualiza `ssh_cidr` y `terraform apply`.
