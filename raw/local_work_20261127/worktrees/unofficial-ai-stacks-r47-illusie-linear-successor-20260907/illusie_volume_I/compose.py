"""Mechanical bounded composition of the reviewed Volume I fragments."""
from pathlib import Path

try:
    from illusie_volume_I.verify import (
        BASE_SHA256, END, HOMOTOPY_LOCALIZATION_END,
        HOMOTOPY_LOCALIZATION_START, HOMOTOPY_SHEAVES_END,
        HOMOTOPY_SHEAVES_START, INTERNAL_HOM_FIBRATIONS_END,
        INTERNAL_HOM_FIBRATIONS_START, LEFT_FRACTIONS_END, LEFT_FRACTIONS_START,
        LOCAL_FIBRATIONS_END, LOCAL_FIBRATIONS_START,
        LOCAL_LIFTING_END, LOCAL_LIFTING_START,
        MAPPING_PATH_FACTORIZATION_END, MAPPING_PATH_FACTORIZATION_START,
        MAPPING_CYLINDER_END, MAPPING_CYLINDER_START, SIMPLICIAL_TOPOS_END,
        RELATIVE_VARIANTS_END, RELATIVE_VARIANTS_START,
        RIGHT_FRACTIONS_KAN_END, RIGHT_FRACTIONS_KAN_START,
        SIMPLICIAL_MODULE_HOMOTOPY_END, SIMPLICIAL_MODULE_HOMOTOPY_START,
        SIMPLICIAL_MODULE_HOM_COMPLEX_END, SIMPLICIAL_MODULE_HOM_COMPLEX_START,
        SIMPLICIAL_MODULE_FIBRATIONS_END, SIMPLICIAL_MODULE_FIBRATIONS_START,
        SIMPLICIAL_MODULE_FRACTIONS_END, SIMPLICIAL_MODULE_FRACTIONS_START,
        SIMPLICIAL_MODULE_STABLE_EXT_END, SIMPLICIAL_MODULE_STABLE_EXT_START,
        SIMPLICIAL_MODULE_TRIANGLES_END, SIMPLICIAL_MODULE_TRIANGLES_START,
        BISIMPLICIAL_DERIVED_MODULES_END, BISIMPLICIAL_DERIVED_MODULES_START,
        DERIVED_NONADDITIVE_FUNCTORS_END, DERIVED_NONADDITIVE_FUNCTORS_START,
        SIMPLICIAL_MODULE_SUSPENSION_END, SIMPLICIAL_MODULE_SUSPENSION_START,
        SIMPLICIAL_MODULE_MAPPING_CYLINDER_END,
        SIMPLICIAL_MODULE_MAPPING_CYLINDER_START,
        SIMPLICIAL_SHUFFLE_ALGEBRA_END, SIMPLICIAL_SHUFFLE_ALGEBRA_START,
        SIMPLICIAL_RINGS_MODULES_END, SIMPLICIAL_RINGS_MODULES_START,
        SIMPLICIAL_GROUP_FIBRATIONS_END, SIMPLICIAL_GROUP_FIBRATIONS_START,
        SIMPLICIAL_TOPOS_START, START, WHITEHEAD_END, WHITEHEAD_START, sha,
    )
