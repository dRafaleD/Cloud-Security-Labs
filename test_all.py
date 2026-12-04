"""Run all offline lab scripts from the repository root with the same interpreter."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
labs = sorted((ROOT / "labs").glob("*/lab.py"))
if len(labs) != 38:
    raise SystemExit(f"Expected 38 lab.py scripts, found {len(labs)}")
failed = []
for lab in labs:
    try:
        run = subprocess.run([sys.executable, str(lab)], cwd=lab.parent,
                             capture_output=True, text=True, timeout=15, check=False)
        ok = run.returncode == 0
        print(("[PASS] " if ok else "[FAIL] ") + str(lab.relative_to(ROOT)))
        if not ok:
            failed.append((str(lab.relative_to(ROOT)), run.stderr or run.stdout))
    except subprocess.TimeoutExpired:
        failed.append((str(lab.relative_to(ROOT)), "timeout"))
for path, err in failed:
    print(path + ": " + err, file=sys.stderr)
if failed:
    raise SystemExit(1)
# Run the new day's regression suite in addition to the existing smoke checks.
new_lab = ROOT / "labs" / "35-policy-change-permission-diff"
subprocess.run([sys.executable, "-m", "unittest", "-v", "test_lab.py"],
               cwd=new_lab, timeout=15, check=True)

# Check day 36's regression suite as well as the previous smoke checks.
latest_lab = ROOT / "labs" / "36-scoped-permission-change-review"
subprocess.run([sys.executable, "-m", "unittest", "-v", "test_lab.py"],
               cwd=latest_lab, timeout=15, check=True)

print("38/38 offline smoke checks passed.")
