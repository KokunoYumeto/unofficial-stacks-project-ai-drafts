# Unofficial AI-Integrated Stacks Project — validated R24 checkpoint

This is a preservation release of the public integrated source at Git commit
`9fb327dd32e18f612ece06e213299f869e9fb11d` (tree
`608f8a9de6f641971e1f4c1681ea7729e1f145a5`). It combines the pinned official
Stacks baseline with the admitted AI-produced errata and independently written
FAC, Tôhoku, GAGA, FGA, EGA, and Verdier integration material described in the
repository. It is unofficial and is not affiliated with, reviewed by, approved
by, or endorsed by the Stacks Project or its maintainers.

The mathematical source is composed through admitted errata R24. R25 is only a
lease pointer and is not admitted or composed. The EGA comparison/integration
program is still active: direct-French review currently reaches EGA I 6.1.13
and the next semantic cursor is EGA I 6.2.1. This release must not be read as a
claim that EGA is completely integrated or formally verified.

## Files

- `unofficial-ai-integrated-stacks-project-r24-source-9fb327dd.zip` is the exact
  Git archive of the public source commit.
- `unofficial-ai-integrated-stacks-project-r24-pdfs.zip` contains 23
  deterministic fixed-point chapter PDFs: 2,368 pages and 24,949,361 bytes
  before ZIP compression. Two independent builds produced the same artifact
  tuple set, SHA-256
  `9F24187F2E87FC3FFF77572E04C07E761DC8A7DB90062268FDC35CFC56B7A2C2`.
- `unofficial-ai-integrated-stacks-project-r24-validation.zip` contains the
  composition, build, reproducibility, visual-QA, public-release, and EGA
  publication-lineage receipts.
- `SHA256SUMS.txt` binds every released file.

The fixed-point PDFs were produced at build-source commit
`c3bc402b03dea3c5ac92c9e226645b5895a78887`. No TeX, class, bibliography,
Makefile, or fixed-point-builder input changed between that commit and the
released source commit; the intervening commits record validation,
publication, documentation, and readback state.

## Licensing and attribution

This repository derives from the Stacks Project. The pinned upstream source and
modified source are distributed under the GNU Free Documentation License 1.2;
see `COPYING` in the source archive. Registry metadata has the narrower rights
statement recorded in `ai-integrated/RIGHTS.md`. Attribution does not imply
upstream endorsement.
