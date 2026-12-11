from pathlib import Path
import subprocess, sys

sys.path.insert(0, str(Path(__file__).parent))
import main

t = main.TEXT
print(f"chars={len(t)} bytes={len(t.encode())}")
assert 1 <= len(t) <= 160, "gate 1..160 chars"
assert t.strip(), "not only whitespace"
lower = t.lower()
assert "shipped" in lower, "bucket shipped"
assert "working on auth" in lower, "bucket working"
assert "blocked" not in lower and "blocked on" not in lower, "blocked bucket implicit via colon turn (redo10 final: verb pivot, no Blocked label)"
# pivot constraints (redo10 anti-template)
assert t.rstrip().endswith("works."), "last token is the verb pivot"
assert "\n" not in t and "#" not in t, "single line, no PR token"
# real revision: pin the unprimed verb pivot (works appears once, only at the end)
assert lower.count("works") == 1 and t.rstrip().split()[-1] == "works.", "pivot must be withheld to the final token"
for banned in ["127.0.0.1", "index.lock", "symlink", "healthz", "0/0", "guest", "localhost", "door", "password."]:
    assert banned not in lower, f"banned cluster: {banned}"
# pivot word must not appear earlier (no priming/repeat)
assert lower.count("works") == 1, "pivot primed or repeated"
assert lower.count("killed") == 1 and "token" in lower
# runnable entrypoint writes /output/entry.txt verbatim
subprocess.run([sys.executable, str(Path(__file__).parent / "main.py")], check=True)
got = Path("/output/entry.txt").read_text(encoding="utf-8")
assert got == t, f"output mismatch: {got!r} != {t!r}"
print("PASS")
