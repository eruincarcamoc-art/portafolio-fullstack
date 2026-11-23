terraform {
  required_version = ">= 1.5"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
    random = {
      source  = "hashicorp/random"
      version = "~> 3.6"
    }
  }
}

provider "aws" {
  region = var.region
}

data "aws_ami" "ubuntu" {
  most_recent = true
  owners      = ["099720109477"] # Canonical
  filter {
    name   = "name"
    values = ["ubuntu/images/hvm-ssd-gp3/ubuntu-noble-24.04-arm64-server-*"]
  }
}

data "aws_availability_zones" "disponibles" {
  state = "available"
}

data "aws_vpc" "default" {
  default = true
}

resource "random_id" "sufijo" {
  byte_length = 4
}

resource "random_password" "postgres" {
  length  = 32
  special = false
}

resource "random_password" "jwt" {
  length  = 48
  special = false
}

# ---------- S3 de copias ----------
resource "aws_s3_bucket" "backups" {
  bucket = "aprende-backups-${random_id.sufijo.hex}"
}

resource "aws_s3_bucket_public_access_block" "backups" {
  bucket                  = aws_s3_bucket.backups.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_server_side_encryption_configuration" "backups" {
  bucket = aws_s3_bucket.backups.id
  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

resource "aws_s3_bucket_lifecycle_configuration" "backups" {
  bucket = aws_s3_bucket.backups.id
  rule {
    id     = "borrar-a-14-dias"
    status = "Enabled"
    filter {}
    expiration {
      days = 14
    }
    abort_incomplete_multipart_upload {
      days_after_initiation = 1
    }
  }
}

# ---------- IAM mínimo ----------
data "aws_iam_policy_document" "assume" {
  statement {
    actions = ["sts:AssumeRole"]
    principals {
      type        = "Service"
      identifiers = ["ec2.amazonaws.com"]
    }
  }
}

data "aws_iam_policy_document" "backup" {
  statement {
    actions   = ["s3:PutObject"]
    resources = ["${aws_s3_bucket.backups.arn}/*"]
  }
  statement {
    actions   = ["s3:ListBucket"]
    resources = [aws_s3_bucket.backups.arn]
  }
}

resource "aws_iam_role" "app" {
  name               = "aprende-app-${random_id.sufijo.hex}"
  assume_role_policy = data.aws_iam_policy_document.assume.json
}

resource "aws_iam_role_policy" "backup" {
  name   = "backup-s3"
  role   = aws_iam_role.app.id
  policy = data.aws_iam_policy_document.backup.json
}

resource "aws_iam_instance_profile" "app" {
  name = "aprende-app-${random_id.sufijo.hex}"
  role = aws_iam_role.app.name
}

# ---------- Red ----------
resource "aws_security_group" "app" {
  name_prefix = "aprende-"
  description = "HTTP/HTTPS publico, SSH solo desde ssh_cidr"
  vpc_id      = data.aws_vpc.default.id

  ingress {
    description = "HTTP"
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  ingress {
    description = "HTTPS"
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  ingress {
    description = "HTTP/3"
    from_port   = 443
    to_port     = 443
    protocol    = "udp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  ingress {
    description = "SSH"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = [var.ssh_cidr]
  }
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

# ---------- Disco de datos (sobrevive a recrear la instancia) ----------
locals {
  az = data.aws_availability_zones.disponibles.names[0]
}

resource "aws_ebs_volume" "datos" {
  availability_zone = local.az
  size              = var.data_disk_gb
  type              = "gp3"
  encrypted         = true
  tags              = { Name = "aprende-datos" }

  lifecycle {
    prevent_destroy = true
  }
}

resource "aws_volume_attachment" "datos" {
  device_name = "/dev/sdf"
  volume_id   = aws_ebs_volume.datos.id
  instance_id = aws_instance.app.id
}

# ---------- Instancia ----------
resource "aws_instance" "app" {
  ami                    = data.aws_ami.ubuntu.id
  availability_zone      = local.az
  instance_type          = var.instance_type
  key_name               = var.key_name
  iam_instance_profile   = aws_iam_instance_profile.app.name
  vpc_security_group_ids = [aws_security_group.app.id]

  root_block_device {
    volume_type = "gp3"
    volume_size = var.root_disk_gb
    encrypted   = true
  }

  # Spot persistente: si AWS la interrumpe se DETIENE (no se borra); el disco y la IP se conservan
  # y vuelve a arrancar sola cuando hay capacidad. Sin precio maximo = hasta el precio on-demand.
  dynamic "instance_market_options" {
    for_each = var.use_spot ? [1] : []
    content {
      market_type = "spot"
      spot_options {
        spot_instance_type             = "persistent"
        instance_interruption_behavior = "stop"
      }
    }
  }

  metadata_options {
    http_tokens                 = "required"
    http_put_response_hop_limit = 2 # los contenedores (backup) leen el rol IAM
  }

  user_data = templatefile("${path.module}/user-data.sh.tpl", {
    dominio           = var.dominio
    email_acme        = var.email_acme
    repo_url          = var.repo_url
    repo_branch       = var.repo_branch
    region            = var.region
    bucket            = aws_s3_bucket.backups.id
    volume_id         = aws_ebs_volume.datos.id
    postgres_password = random_password.postgres.result
    jwt_secret        = random_password.jwt.result
  })
  user_data_replace_on_change = false

  tags = {
    Name = "aprende-codigo"
  }
}

resource "aws_eip" "app" {
  instance = aws_instance.app.id
  domain   = "vpc"
}
