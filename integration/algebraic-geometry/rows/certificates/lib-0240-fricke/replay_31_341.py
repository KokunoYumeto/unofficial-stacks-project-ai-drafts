"""Replay the recoverable sieve for (31,341) from the archived run B workbench.

Usage: python replay_31_341.py WORKBENCH OUTPUT_JSON
The source verifier's independent global two-Selmer upper bound comes from a
separate input. All subsequent Kummer, covariant and local sieve checks run.
"""
import hashlib
import json
import sys
from pathlib import Path

workbench = Path(sys.argv[1]).resolve()
output = Path(sys.argv[2]).resolve()
source = workbench / 'programs/verify_ogg_31_341_mixed_mw_sieve.py'
data = source.read_bytes()
expected_hash = 'ebdd8a6a34bd895269681e4d3b6cc9742bae6f656c280bfdd899a631c334d7e0'
if hashlib.sha256(data).hexdigest() != expected_hash:
    raise ValueError('The source verifier does not match the archived version')
program = data.decode()
start = program.index("    sc=next(R.rglob(g['source_certificate']))")
end = program.index("    original=next(", start)
program = program[:start] + program[end:]
program = program[:program.index('    out=dict(completed_utc=')] + """
    return dict(level=31, D=341, kummer_vectors=4, binary_rank=4,
                mod_three_character_rows=rows, good_reduction_order_at_seven=320,
                remaining_cosets=len(previous), stages=reports,
                finite_group_certificates=group_reports,
                source_verifier_sha256=expected_hash,
                source_input_sha256={x.name:hashlib.sha256(x.read_bytes()).hexdigest()
                                     for x in (gp, cp, R/'cover_equations.json',
                                               R/'ogg_cubic_field_elliptic_quotients_scaled.json')},
                scope='Exact point, Kummer, covariant, finite-group, projective residue and full sieve checks. The global Selmer upper bound and the covering-class exhaustion are separate inputs.')
"""
scope = {'__file__':str(source), '__name__':'fricke_verifier', 'expected_hash':expected_hash}
exec(compile(program,str(source),'exec'), scope)
report = scope['main']()
assert report['remaining_cosets'] == 0
output.write_text(json.dumps(report, indent=2)+'\n')
