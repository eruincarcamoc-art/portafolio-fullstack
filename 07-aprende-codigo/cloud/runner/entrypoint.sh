#!/bin/sh
# Prepara cgroup v2 para que nsjail pueda limitar memoria y procesos de verdad (rlimit_nproc no vale con root en el
# contenedor). Si no se puede (sin SYS_ADMIN), el worker sigue con rlimits solamente y lo avisa.
CG=/sys/fs/cgroup
if [ -f $CG/cgroup.controllers ] && { [ -w $CG ] || mount -o remount,rw $CG 2>/dev/null; }; then
  mkdir -p $CG/worker && echo $$ > $CG/worker/cgroup.procs \
  && echo "+memory +pids" > $CG/cgroup.subtree_control && export NSJAIL_CGROUP=1 \
  || echo "AVISO: no pude preparar cgroups; sin limite de memoria/procesos por cgroup" >&2
else
  echo "AVISO: cgroup v2 no escribible; sin limite de memoria/procesos por cgroup" >&2
fi
exec python3 /app/worker.py
