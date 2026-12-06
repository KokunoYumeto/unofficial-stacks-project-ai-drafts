"""Reconstruct the two missing input records and execute the surviving Fermat programs.

Usage: python reconstruct.py /path/to/unpacked/first_run /new/work-directory
The input is the original first_run tree, also available in the paired Drive recovery.
Historical expected output hashes/arrays are absent from that source-filtered archive.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

import numpy as np
import sympy as sp


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n")


def read(path):
    return json.loads(path.read_text())


def run(program, *args):
    log = output / (program.stem + ".log")
    with log.open("w") as stream:
        subprocess.run([sys.executable, "-B", str(program), *map(str, args)], check=True,
                       stdout=stream, stderr=subprocess.STDOUT, env=environment)
    print(program.name, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("first_run", type=Path)
    parser.add_argument("output", type=Path)
    opt = parser.parse_args()
    source, output = opt.first_run.resolve(), opt.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    papers = source / "papers/08_cubic"
    programs = source / "code/VOL_I_B_SECTIONS_08_cubic_checks/programs"
    environment = os.environ.copy()
    environment.update(OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
    arithmetic = "VOL_I_B_SECTIONS_cubic_arithmetic_independent_"
    central = "VOL_I_B_SECTIONS_cubic_central_second_"
    second = "VOL_I_B_SECTIONS_cubic_actual_main_second_"
    work = output / "VOL_I_B_SECTIONS_work"
    audits, code = work / "audits", work / "code"
    freeze0 = audits / "VOL_I_B_SECTIONS_blind_cubic_main_freeze_20261130T083042Z"
    freeze1 = audits / "VOL_I_B_SECTIONS_cubic_arithmetic_independent_A3_freeze_20261130T134916Z"
    for folder in (freeze0, freeze1, code):
        folder.mkdir(parents=True)
    for program in programs.glob("*.py"):
        shutil.copyfile(program, code / program.name)
    common_program = "VOL_I_B_SECTIONS_blind_cubic_main_compute.py"
    shutil.copyfile(code / common_program, freeze0 / common_program)

    paths = output / "paths.json"
    actions = output / "actions.json"
    lie = output / "lie.json"
    verified = output / "verified.json"
    run(source / "code" / (second + "path_relations.py"), "--output", paths)
    path_data = read(paths)
    basis = {"graph_to_Schreier_columns": path_data["graph_to_schreier"],
             "O_cusp_graph_vector": [-1]*8 + [0, 0],
             "O_cusp_Schreier_vector": [0, 0, 0, 0, 0, 0, 1, 0, 0, 0]}
    text = (papers / "VOL_I_B_SECTIONS_08_cubic_closing.tex").read_text()
    abelian, central_part = re.findall(r"[az]_0=\{\}&\((.*?)\)", text, re.S)[:2]
    values = lambda field: [int(x) for x in re.findall(r"\d+", field)]
    statement = {"integral_H1_data": {
        "labels": [[1,0], [-1,0], [-1,-1], [0,1], [1,1], [0,-1], [-1,1], [1,-1]],
        "Pc_column_images": [0,1,3,2,5,4,7,6], "TU": [[1,-3],[3,-2]],
        "TV": [[-2,3],[-3,1]], "CT": [[1,-1],[0,-1]]},
        "finite_class2_action": {"f0_abelian": values(abelian), "f0_central": values(central_part)}}
    assert len(values(central_part)) == 45 and len(values(abelian)) == 10
    save(freeze0 / "VOL_I_B_SECTIONS_cubic_formal_statement_data_for_blind.json", statement)
    save(freeze0 / "VOL_I_B_SECTIONS_cubic_formal_basis_data_for_blind.json", basis)
    for name in ("geometry", "frobenius17", "A3_abelian_paths", "A3_central_bounds"):
        run(code / (arithmetic + name + ".py"))
    bounds_name = arithmetic + "A3_central_bounds.json"
    shutil.copyfile(audits / bounds_name, freeze1 / bounds_name)
    for name in ("uniform_obstruction", "invariance_certificate", "rankone_witness",
                 "basis_check", "quotient_audit_certificate"):
        run(code / (central + name + ".py"))
    run(source / "code" / (second + "finite_actions.py"), "--input", paths, "--output", actions)
    run(source / "code" / (second + "lie3_analysis.py"), "--paths", paths, "--actions", actions, "--output", lie)
    run(source / "code" / (second + "certificate_verify.py"), "--paths", paths, "--actions", actions,
        "--lie", lie, "--output", verified)
    bounds = read(audits / bounds_name)
    integral = (papers / "VOL_I_B_SECTIONS_08_cubic_integral_table.tex").read_text()
    table = [[int(v) for v in row.strip("\\").split("&")] for row in integral.splitlines() if re.match(r"^\d+&",row)]
    assert [r[0] for r in table] == list(range(45))
    assert [r[1] for r in table] == bounds["GT_integral_particular_w"]
    assert [r[2:] for r in table] == bounds["GT_integral_kernel_columns"]
    minor_text = (papers / "VOL_I_B_SECTIONS_08_cubic_rank_minor.tex").read_text()
    minor = sorted((int(i), [int(c) for c in row]) for i, row in re.findall(r"(\d+)&\\texttt\{([012]{24})\}", minor_text))
    assert [i for i, row in minor] == list(range(24))
    determinant = int(sp.Matrix([row for i,row in minor]).det())%3
    assert determinant == 1 or determinant == 2
    artifacts = list(audits.glob("*.npz")) + list(audits.glob("*.json")) + [paths,actions,lie,verified]
    summary = {"scope":"Fresh executions of nine portable and four independent-reconstruction original programs, with paper-derived replacements for two absent JSON inputs. Historical frozen output files unavailable for direct byte comparison.",
               "programs": {f.name:digest(f) for f in list(programs.glob("*.py")) + [source / "code" / (second+x+".py") for x in ("path_relations","finite_actions","lie3_analysis","certificate_verify")]},
               "originals_checked_against_print": {"integral_table_rows":45,"rank_minor_determinant_mod3":determinant},
               "fresh_products": {str(f.relative_to(output)):{"sha256":digest(f), "bytes":f.stat().st_size} for f in sorted(artifacts)},
               "array_count": sum(len(np.load(f).files) for f in audits.glob("*.npz")),
               "winding_count":read(audits/(arithmetic+"geometry.json"))["winding_certificate"]["certified_integer_windings"],
               "common_map_rank":read(lie)["full_common_map_rank"],
               "lower_bound_on_R":read(lie)["rank_bound_on_R_from_dimension"]}
    save(output / "summary.json",summary)
