"""Run with lake env python3 verify.py, or supply the pinned toolchain and LEAN_PATH."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
MODULES = """KBins KLabel KPay KSupport KSmall KGrowth KTerminal KRemove
TwoPrimitive KFinal KCutoff KStatement KStrict KEqual KGrid KLower PaperAudit""".split()


def run(*args):
    subprocess.run(args, cwd=ROOT, check=True)


with tempfile.TemporaryDirectory(prefix="kprim-") as out:
    os.environ["LEAN_PATH"] = os.pathsep.join([out, os.environ["LEAN_PATH"]])
    os.environ.setdefault("LEAN_NUM_THREADS", "2")
    run(sys.executable, "check_constants.py")
    run("lean", "--version")
    for name in MODULES:
        source = name + ".lean"
        print(hashlib.sha256((ROOT / source).read_bytes()).hexdigest(), source, flush=True)
        run("lean", "-DwarningAsError=true", "-o", str(Path(out) / (name + ".olean")), source)
    print("Replaying declarations against their imports", flush=True)
    run("leanchecker", "-v", *MODULES)
    print("All 17 modules passed compilation and kernel replay.")
