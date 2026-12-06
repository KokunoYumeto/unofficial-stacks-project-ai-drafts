"""Check both finite tests from the seven recovered original files in one directory.

Pass the directory of original files as the only argument. The original archive
also works if its programs/ and certificates/ subdirectories are kept together.
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
expected = json.loads((HERE / "formal-row-evidence.json").read_text())
folder = Path(sys.argv[1]).resolve()
programs = folder / "programs" if (folder / "programs").is_dir() else folder
certificates = folder / "certificates" if (folder / "certificates").is_dir() else folder
for name, digest in expected["original_sha256"].items():
    source = (programs if name.endswith(".py") else certificates) / name
    assert hashlib.sha256(source.read_bytes()).hexdigest() == digest, name

def run(program, result, *args):
    command = [sys.executable, str(programs / program), *args]
    raw = subprocess.check_output(command, cwd=programs)
    assert raw == (certificates / result).read_bytes(), result
    return json.loads(raw)

small = run("gt_class2_formal_c.py", "gt_class2_formal_c_r1.json", "1")
flats = run("gt_class2_flat_samples.py", "gt_class2_flat_samples.json")
assert small["counts"] == expected["small"]
assert not flats["witnesses"] and flats["counterexamples"] == 0
assert flats["points_tested"] == len(flats["samples"]) == 161
assert len({tuple(x["vanishing_hyperplanes"]) for x in flats["samples"]}) == 161
assert sum(row["columns"] for row in flats["samples"]) == 530
assert sum(row["formal_coefficient_checks"] for row in flats["samples"]) == 188
print("242 small characters, 161 flat representatives, 90 and 188 formal rows, zero defects.")
