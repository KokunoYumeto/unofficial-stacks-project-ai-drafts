#!/usr/bin/env python3
"""Move historical comparisons outside lemma statements and wrap source lines.

Run after integrate_revision.py. This makes no mathematical change.
"""
from pathlib import Path
import hashlib
import json
import textwrap

root = Path(__file__).resolve().parents[1]
path = root / 'chapter/stratifications.tex'
text = path.read_text()
before = hashlib.sha256(text.encode()).hexdigest()
for label, paragraph in [
    ('lemma-test-enlargement',
     'For the derived finite-type sites over a Noetherian base, see\n'
     '\\cite[Theorem B.5, pp. 44--45]{Jiang}. The argument below treats ordinary\n'
     'Cartesian modules, removes the Noetherian and finite Tor-amplitude\n'
     'assumptions from this site comparison, and includes arbitrary classical\n'
     'tests. The finite-presentation hypothesis on $X/S$ is retained.\n'),
    ('lemma-lift-stratification',
     'For the finite-module comparison between derived and ordinary\n'
     'Noetherian completion, compare\n'
     '\\cite[Lemma 3.11 and Corollary 3.12, p. 6]{BhattCompletions2012}.\n'
     'The algebra input below is also contained in the cited Stacks results.\n'),
]:
    marker = '\\begin{lemma}\n\\label{' + label + '}\n'
    old = marker + paragraph
    new = '\\noindent\n' + paragraph + '\n' + marker
    if old in text:
        text = text.replace(old, new, 1)
    elif new not in text:
        raise RuntimeError('Cannot locate editorial target: ' + label)
text = text.replace(
    'Formal smoothness implies differential smoothness\n'
    '\\cite[IV, Proposition 16.10.2, pp. 51--52]{EGAFour1967}.',
    'See \\cite[IV, Proposition 16.10.2, pp. 51--52]{EGAFour1967}\n'
    'for the implication from formal to differential smoothness.')
text = text.replace(
    'For finite, nonflat $M$, finite-neighbourhood derived pullbacks can have\n'
    'negative cohomology. Taking their zeroth cohomology gives the ordinary\n'
    'finite-neighbourhood modules and isomorphisms with which we started.\n'
    'For flat $M$ the finite-neighbourhood pullbacks are already discrete.',
    'For finite, nonflat $M$, derived pullbacks to finite neighbourhoods\n'
    'can have negative cohomology. Their zeroth cohomology gives the\n'
    'ordinary modules and isomorphisms on finite neighbourhoods with\n'
    'which we started. For flat $M$ these pullbacks are already discrete.')
lines = []
for line in text.splitlines():
    if len(line) > 80:
        if line.startswith('% '):
            lines.extend(textwrap.wrap(line[2:], width=78,
                initial_indent='% ', subsequent_indent='% ',
                break_long_words=False, break_on_hyphens=False))
        else:
            lines.extend(textwrap.wrap(line, width=79,
                break_long_words=False, break_on_hyphens=False))
    else:
        lines.append(line)
text = '\n'.join(lines) + '\n'
path.write_text(text)
receipt = {'before_sha256': before,
    'after_sha256': hashlib.sha256(text.encode()).hexdigest(),
    'changes': ['Historical paragraphs moved before two lemma statements',
                'Source lines wrapped at whitespace; no mathematical edit'],
    'max_line_length': max(map(len, lines))}
(root / 'program_outputs/editorial_pass.json').write_text(
    json.dumps(receipt, indent=2) + '\n')
print(json.dumps(receipt, indent=2))
