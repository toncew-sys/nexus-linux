import tempfile, unittest
from pathlib import Path
from types import SimpleNamespace as R
from nexus.boost import Booster, Power, PowerError, steam_games
from nexus.metrics import Metrics
from nexus.cli import render


def tree(root, files):
    for name, text in files.items():
        p = Path(root, name)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)


class FakePower:
    def __init__(self, supports=True):
        self.value, self.supports = "balanced", supports

    def get(self):
        return self.value

    def set(self, v):
        if v == "performance" and not self.supports:
            raise PowerError("no disponible")
        self.value = v


class BoostTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.live = {1, 2}

    def booster(self, power):
        return Booster(Path(self.dir.name, "s.json"), power, self.live.__contains__)

    def test_restores_after_last_holder(self):
        p = FakePower(); b = self.booster(p)
        b.enter(1); b.enter(2); b.leave(1)
        self.assertEqual(p.value, "performance")
        b.leave(2)
        self.assertEqual(p.value, "balanced")

    def test_recovers_after_crash(self):
        p = FakePower(); self.booster(p).enter(1)
        self.live.clear()
        self.booster(p).leave()
        self.assertEqual(p.value, "balanced")

    def test_respects_manual_change(self):
        p = FakePower(); b = self.booster(p)
        b.enter(1); p.value = "power-saver"; b.leave(1)
        self.assertEqual(p.value, "power-saver")

    def test_hardware_without_performance(self):
        p = FakePower(supports=False); b = self.booster(p)
        b.enter(1); b.leave(1)
        self.assertEqual(p.value, "balanced")

    def test_power_parses_busctl(self):
        self.assertEqual(Power(lambda *a, **k: R(returncode=0, stdout='s "balanced"\n', stderr="")).get(), "balanced")
        with self.assertRaises(PowerError):
            Power(lambda *a, **k: R(returncode=1, stdout="", stderr="denegado")).get()

    def test_detects_steam(self):
        tree(self.dir.name, {"10/cmdline": "reaper\0SteamLaunch\0AppId=570\0--\0game\0",
                             "11/cmdline": "steam\0AppId=1\0", "self/cmdline": "x"})
        uid = Path(self.dir.name, "10").stat().st_uid
        self.assertEqual(steam_games(self.dir.name, uid), {570})
        self.assertEqual(steam_games(self.dir.name, uid + 1), set())


class MetricsTests(unittest.TestCase):
    def test_fake_hardware(self):
        with tempfile.TemporaryDirectory() as d:
            gpu = "sys/class/drm/card0/device/"
            tree(d, {"proc/stat": "cpu 100 0 100 800 0 0 0 0\n",
                     "proc/meminfo": "MemTotal: 1000 kB\nMemAvailable: 400 kB\n",
                     "sys/class/hwmon/hwmon0/name": "k10temp", "sys/class/hwmon/hwmon0/temp1_input": "45500",
                     gpu + "vendor": "0x1002", gpu + "gpu_busy_percent": "37"})
            m = Metrics(d)
            self.assertIsNone(m.rates()["cpu_percent"])
            tree(d, {"proc/stat": "cpu 150 0 150 900 0 0 0 0\n"})
            self.assertEqual(m.rates()["cpu_percent"], 50.0)
            self.assertEqual(m.memory()["used"], 600 * 1024)
            self.assertEqual(m.cpu_temp(), 45.5)
            g = m.gpus()[0]
            self.assertEqual((g["vendor"], g["busy"], g["vram_total"]), ("AMD", 37, None))

    def test_missing_data_is_not_invented(self):
        with tempfile.TemporaryDirectory() as d:
            out = render(Metrics(d).snapshot())
            self.assertIn("GPU    no detectada", out)
            self.assertIn("RAM    n/d", out)


if __name__ == "__main__":
    unittest.main()
