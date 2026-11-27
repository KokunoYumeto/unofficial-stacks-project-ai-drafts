# Unofficial AI-Integrated Stacks Project — R28 validated checkpoint

This preservation release captures the validated R28 fixed point of the
[Unofficial AI-Integrated Stacks Project](https://github.com/KokunoYumeto/unofficial-ai-integrated-stacks-project) at source commit `efa46473cf8a73646ef1b6e32354e63ce20fd172` (tree `fe139f1aedc35f02dbd10e5471ecb3c7fbed62e1`).

The project is an unofficial, AI-written integration built on the original
Stacks Project. It does not claim upstream endorsement, affiliation, review,
approval, or official Stacks tags for local additions.

## Validation

- 25 fixed-point chapter PDFs
- 2,492 total pages
- 26,612,367 total PDF bytes
- every PDF byte count and SHA-256 matched the build receipt
- every ZIP was reopened and its complete listing and member hashes validated
- validation receipts preserved: `stacks-errata-a04446e-r28-build-2026-08-28.json`, `stacks-errata-a04446e-r28-reproducibility-2026-08-28.json`, `stacks-errata-a04446e-r28-reproducibility-second-2026-08-28.json`, `stacks-errata-a04446e-r28-smoothing-render-manifest-2026-08-28.json`, `stacks-errata-a04446e-r28-smoothing-source-page-map-2026-08-28.json`, `stacks-errata-a04446e-r28-visual-qa-2026-08-28.json`

The EGA integration program remains incomplete and resumes at EGA I section
6.4.1. This release does not claim complete EGA integration or machine-formal
verification.

## Files

- `unofficial-ai-integrated-stacks-project-r28-source-efa46473.zip` — deterministic complete source projection of the bound Git
  commit; 6 live-account-token occurrence(s) in
  4 strict-UTF-8 provenance member(s) were replaced,
  all changes are hash-bound in the embedded `SOURCE_PRIVACY_REDACTION_MANIFEST.json`, and
  every unchanged source member remains byte-identical to `git archive`
- `unofficial-ai-integrated-stacks-project-r28-pdfs.zip` — the 25 validated chapter PDFs
- `unofficial-ai-integrated-stacks-project-r28-validation.zip` — the supplied build and validation receipts
- `RELEASE.json` — machine-readable release and archive identities
- `SHA256SUMS.txt` — SHA-256 inventory for the other five release assets

## Provenance and license

The official Stacks baseline recorded by the build is commit
`a04446e57ec1fbc252a871afcec7752fb2807b14`. The integrated project and this preservation
release are distributed under GNU Free Documentation License 1.2 only; see
`COPYING` in the source archive. The historical-source Verdier contribution is
independently worded and claims neither an official Stacks tag nor upstream
endorsement.

Permanent preservation uses the existing Zenodo concept DOI
[10.5281/zenodo.22135180](https://doi.org/10.5281/zenodo.22135180).
