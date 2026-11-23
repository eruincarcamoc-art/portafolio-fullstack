variable "region" {
  description = "Región de AWS"
  type        = string
  default     = "us-east-1"
}

variable "dominio" {
  description = "Subdominio de la app, p. ej. aprende.midominio.com"
  type        = string
}

variable "email_acme" {
  description = "Correo para avisos de Let's Encrypt"
  type        = string
  default     = ""
}

variable "ssh_cidr" {
  description = "IP desde la que se permite SSH, formato x.x.x.x/32"
  type        = string
}

variable "key_name" {
  description = "Nombre de un par de claves EC2 existente (opcional; null = sin SSH)"
  type        = string
  default     = null
}

variable "instance_type" {
  description = "Tipo de instancia ARM (t4g.small; t4g.medium si se queda corto)"
  type        = string
  default     = "t4g.small"
}

variable "root_disk_gb" {
  description = "Disco raiz (sistema, imagenes Docker) en GB"
  type        = number
  default     = 10
}

variable "data_disk_gb" {
  description = "Disco de datos (PostgreSQL) en GB; sobrevive a recrear la instancia"
  type        = number
  default     = 10
}

variable "repo_url" {
  description = "URL git de la app (debe ser clonable desde la instancia)"
  type        = string
}

variable "repo_branch" {
  description = "Rama a desplegar"
  type        = string
  default     = "main"
}

variable "use_spot" {
  description = "true = instancia Spot (mas barata, puede detenerse y volver sola); false = on-demand"
  type        = bool
  default     = true
}
