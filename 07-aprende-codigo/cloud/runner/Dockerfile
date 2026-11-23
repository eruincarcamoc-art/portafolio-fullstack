# syntax=docker/dockerfile:1
# Runner en la nube. Contexto de construccion = RAIZ del repo:
#   docker buildx build --platform linux/arm64 -f cloud/runner/Dockerfile -t aprende-runner .
# Funciona igual en linux/arm64 (produccion, t4g.small) y linux/amd64 (pruebas locales).

# ---- nsjail (no hay paquete en Ubuntu 24.04: se compila aparte)
FROM ubuntu:24.04 AS nsjail
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
      ca-certificates git make g++ bison flex pkg-config protobuf-compiler libprotobuf-dev libnl-route-3-dev \
    && rm -rf /var/lib/apt/lists/*
RUN git clone --depth 1 --branch 3.4 https://github.com/google/nsjail.git /nsjail \
    && make -C /nsjail -j"$(nproc)" && strip /nsjail/nsjail

# ---- toolchains oficiales multi-arquitectura
FROM node:24-bookworm-slim AS node
FROM eclipse-temurin:21-jdk-noble AS jdk
FROM mcr.microsoft.com/dotnet/sdk:10.0-noble AS dotnet
FROM golang:1.25-bookworm AS go

FROM ubuntu:24.04
ENV DEBIAN_FRONTEND=noninteractive LANG=C.UTF-8
RUN apt-get update && apt-get install -y --no-install-recommends \
      ca-certificates software-properties-common gnupg \
      python3 python3-psycopg2 ruby \
      libprotobuf32t64 libnl-route-3-200 libstdc++6 libicu74 libssl3t64 zlib1g git \
    && add-apt-repository -y ppa:ondrej/php \
    && apt-get update && apt-get install -y --no-install-recommends php8.4-cli php8.4-mbstring \
    && apt-get purge -y software-properties-common gnupg && apt-get autoremove -y \
    && rm -rf /var/lib/apt/lists/*

COPY --from=nsjail /nsjail/nsjail /usr/local/bin/nsjail
COPY --from=node /usr/local/bin/node /usr/local/bin/node
COPY --from=jdk /opt/java/openjdk /opt/java/openjdk
COPY --from=dotnet /usr/share/dotnet /usr/share/dotnet
COPY --from=go /usr/local/go /usr/local/go
ENV JAVA_HOME=/opt/java/openjdk DOTNET_ROOT=/usr/share/dotnet GOROOT=/usr/local/go \
    PATH=/opt/java/openjdk/bin:/usr/share/dotnet:/usr/local/go/bin:/usr/local/bin:/usr/bin:/bin \
    DOTNET_NOLOGO=1 DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_SYSTEM_GLOBALIZATION_INVARIANT=1 DOTNET_gcServer=0

# Repo SIN modificar (TypeScript esta en vendor/node_modules; son archivos JS puros, iguales en cualquier arquitectura)
WORKDIR /app
COPY runner.py /app/runner.py
COPY engines/ /app/engines/
COPY courses/ /app/courses/
COPY vendor/ /app/vendor/
COPY cloud/runner/worker.py /app/worker.py

# Cache de Go precalentado (biblioteca estandar compilada); el worker lo copia al /tmp de cada trabajo.
RUN mkdir -p /tmp/w && cd /tmp/w && printf 'module w\ngo 1.21\n' > go.mod \
    && printf 'package main\nimport ("fmt";"os";"bufio";"strings";"sort";"strconv";"errors";"math";"time";"sync")\nvar _ = []any{os.Args,bufio.NewReader,strings.ToUpper,sort.Ints,strconv.Itoa,errors.New,math.Pi,time.Now,sync.Mutex{}}\nfunc main(){fmt.Println("x")}\n' > main.go \
    && printf 'package main\nimport "testing"\nfunc TestAprende(t *testing.T){}\n' > x_test.go \
    && GOCACHE=/opt/gocache GOFLAGS=-mod=mod go build -o /tmp/w/x . && GOCACHE=/opt/gocache go test -vet=off -count=1 . \
    && chmod -R a+rX /opt/gocache && rm -rf /tmp/w \
    && mkdir -p /work/jobs && chmod 755 /work/jobs && python3 -m compileall -q /app >/dev/null 2>&1 || true

ENV APP_DIR=/app RUNNER_JOBS_ROOT=/work/jobs
# nsjail necesita crear namespaces: ejecutar con --security-opt seccomp=unconfined --security-opt apparmor=unconfined
# --cap-add SYS_ADMIN (ver README.md). El contenedor corre como root; el codigo del alumno corre como uid 65534.
COPY cloud/runner/entrypoint.sh /app/entrypoint.sh
RUN chmod +x /app/entrypoint.sh
CMD ["/app/entrypoint.sh"]
