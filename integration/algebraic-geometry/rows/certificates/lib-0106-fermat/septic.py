"""Replay the 590-vector alternate degree-56 certificate from the original Fermat Drive ZIP.

Usage: python septic.py source.zip output.json
Requires cypari and python-flint. Temporary files stay outside the integration archive.
"""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

from cypari import pari


def main():
    archive, output = map(Path, sys.argv[1:])
    prefix = "returns/FERMAT_SECTIONS/workbench/records/fresh_checks_target15_"
    names = ["field_basis.gp", "generator_embeddings.gp", "principal_witnesses.txt",
             "prime_counts.tsv", "verify_exact.gp", "analytic_bound.py"]
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp)
        hashes = {}
        with zipfile.ZipFile(archive) as source:
            for name in names:
                path = "fresh_checks_target15_" + name
                data = source.read(prefix + name)
                hashes[path] = hashlib.sha256(data).hexdigest()
                (work / path).write_bytes(data)
        verifier = (work / "fresh_checks_target15_verify_exact.gp").read_text()
        old = "/tmp/fermat_sections_20261125/research/"
        assert verifier.count(old) == 5
        verifier = verifier.replace(old, str(work) + "/")
        # cypari manages its interpreter's stack and lifetime. Keep every
        # mathematical check in the GP function, including the two ideal powers.
        body = verifier[verifier.index("verify_target15()="):verifier.rindex("quit;")]
        (work / "run.gp").write_text(body)
        pari.allocatemem(256000000, 1024000000, silent=True)
        pari.read(str(work / "run.gp"))
        totals = pari.read(str(work / "fresh_checks_target15_exact_verification_summary.gp"))
        total, generators, rows, limit = (int(totals[i]) for i in range(4))
        assert (total, generators, rows, limit) == (592, 590, 204, 5000)
        def counts(path):
            return [tuple(map(int, line.split())) for line in path.read_text().splitlines()]
        verified = counts(work / "fresh_checks_target15_verified_counts.tsv")
        supplied = counts(work / "fresh_checks_target15_prime_counts.tsv")
        assert sorted(verified) == sorted(row for row in supplied if row[0] ** row[1] <= limit)
        assert max(p**f for p, f, _ in verified) == 4973
        subprocess.run([sys.executable, str(work / "fresh_checks_target15_analytic_bound.py")],
                       cwd=work, check=True, stdout=subprocess.DEVNULL)
        analytic = json.loads((work / "fresh_checks_target15_analytic_bound.json").read_text())
        assert analytic["all_assertions"] == "PASS" and not analytic["GRH_used"]
        output.write_text(json.dumps(dict(input_sha256=hashes, pari_version=str(pari("version()")),
            exact_prime_ideals=total, integral_principal_generators=generators, norm_count_rows=rows,
            other_certificates=["(3)=P3^56", "(7)=P7^28"], count_table=verified,
            discriminant=str(totals[4]), signature=[int(v) for v in totals[5]],
            analytic=analytic), indent=2) + "\n")

if __name__ == "__main__":
    main()
