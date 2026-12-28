import argparse, json, os, signal, subprocess, sys, time
from pathlib import Path
from .boost import PROFILES, Booster, Power, PowerError, steam_games
from .metrics import Metrics


def state_file():
    return Path(os.environ.get("XDG_RUNTIME_DIR") or f"/tmp/nexus-{os.getuid()}") / "nexus" / "boost.json"


def size(v):
    if v is None:
        return "n/d"
    for unit in ("B", "KiB", "MiB", "GiB"):
        if v < 1024:
            return f"{v:.1f} {unit}"
        v /= 1024
    return f"{v:.1f} TiB"


def show(v, unit=""):
    return "n/d" if v is None else f"{v:g}{unit}"


def render(s):
    c, m, d = s["cpu"], s["memory"], s["disk"]
    lines = [f"CPU    {show(s['cpu_percent'], ' %')}  {show(c['mhz'], ' MHz')}  {show(s['cpu_temp'], ' °C')}",
             f"       {c['model'] or 'n/d'} ({show(c['cores'])} núcleos, {show(c['threads'])} hilos)"]
    for g in s["gpus"] or [None]:
        lines.append("GPU    no detectada" if g is None else
                     f"GPU    {g['vendor']}  {show(g['busy'], ' %')}  {show(g['temp'], ' °C')}  "
                     f"VRAM {size(g['vram_used'])} / {size(g['vram_total'])}")
    lines.append("RAM    n/d" if m is None else
                 f"RAM    {size(m['used'])} / {size(m['total'])}  (libre {size(m['available'])})")
    lines.append(f"DISCO  {size(d['used'])} / {size(d['total'])}  "
                 f"lee {size(s['disk_read'])}/s  escribe {size(s['disk_write'])}/s")
    lines.append(f"RED    baja {size(s['net_rx'])}/s  sube {size(s['net_tx'])}/s")
    return "\n".join(lines)


def watch(booster, interval):
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    me, active, warned = os.getpid(), False, False
    try:
        booster.leave()                      # recupera tras un cierre brusco
    except PowerError as e:
        print(f"nexus: {e}", file=sys.stderr)
    try:
        while True:
            playing = bool(steam_games())
            try:
                if playing != active:
                    (booster.enter if playing else booster.leave)(me)
                    active = playing
                    print("boost activado" if playing else "boost desactivado", flush=True)
                warned = False
            except PowerError as e:
                if not warned:
                    print(f"nexus: no puedo cambiar el perfil: {e}", file=sys.stderr)
                    warned = True
            time.sleep(interval)
    finally:
        if active:
            booster.leave(me)


def main(argv=None):
    p = argparse.ArgumentParser(prog="nexus", description="Herramientas de NEXUS OS")
    sub = p.add_subparsers(dest="cmd", required=True)
    mon = sub.add_parser("monitor", help="métricas del equipo")
    mon.add_argument("--once", action="store_true")
    mon.add_argument("--json", action="store_true")
    prof = sub.add_parser("profile", help="ver o fijar el perfil de energía")
    prof.add_argument("name", nargs="?", choices=PROFILES)
    boost = sub.add_parser("boost", help="Game Boost")
    boost.add_argument("action", choices=("run", "watch", "games"))
    boost.add_argument("command", nargs=argparse.REMAINDER)
    a = p.parse_args(argv)

    if a.cmd == "monitor":
        m = Metrics()
        m.rates()
        try:
            while True:
                time.sleep(1)
                s = m.snapshot()
                if a.json:
                    print(json.dumps(s))
                else:
                    print(("" if a.once else "\033[2J\033[H") + render(s))
                if a.once:
                    return 0
        except KeyboardInterrupt:
            return 0

    power = Power()
    if a.cmd == "profile":
        try:
            if a.name:
                power.set(PROFILES[a.name])
            print(power.get())
        except PowerError as e:
            print(f"nexus: {e}", file=sys.stderr)
            return 1
        return 0

    booster = Booster(state_file(), power)
    if a.action == "games":
        print(*sorted(steam_games()), sep="\n")
    elif a.action == "watch":
        watch(booster, 5)
    else:
        command = a.command[1:] if a.command[:1] == ["--"] else a.command
        if not command:
            p.error("uso: nexus boost run -- <comando>")
        try:
            booster.enter(os.getpid())
        except PowerError as e:
            print(f"nexus: sin cambio de perfil: {e}", file=sys.stderr)
        try:
            return subprocess.call(command)      # el juego arranca aunque falle el boost
        except OSError as e:
            print(f"nexus: {e}", file=sys.stderr)
            return 127
        finally:
            try:
                booster.leave(os.getpid())
            except PowerError as e:
                print(f"nexus: no pude restaurar el perfil: {e}", file=sys.stderr)
    return 0