except ModuleNotFoundError:  # Direct invocation as illusie_volume_I/compose.py.
    from verify import (
        BASE_SHA256, END, HOMOTOPY_LOCALIZATION_END,
        HOMOTOPY_LOCALIZATION_START, HOMOTOPY_SHEAVES_END,
        HOMOTOPY_SHEAVES_START, INTERNAL_HOM_FIBRATIONS_END,
        INTERNAL_HOM_FIBRATIONS_START, LEFT_FRACTIONS_END, LEFT_FRACTIONS_START,
        LOCAL_FIBRATIONS_END, LOCAL_FIBRATIONS_START,
        LOCAL_LIFTING_END, LOCAL_LIFTING_START,
        MAPPING_PATH_FACTORIZATION_END, MAPPING_PATH_FACTORIZATION_START,
        MAPPING_CYLINDER_END, MAPPING_CYLINDER_START, SIMPLICIAL_TOPOS_END,
        RELATIVE_VARIANTS_END, RELATIVE_VARIANTS_START,
        RIGHT_FRACTIONS_KAN_END, RIGHT_FRACTIONS_KAN_START,
        SIMPLICIAL_MODULE_HOMOTOPY_END, SIMPLICIAL_MODULE_HOMOTOPY_START,
        SIMPLICIAL_MODULE_HOM_COMPLEX_END, SIMPLICIAL_MODULE_HOM_COMPLEX_START,
        SIMPLICIAL_MODULE_FIBRATIONS_END, SIMPLICIAL_MODULE_FIBRATIONS_START,
        SIMPLICIAL_MODULE_FRACTIONS_END, SIMPLICIAL_MODULE_FRACTIONS_START,
        SIMPLICIAL_MODULE_STABLE_EXT_END, SIMPLICIAL_MODULE_STABLE_EXT_START,
        SIMPLICIAL_MODULE_TRIANGLES_END, SIMPLICIAL_MODULE_TRIANGLES_START,
        BISIMPLICIAL_DERIVED_MODULES_END, BISIMPLICIAL_DERIVED_MODULES_START,
        DERIVED_NONADDITIVE_FUNCTORS_END, DERIVED_NONADDITIVE_FUNCTORS_START,
        SIMPLICIAL_MODULE_SUSPENSION_END, SIMPLICIAL_MODULE_SUSPENSION_START,
        SIMPLICIAL_MODULE_MAPPING_CYLINDER_END,
        SIMPLICIAL_MODULE_MAPPING_CYLINDER_START,
        SIMPLICIAL_SHUFFLE_ALGEBRA_END, SIMPLICIAL_SHUFFLE_ALGEBRA_START,
        SIMPLICIAL_RINGS_MODULES_END, SIMPLICIAL_RINGS_MODULES_START,
        SIMPLICIAL_GROUP_FIBRATIONS_END, SIMPLICIAL_GROUP_FIBRATIONS_START,
        SIMPLICIAL_TOPOS_START, START, WHITEHEAD_END, WHITEHEAD_START, sha,
    )

root = Path(__file__).resolve().parents[1]
dossier = root / "illusie_volume_I"
path = root / "simplicial.tex"

first = b"\n\n".join(
    (dossier / name).read_bytes().rstrip()
    for name in ("relative-homotopy.tex", "localization.tex")
) + b"\n"

