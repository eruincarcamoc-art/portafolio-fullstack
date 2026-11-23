output "ip_publica" {
  description = "Crea el registro DNS A de tu dominio apuntando aquí"
  value       = aws_eip.app.public_ip
}

output "bucket_copias" {
  value = aws_s3_bucket.backups.id
}

output "ssh" {
  value = var.key_name == null ? "sin clave SSH configurada" : "ssh -i <tu-clave>.pem ubuntu@${aws_eip.app.public_ip}"
}
