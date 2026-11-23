"""RAM pico por lenguaje (suma de RSS del arbol de procesos, muestreada cada 15 ms) al calificar la 1a leccion, con nsjail."""
import os, sys, threading, time
sys.path.insert(0, "/app"); os.environ.setdefault("NSJAIL", "1")
import worker, runner, courses
worker.install_jail()

def rss_total():
    tot = 0
    for p in os.listdir("/proc"):
        if p.isdigit():
            try:
                for l in open("/proc/%s/status" % p):
                    if l.startswith("VmRSS:"):
                        tot += int(l.split()[1]); break
            except Exception:
                pass
    return tot / 1024

base0 = rss_total()
print("base worker: %.0f MB" % base0)
for lg in courses.LANGUAGES:
    if not lg["ready"]: continue
    lang = lg["id"]; mod = courses.get(lang); les = mod.LESSONS[0]
    peak = [0]; stop = [False]
    def samp():
        while not stop[0]:
            peak[0] = max(peak[0], rss_total()); time.sleep(0.015)
    t = threading.Thread(target=samp); t.start()
    t0 = time.time(); rep = runner.grade(les["solution"], mod.spec(les["id"]), lang); dt = time.time() - t0
    stop[0] = True; t.join()
    print("%-11s pico %5.0f MB (sobre base +%4.0f)  %.1fs  pass=%s" % (lang, peak[0], peak[0] - base0, dt, rep.get("pass")))
