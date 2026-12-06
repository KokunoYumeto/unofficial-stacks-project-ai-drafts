"""Replay the deposited algebraic descent for all three curves and compare raw rows.

Run from integration with cypari 2.5.7 installed. PARI 2.15.4 reproduces the
ranks and chosen Mordell–Weil generators. Two quartics are carried into
the corresponding printed quartics by x→−x, preserving the points at x=0.
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from cypari import pari

here=Path(__file__).resolve().parent
source=here.parents[2]/'runs/HEXAGON_SERIES_II_MOTIVES_2/work/book/b_tate_brauer'
independent=StringIO()
with redirect_stdout(independent):
    for line in (source/'arithmetic_examples.gp').read_text().splitlines():
        if line.startswith('\\\\') or line.strip()=='quit': continue
        pari(line)
actual=independent.getvalue().splitlines()
previous=(source/'ARITHMETIC_EXAMPLES_PARI.txt').read_text().splitlines()
print('\n'.join(actual))
if len(previous)!=len(actual): raise ValueError('transcript length')
reflections=[]
for n,(old,new) in enumerate(zip(previous[1:],actual[1:]),2):
    if old==new: continue
    if not (old.startswith('COVER=') and new.startswith('COVER=')): raise ValueError((n,old,new))
    # Compare as exact polynomials. The substitution fixes x=0 and leaves y unchanged.
    if pari('subst('+old[6:]+',x,-x)')!=pari(new[6:]): raise ValueError((n,old,new))
    reflections.append(n)
print('All non-version lines agree, up to x -> -x for cover equations at output lines '+str(reflections)+'.')
