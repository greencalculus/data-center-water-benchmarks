import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class BuildTest(unittest.TestCase):
    def test_rebuild_in_c_locale(self):
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            for name in ("build.py", "sources_snapshot.json"):
                shutil.copyfile(ROOT / name, work / name)

            # Disable Python's automatic UTF-8 mode and locale coercion.
            env = dict(os.environ, LC_ALL="C", PYTHONUTF8="0", PYTHONCOERCECLOCALE="0")
            subprocess.run([sys.executable, "build.py"], cwd=work, env=env, check=True)

            for name in ("data-center-water.csv", "data-center-water.json"):
                with self.subTest(name=name):
                    self.assertEqual(
                        (work / name).read_text(encoding="utf-8"),
                        (ROOT / name).read_text(encoding="utf-8"),
                    )