insertions = [
    (START, END, first),
    (HOMOTOPY_SHEAVES_START, HOMOTOPY_SHEAVES_END,
     (dossier / "homotopy-sheaves.tex").read_bytes()),
    (WHITEHEAD_START, WHITEHEAD_END,
     (dossier / "whitehead-free-abelian.tex").read_bytes()),
    (SIMPLICIAL_TOPOS_START, SIMPLICIAL_TOPOS_END,
     (dossier / "simplicial-topos.tex").read_bytes()),
    (HOMOTOPY_LOCALIZATION_START, HOMOTOPY_LOCALIZATION_END,
     (dossier / "homotopy-localization.tex").read_bytes()),
    (MAPPING_CYLINDER_START, MAPPING_CYLINDER_END,
     (dossier / "mapping-cylinder.tex").read_bytes()),
    (LEFT_FRACTIONS_START, LEFT_FRACTIONS_END,
     (dossier / "left-fractions.tex").read_bytes()),
    (LOCAL_LIFTING_START, LOCAL_LIFTING_END,
     (dossier / "local-lifting.tex").read_bytes()),
    (LOCAL_FIBRATIONS_START, LOCAL_FIBRATIONS_END,
     (dossier / "local-fibrations.tex").read_bytes()),
    (SIMPLICIAL_GROUP_FIBRATIONS_START, SIMPLICIAL_GROUP_FIBRATIONS_END,
     (dossier / "simplicial-group-fibrations.tex").read_bytes()),
    (INTERNAL_HOM_FIBRATIONS_START, INTERNAL_HOM_FIBRATIONS_END,
     (dossier / "internal-hom-fibrations.tex").read_bytes()),
    (MAPPING_PATH_FACTORIZATION_START, MAPPING_PATH_FACTORIZATION_END,
     (dossier / "mapping-path-factorization.tex").read_bytes()),
    (RIGHT_FRACTIONS_KAN_START, RIGHT_FRACTIONS_KAN_END,
     (dossier / "right-fractions-kan.tex").read_bytes()),
    (RELATIVE_VARIANTS_START, RELATIVE_VARIANTS_END,
     (dossier / "relative-variants.tex").read_bytes()),
    (SIMPLICIAL_RINGS_MODULES_START, SIMPLICIAL_RINGS_MODULES_END,
     (dossier / "simplicial-rings-modules.tex").read_bytes()),
    (SIMPLICIAL_MODULE_HOMOTOPY_START, SIMPLICIAL_MODULE_HOMOTOPY_END,
     (dossier / "simplicial-module-homotopy.tex").read_bytes()),
    (SIMPLICIAL_SHUFFLE_ALGEBRA_START, SIMPLICIAL_SHUFFLE_ALGEBRA_END,
     (dossier / "simplicial-shuffle-algebra.tex").read_bytes()),
    (SIMPLICIAL_MODULE_HOM_COMPLEX_START, SIMPLICIAL_MODULE_HOM_COMPLEX_END,
     (dossier / "simplicial-module-hom-complex.tex").read_bytes()),
    (SIMPLICIAL_MODULE_MAPPING_CYLINDER_START,
     SIMPLICIAL_MODULE_MAPPING_CYLINDER_END,
     (dossier / "simplicial-module-mapping-cylinder.tex").read_bytes()),
    (SIMPLICIAL_MODULE_FIBRATIONS_START, SIMPLICIAL_MODULE_FIBRATIONS_END,
     (dossier / "simplicial-module-fibrations.tex").read_bytes()),
    (SIMPLICIAL_MODULE_FRACTIONS_START, SIMPLICIAL_MODULE_FRACTIONS_END,
     (dossier / "simplicial-module-fractions.tex").read_bytes()),
    (SIMPLICIAL_MODULE_SUSPENSION_START, SIMPLICIAL_MODULE_SUSPENSION_END,
     (dossier / "simplicial-module-suspension.tex").read_bytes()),
    (SIMPLICIAL_MODULE_STABLE_EXT_START, SIMPLICIAL_MODULE_STABLE_EXT_END,
     (dossier / "simplicial-module-stable-ext.tex").read_bytes()),
    (SIMPLICIAL_MODULE_TRIANGLES_START, SIMPLICIAL_MODULE_TRIANGLES_END,
     (dossier / "simplicial-module-triangles.tex").read_bytes()),
    (BISIMPLICIAL_DERIVED_MODULES_START, BISIMPLICIAL_DERIVED_MODULES_END,
     (dossier / "bisimplicial-derived-modules.tex").read_bytes()),
    (DERIVED_NONADDITIVE_FUNCTORS_START, DERIVED_NONADDITIVE_FUNCTORS_END,
     (dossier / "derived-nonadditive-functors.tex").read_bytes()),
]

source = path.read_bytes()
preimage = source
for start, end, _ in insertions:
    assert preimage.count(start) == preimage.count(end) == 1
    before, rest = preimage.split(start)
    _, after = rest.split(end)
    preimage = before + after
assert sha(preimage) == BASE_SHA256, "unrelated root edits must be preserved"

for start, end, snippet in insertions:
    before, rest = source.split(start)
    _, after = rest.split(end)
    source = before + start + snippet + end + after

path.write_bytes(source)
print("Composed all reviewed Volume I fragments; outside-insertion bytes unchanged.")
