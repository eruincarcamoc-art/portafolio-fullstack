# Runner en la nube

Imagen multi-arquitectura (arm64 prioritaria, amd64 para pruebas). Contexto de construcción = raíz del repo:

    docker buildx build --platform linux/arm64 -f cloud/runner/Dockerfile -t aprende-runner .   # (~2.4 GB)

`worker.py` toma jobs con `FOR UPDATE SKIP LOCKED` (`RUNNER_WORKERS` hilos, 2 por defecto), ejecuta `runner.run_program`
(payload `{code, stdin, setup}`) o `runner.grade` (payload `{code}`, spec de `courses`) y guarda el JSON en `jobs.result`
(`done`, o `error` con `{"error": ...}`). Jobs en `running` > 2 min vuelven a `queued` una vez (`payload._retried`), y luego `error`.
Herramientas: upsert en `runner_info(key='tools')` al arrancar y cada 5 min.

## Ejecutar (compose)
El contenedor necesita crear namespaces y escribir cgroups (sin `privileged`):

    runner:
      image: aprende-runner
      security_opt: ["seccomp=unconfined", "apparmor=unconfined"]
      cap_add: [SYS_ADMIN]
      environment: { DATABASE_URL: postgresql://..., RUNNER_WORKERS: 2 }

`entrypoint.sh` prepara cgroup v2 (memoria y procesos reales por jaula); si no puede, avisa y usa solo rlimits.
Variables: `NSJAIL=0` (desactiva jaula, solo depuración), `RUNNER_STALE_SECS`, `JAIL_UID`.

## Jaula (nsjail por cada proceso del alumno)
Sin red (netns vacío), uid 65534, raíz de solo lectura, `/tmp` propio (tmpfs 64 MB; 192 MB Go), solo su carpeta de trabajo
escribible, otros jobs invisibles, 64 procesos (cgroup pids), 15 s CPU (40 s compiladores java/dotnet/node, 60 s go), 256 MB por archivo.
Memoria: Python/Ruby/PHP 512 MB (rlimit_as); Java, .NET, Go y Node no admiten límite virtual, así que cgroup 1 GB (Node 768 MB)
más las banderas del runner (-Xmx256m, heap .NET 384 MB, GOMEMLIMIT 400 MiB). Go compila con el caché estándar precalentado copiado al /tmp del job.
`runner._run` y `runner.run_process` se parchean en el worker; `runner.py` no se toca.

## Pruebas
`test/test_runner.py` (se ejecuta dentro de la imagen contra un Postgres de prueba con el worker corriendo) y
`test/bench_mem.py` (RAM pico por lenguaje).
RAM pico medida (árbol completo, sobre 24 MB del worker): TS 280 MB, C# 134, Java 114, Go 109, Node 70, Ruby 64, PHP 46, Python 44, SQL 44.
