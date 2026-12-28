"""NEXUS Game Boost: perfil de energía mientras haya juegos, y restauración.

Las prioridades de proceso se delegan en GameMode. Nada aquí mata procesos.
"""
import fcntl, json, os, re, subprocess
from contextlib import contextmanager
from pathlib import Path

PROFILES = {"silent": "power-saver", "balanced": "balanced", "extreme": "performance"}
_BUS = ["busctl", "--system"]
_OBJ = ["net.hadess.PowerProfiles", "/net/hadess/PowerProfiles", "net.hadess.PowerProfiles", "ActiveProfile"]


class PowerError(RuntimeError):
    pass


class Power:
    """API D-Bus que ofrecen tanto tuned-ppd como power-profiles-daemon."""
    def __init__(self, run=subprocess.run):
        self.run = run

    def _call(self, args):
        try:
            r = self.run(_BUS + args, capture_output=True, text=True, timeout=10)
        except (OSError, subprocess.TimeoutExpired) as e:
            raise PowerError(str(e)) from e
        if r.returncode:
            raise PowerError(r.stderr.strip() or "busctl falló")
        return r.stdout.strip()

    def get(self):
        out = self._call(["get-property"] + _OBJ)
        m = re.fullmatch(r's "([a-z-]+)"', out)
        if not m:
            raise PowerError(f"respuesta inesperada: {out}")
        return m.group(1)

    def set(self, profile):
        self._call(["set-property"] + _OBJ + ["s", profile])


def alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True


class Booster:
    """Varios procesos pueden pedir boost; restaura cuando se va el último."""
    def __init__(self, state, power, is_alive=alive):
        self.state, self.power, self.alive = Path(state), power, is_alive

    @contextmanager
    def _locked(self):
        self.state.parent.mkdir(parents=True, exist_ok=True)
        with open(self.state.with_suffix(".lock"), "w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            try:
                data = json.loads(self.state.read_text())
            except (OSError, ValueError):
                data = {"holders": [], "previous": None, "applied": None}
            data["holders"] = [p for p in data["holders"] if self.alive(p)]
            yield data
            tmp = self.state.with_suffix(".tmp")
            tmp.write_text(json.dumps(data))
            tmp.replace(self.state)

    def enter(self, pid):
        with self._locked() as d:
            if d["applied"] is None:
                current = self.power.get()
                try:
                    self.power.set("performance")
                    d["previous"], d["applied"] = current, "performance"
                except PowerError:
                    # equipo sin perfil de alto rendimiento: no se cambia nada
                    d["previous"], d["applied"] = current, current
            if pid not in d["holders"]:
                d["holders"].append(pid)

    def leave(self, pid=None):
        """Quita un titular (pid=None solo limpia procesos muertos)."""
        with self._locked() as d:
            d["holders"] = [p for p in d["holders"] if p != pid]
            if d["holders"] or d["applied"] is None:
                return
            # si el usuario cambió el perfil mientras jugaba, se respeta
            if d["previous"] != d["applied"] and self.power.get() == d["applied"]:
                self.power.set(d["previous"])
            d["previous"] = d["applied"] = None


def steam_games(proc="/proc", uid=None):
    """AppId de los juegos lanzados por Steam (proceso 'reaper SteamLaunch')."""
    uid = os.getuid() if uid is None else uid
    found = set()
    for entry in Path(proc).iterdir():
        if not entry.name.isdigit():
            continue
        try:
            if entry.stat().st_uid != uid:
                continue
            argv = (entry / "cmdline").read_bytes().split(b"\0")
        except OSError:
            continue
        if b"SteamLaunch" in argv:
            for a in argv:
                m = re.fullmatch(rb"AppId=(\d+)", a)
                if m and m.group(1) != b"0":
                    found.add(int(m.group(1)))
    return found
