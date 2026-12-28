"""Métricas reales desde /proc y /sys. Lo que no se puede leer vale None."""
import os, shutil, subprocess, time
from pathlib import Path


class Metrics:
    def __init__(self, root="/", run=subprocess.run):
        self.root = Path(root)
        self.run = run
        self._prev = None

    def _read(self, path):
        try:
            return (self.root / path).read_text().strip()
        except OSError:
            return None

    def _int(self, path):
        text = self._read(path)
        try:
            return int(text)
        except (TypeError, ValueError):
            return None

    def _counters(self):
        stat = (self._read("proc/stat") or "").split("\n")[0].split()[1:9]
        ticks = [int(v) for v in stat]
        rx = tx = 0
        for line in (self._read("proc/net/dev") or "").split("\n")[2:]:
            name, _, data = line.partition(":")
            if name.strip() not in ("", "lo"):
                f = data.split()
                rx, tx = rx + int(f[0]), tx + int(f[8])
        rd = wr = 0
        for line in (self._read("proc/diskstats") or "").split("\n"):
            f = line.split()
            # solo discos completos, para no contar dos veces las particiones
            if len(f) > 9 and (self.root / "sys/block" / f[2]).exists() \
                    and not f[2].startswith(("loop", "ram", "zram", "dm-", "md")):
                rd, wr = rd + int(f[5]) * 512, wr + int(f[9]) * 512
        total = sum(ticks)
        idle = sum(ticks[3:5])
        return time.monotonic(), total, idle, rx, tx, rd, wr

    def rates(self):
        """Uso de CPU y bytes/s desde la llamada anterior (None la primera vez)."""
        now = self._counters()
        prev, self._prev = self._prev, now
        out = dict.fromkeys(("cpu_percent", "net_rx", "net_tx", "disk_read", "disk_write"))
        if prev is None:
            return out
        dt = max(now[0] - prev[0], 1e-6)
        total = now[1] - prev[1]
        if total > 0:
            out["cpu_percent"] = round(100 * (1 - (now[2] - prev[2]) / total), 1)
        for key, i in (("net_rx", 3), ("net_tx", 4), ("disk_read", 5), ("disk_write", 6)):
            out[key] = max(0, now[i] - prev[i]) / dt
        return out

    def memory(self):
        info = {}
        for line in (self._read("proc/meminfo") or "").split("\n"):
            key, _, value = line.partition(":")
            if value:
                info[key] = int(value.split()[0]) * 1024
        total, free = info.get("MemTotal"), info.get("MemAvailable")
        if total is None or free is None:
            return None
        return {"total": total, "used": total - free, "available": free}

    def cpu_info(self):
        text = self._read("proc/cpuinfo") or ""
        model, mhz, cores, threads, phys = None, [], set(), 0, "0"
        for line in text.split("\n"):
            key, _, value = (p.strip() for p in line.partition(":"))
            if key == "processor":
                threads += 1
            elif key == "model name":
                model = value
            elif key == "cpu MHz":
                mhz.append(float(value))
            elif key == "physical id":
                phys = value
            elif key == "core id":
                cores.add((phys, value))
        return {"model": model, "threads": threads or None, "cores": len(cores) or None,
                "mhz": round(sum(mhz) / len(mhz)) if mhz else None}

    def cpu_temp(self):
        for hw in sorted(self.root.glob("sys/class/hwmon/hwmon*")):
            if self._read(hw.relative_to(self.root) / "name") in ("coretemp", "k10temp", "zenpower"):
                value = self._int(hw.relative_to(self.root) / "temp1_input")
                if value is not None:
                    return value / 1000
        return None

    def gpus(self):
        out, nvidia = [], False
        vendors = {"0x1002": "AMD", "0x8086": "Intel", "0x10de": "NVIDIA"}
        for card in sorted(self.root.glob("sys/class/drm/card[0-9]*")):
            if "-" in card.name:
                continue
            dev = card.relative_to(self.root) / "device"
            vendor = vendors.get(self._read(dev / "vendor"))
            if vendor == "NVIDIA":
                nvidia = True
                continue
            if vendor is None:
                continue
            temp = None
            for f in (self.root / dev).glob("hwmon/hwmon*/temp1_input"):
                temp = self._int(f.relative_to(self.root))
            out.append({"vendor": vendor,
                        "busy": self._int(dev / "gpu_busy_percent"),
                        "vram_used": self._int(dev / "mem_info_vram_used"),
                        "vram_total": self._int(dev / "mem_info_vram_total"),
                        "temp": temp / 1000 if temp is not None else None})
        return out + (self._nvidia() if nvidia else [])

    def _nvidia(self):
        unknown = {"vendor": "NVIDIA", "busy": None, "vram_used": None,
                   "vram_total": None, "temp": None}
        try:
            r = self.run(["nvidia-smi", "--query-gpu=utilization.gpu,memory.used,memory.total,temperature.gpu",
                          "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=3)
        except (OSError, subprocess.TimeoutExpired):
            return [unknown]          # sin controlador propietario (p. ej. nouveau)
        if r.returncode:
            return [unknown]

        def num(s, scale=1):
            try:
                return float(s) * scale
            except ValueError:
                return None
        out = []
        for line in r.stdout.strip().split("\n"):
            f = [p.strip() for p in line.split(",")]
            if len(f) == 4:
                out.append({"vendor": "NVIDIA", "busy": num(f[0]), "vram_used": num(f[1], 1 << 20),
                            "vram_total": num(f[2], 1 << 20), "temp": num(f[3])})
        return out or [unknown]

    def snapshot(self, path="/"):
        disk = shutil.disk_usage(path)
        return {**self.rates(), "cpu": self.cpu_info(), "cpu_temp": self.cpu_temp(),
                "memory": self.memory(), "gpus": self.gpus(),
                "disk": {"total": disk.total, "used": disk.used, "free": disk.free}}
