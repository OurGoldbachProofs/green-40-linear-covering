"""Verify upstream file identities and the output of Lean's axiom audit."""
import hashlib
import json
import re
import sys
from pathlib import Path

def require(ok, message):
    if not ok:
        raise SystemExit(message)

records = json.loads(Path("provenance.json").read_text(encoding="utf8"))["proofs"]
files = {}
for record in records:
    for name, sha in record["manifest"]["files_sha256"].items():
        require(name.startswith("lean/Conjectures/") and ".." not in name, name)
        files[name.removeprefix("lean/")] = sha
actual = {f.as_posix(): hashlib.sha256(f.read_bytes()).hexdigest()
          for f in Path("Conjectures").rglob("*.lean")}
require(files == actual, "Source files differ from the Goldbach manifest.")
print(len(actual), "source hashes verified")
if len(sys.argv) == 2:
    log = Path(sys.argv[1]).read_text(encoding="utf8")
    audit = Path("Audit.lean").read_text(encoding="utf8")
    targets = re.findall(r"^#print axioms (\S+)", audit, re.M)
    require(targets and targets == re.findall(r"^#check (\S+)", audit, re.M), "Entry list mismatch")
    require(all(r["module"] in targets for r in records), "Missing proof entry")
    for name in targets:
        match = re.search("'" + re.escape(name) + r"' depends on axioms:\s*\[([^\]]*)\]", log)
        require(match, "No axiom output for " + name)
        used = {a.strip() for a in match[1].split(",")}
        require(used <= {"propext", "Classical.choice", "Quot.sound"}, name + str(used))
    print(len(targets), "declarations audited")
