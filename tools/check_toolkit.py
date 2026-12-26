"""Check the exact CI module list without importing Pygame or starting a run."""
import py_compile
import tempfile
from types import ModuleType

import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

PIN = "523e0e49f1f8b31658f267d4bbf9733318e4a02c"
ROOT = Path(__file__).resolve().parents[1]
TOOLKIT = os.environ.get("AGENT_TOOLKIT_DIR")


def blob(path):
    return subprocess.check_output(
        ["git", "--no-replace-objects", "-C", TOOLKIT, "cat-file", "blob", PIN + ":" + path],
        env={**os.environ, "GIT_ALLOW_PROTOCOL": "", "GIT_NO_LAZY_FETCH": "1"},
    )


def entry(capability, path):
    catalog = json.loads(blob("catalog/capabilities.json"))
    if not any(item["id"] == capability and item["status"] == "available"
               and path in item["entrypoints"] for item in catalog["capabilities"]):
        raise ValueError(f"Missing pinned entry: {capability}")
    return blob(path)


MODULES = ["game/combat.py", "game/units.py", "game/state.py", "game/app.py"]


@unittest.skipUnless(TOOLKIT, "local toolkit needed")
class SourceChecks(unittest.TestCase):
    def test_combat_modules(self):
        checker = ModuleType("checker")
        path = "tools/game-development/source-qa/validate_source.py"
        exec(compile(entry("python-game-source-qa", path), path, "exec"), checker.__dict__)
        with tempfile.TemporaryDirectory() as folder:
            temp = Path(folder)
            for name in MODULES:
                py_compile.compile(str(ROOT / name), str(temp / (Path(name).stem + ".pyc")), doraise=True)
            self.assertEqual(checker.validate(ROOT, MODULES), [])
            for name, source in [("syntax.py", "if :"), ("missing.py", None), ("scope.py", "return 1")]:
                if source:
                    (temp / name).write_text(source, encoding="utf-8")
                with self.assertRaises((py_compile.PyCompileError, OSError)):
                    py_compile.compile(str(temp / name), doraise=True)
                # ast.parse accepts a top-level return. Keep py_compile as the CI gate.
                self.assertEqual(bool(checker.validate(temp, [name])), name != "scope.py")


if __name__ == "__main__":
    if not TOOLKIT:
        sys.exit("Set AGENT_TOOLKIT_DIR to a trusted local clone")
    unittest.main(verbosity=2)
