# Level 29 and 41 full-field two-cover certificates

The 35 certificates give empty product-field intersections for 15 sextic models of level 29 and 20 octic models of level 41. They were reconstructed from the original Weierstrass polynomials and independently replayed. Projective cells, binary solutions, class numbers and global units are checked. The independent verifier uses finite-field characters at odd places and PARI Hilbert symbols at the ramified or split dyadic places. The 46 earlier low-level cubic cases and 166 higher-genus cases have separate evidence.

Unzip `full-field35-certificates.zip`, enter `replay/`, and copy `../certificates/*.json.gz` into this directory. With Python 3 and the cypari and sympy packages installed, run

    python verify35.py --allow-pari-dyadic --output checked.json --certificates etale_sunit_*Q503.json.gz

The separately distributed `verify_full_field35.py` is the same file as `replay/verify35.py`. The ZIP includes the compatibility module and the input polynomials. The manifest supplies certificate hashes. The optional JavaScript quadratic controls leave four classes per level-29 curve and one per level-41 curve; the full product field removes these residual classes.
