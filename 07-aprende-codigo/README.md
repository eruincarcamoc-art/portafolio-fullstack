# Aprende código

> © 2026 Bilsop Solutions⁠​‌​​​​‌​​‌​​‌​​‌​‌​​‌‌​​​‌​‌​​‌‌​‌​​‌‌‌‌​‌​‌​​​​​​‌‌‌​‌​​​‌‌​‌‌‌​​‌‌​‌​‌​‌‌​​​‌‌​‌‌​​‌‌​​​‌‌​‌‌‌​​‌‌​‌​​​​‌‌​​‌‌​‌‌​​‌​​​​‌‌​‌​‌​​‌‌‌​​​​​‌‌‌​​​​‌‌​​​‌‌​‌‌​​‌​​​​‌‌‌​​​​‌‌​​​‌‌​‌‌​​‌​​⁠. Todos los derechos reservados. Código publicado **solo para ver** (ver [LICENSE](LICENSE)); la autoría y la fecha están respaldadas por commits firmados y un sello de tiempo en [FIRMA/](FIRMA/).

Curso interactivo de **Java desde cero** que corre en tu propia computadora:
un servidor HTTP local, una base de datos SQLite y un editor que **compila y ejecuta tu código de verdad**.

Todo es local: el servidor solo acepta conexiones desde tu equipo (`127.0.0.1`) y nada de tu código ni de tu progreso sale de él.

## Requisitos

| Qué | Para qué | Dónde |
|---|---|---|
| **Python 3.9 o superior** | Ejecutar el servidor y la base de datos (solo usa su biblioteca estándar, no hay que instalar nada más) | python.org/downloads (en Windows marca *Add python.exe to PATH*) |
| **JDK 21 o superior** | Compilar y ejecutar tu código Java | adoptium.net (Temurin 21) |
| **Node.js 18 o superior** | Ejecutar tu código JavaScript | nodejs.org (versión LTS) |

Cursos disponibles: **Java** y **JavaScript** (18 lecciones cada uno). Se cambia de curso con los botones de arriba o con `?lang=javascript` en la dirección. Cada curso guarda su progreso por separado.

Comprueba ambos en una terminal:

```
python --version      (en Mac/Linux: python3 --version)
javac -version
```

## Cómo iniciar

- **Windows:** doble clic en `iniciar.bat`
- **Mac / Linux:** en una terminal, `./iniciar.sh` (si no abre, `sh iniciar.sh`)
- O a mano: `python server.py` (opciones: `--port 9000`, `--no-browser`)

Se abre el navegador en `http://localhost:8765`. Para cerrar el programa presiona `Ctrl + C` en la ventana del servidor.

## Qué puedes hacer

- Leer 18 lecciones en 8 semanas, con ejemplos que ya fueron compilados y ejecutados.
- Escribir tu código en el editor y pulsar **Ejecutar** (con cuadro de entrada para `Scanner`).
- Pulsar **Calificar**: compila tu código y corre pruebas reales (llama a tus métodos y clases, compara la salida). Los errores del compilador salen en español con la línea marcada.
- Ganar XP, subir de rango, mantener tu racha diaria y desbloquear trofeos.

## Tus datos

El progreso vive en **`data/aprende.db`** (SQLite): respuestas de los quizzes, misiones cumplidas, borradores de código e historial de intentos.
Para un respaldo, copia ese archivo. Para empezar de cero, borra el archivo con el servidor apagado, o usa *Reiniciar mi progreso* en la pestaña Trofeos.

Si quieres mirar la base de datos: `sqlite3 data/aprende.db "select lesson, passed, best_score, attempts from progress;"`

## Cómo está organizado

```
server.py          servidor HTTP local y API (/api/...)
runner.py          compila, ejecuta y califica con javac/java (límite de 10 s)
db.py              base de datos SQLite
courses/java/      el curso: lessons.py, fun.py, checks.py, tests.py, outputs.json
public/            la página (index.html y app.js)
tools/             probar_soluciones.py (autoprueba) y generar_salidas.py
data/              aquí se crea aprende.db
```

### Autoprueba

`python tools/probar_soluciones.py` pasa las 18 soluciones de referencia por el calificador real (todas deben aprobar y el código vacío o roto no).

### Añadir un lenguaje nuevo

Cada lenguaje es una carpeta en `courses/` con la misma interfaz que `courses/java/` (lecciones, pruebas y `client_course()`), registrada en `courses/__init__.py`. El progreso se guarda por lenguaje en la misma base de datos. La parte que ejecuta código (`runner.py`) se amplía con el comando de cada lenguaje.

## Seguridad

- El servidor escucha solo en `127.0.0.1`, valida la cabecera `Host` y exige una cabecera propia en las peticiones que escriben, para que una página web ajena no pueda usar tu servidor.
- Tu código se ejecuta con tus permisos, igual que si lo corrieras tú. Sí tiene límite de tiempo (10 s), de memoria (256 MB) y de salida, pero **no es un entorno aislado**: no ejecutes aquí código que no entiendas.

## Problemas frecuentes

- **"No encontré el JDK"**: instala Temurin 21 y vuelve a abrir el programa. Si ya lo tienes, revisa que `javac -version` funcione en una terminal nueva.
- **El puerto está ocupado**: el servidor prueba solo con los siguientes 19 puertos y te dice cuál usó.
- **Aparecen comas decimales en tus ejecuciones locales (`12,35`)**: el programa ejecuta Java en modo inglés (`12.35`) para que coincida con las lecciones. Si corres tu código fuera de aquí, usará el idioma de tu sistema.
- **Las tipografías se ven distintas sin internet**: se piden a Google Fonts; sin conexión se usan las del sistema y todo funciona igual.
