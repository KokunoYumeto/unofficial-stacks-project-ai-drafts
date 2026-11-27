"""Bounded checks for the Illusie I source map and chapter additions."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re

BASE_SHA256 = "23E8DB6115B5B3465D2C1292D7E6CB244308204C6D1B7EE5F3AC071092D643F9"
AUTHORITY_SHA256 = "1855B49FE461B13B1CBAEE1341C8FC3E3E0CDDC034C54ABEC1165AF061B90A56"
START = b"% BEGIN ILLUSIE VOLUME I 1.1.6\n"
END = b"% END ILLUSIE VOLUME I 1.1.6\n\n"
HOMOTOPY_SHEAVES_START = b"% BEGIN ILLUSIE VOLUME I 2.1.2.1\n"
HOMOTOPY_SHEAVES_END = b"% END ILLUSIE VOLUME I 2.1.2.1\n\n"
WHITEHEAD_START = b"% BEGIN ILLUSIE VOLUME I 2.2\n"
WHITEHEAD_END = b"% END ILLUSIE VOLUME I 2.2\n\n"
SIMPLICIAL_TOPOS_START = b"% BEGIN ILLUSIE VOLUME I 2.3.1\n"
SIMPLICIAL_TOPOS_END = b"% END ILLUSIE VOLUME I 2.3.1\n\n"
HOMOTOPY_LOCALIZATION_START = b"% BEGIN ILLUSIE VOLUME I 2.3.3\n"
HOMOTOPY_LOCALIZATION_END = b"% END ILLUSIE VOLUME I 2.3.3\n\n"
MAPPING_CYLINDER_START = b"% BEGIN ILLUSIE VOLUME I 2.3.4\n"
MAPPING_CYLINDER_END = b"% END ILLUSIE VOLUME I 2.3.4\n\n"
LEFT_FRACTIONS_START = b"% BEGIN ILLUSIE VOLUME I 2.3.6\n"
LEFT_FRACTIONS_END = b"% END ILLUSIE VOLUME I 2.3.6\n\n"
LOCAL_LIFTING_START = b"% BEGIN ILLUSIE VOLUME I 2.3.7\n"
LOCAL_LIFTING_END = b"% END ILLUSIE VOLUME I 2.3.7\n\n"
LOCAL_FIBRATIONS_START = b"% BEGIN ILLUSIE VOLUME I 2.3.8\n"
LOCAL_FIBRATIONS_END = b"% END ILLUSIE VOLUME I 2.3.8\n\n"
SIMPLICIAL_GROUP_FIBRATIONS_START = b"% BEGIN ILLUSIE VOLUME I 2.3.9\n"
SIMPLICIAL_GROUP_FIBRATIONS_END = b"% END ILLUSIE VOLUME I 2.3.9\n\n"
INTERNAL_HOM_FIBRATIONS_START = b"% BEGIN ILLUSIE VOLUME I 2.3.10\n"
INTERNAL_HOM_FIBRATIONS_END = b"% END ILLUSIE VOLUME I 2.3.10\n\n"
MAPPING_PATH_FACTORIZATION_START = b"% BEGIN ILLUSIE VOLUME I 2.3.11\n"
MAPPING_PATH_FACTORIZATION_END = b"% END ILLUSIE VOLUME I 2.3.11\n\n"
RIGHT_FRACTIONS_KAN_START = b"% BEGIN ILLUSIE VOLUME I 2.3.12\n"
RIGHT_FRACTIONS_KAN_END = b"% END ILLUSIE VOLUME I 2.3.12\n\n"
RELATIVE_VARIANTS_START = b"% BEGIN ILLUSIE VOLUME I 2.3.13\n"
RELATIVE_VARIANTS_END = b"% END ILLUSIE VOLUME I 2.3.13\n\n"
SIMPLICIAL_RINGS_MODULES_START = b"% BEGIN ILLUSIE VOLUME I 3.0--3.1.1\n"
SIMPLICIAL_RINGS_MODULES_END = b"% END ILLUSIE VOLUME I 3.0--3.1.1\n\n"
SIMPLICIAL_MODULE_HOMOTOPY_START = b"% BEGIN ILLUSIE VOLUME I 3.1.2\n"
SIMPLICIAL_MODULE_HOMOTOPY_END = b"% END ILLUSIE VOLUME I 3.1.2\n\n"
SIMPLICIAL_SHUFFLE_ALGEBRA_START = b"% BEGIN ILLUSIE VOLUME I 3.1.3\n"
SIMPLICIAL_SHUFFLE_ALGEBRA_END = b"% END ILLUSIE VOLUME I 3.1.3\n\n"
SIMPLICIAL_MODULE_HOM_COMPLEX_START = b"% BEGIN ILLUSIE VOLUME I 3.1.4\n"
SIMPLICIAL_MODULE_HOM_COMPLEX_END = b"% END ILLUSIE VOLUME I 3.1.4\n\n"
SIMPLICIAL_MODULE_MAPPING_CYLINDER_START = b"% BEGIN ILLUSIE VOLUME I 3.1.5\n"
SIMPLICIAL_MODULE_MAPPING_CYLINDER_END = b"% END ILLUSIE VOLUME I 3.1.5\n\n"
SIMPLICIAL_MODULE_FIBRATIONS_START = b"% BEGIN ILLUSIE VOLUME I 3.1.6\n"
SIMPLICIAL_MODULE_FIBRATIONS_END = b"% END ILLUSIE VOLUME I 3.1.6\n\n"
SIMPLICIAL_MODULE_FRACTIONS_START = b"% BEGIN ILLUSIE VOLUME I 3.1.7--3.1.8.1\n"
SIMPLICIAL_MODULE_FRACTIONS_END = b"% END ILLUSIE VOLUME I 3.1.7--3.1.8.1\n\n"
SIMPLICIAL_MODULE_SUSPENSION_START = b"% BEGIN ILLUSIE VOLUME I 3.2.1--3.2.1.10\n"
SIMPLICIAL_MODULE_SUSPENSION_END = b"% END ILLUSIE VOLUME I 3.2.1--3.2.1.10\n\n"
SIMPLICIAL_MODULE_STABLE_EXT_START = b"% BEGIN ILLUSIE VOLUME I 3.2.1.11--3.2.1.20\n"
SIMPLICIAL_MODULE_STABLE_EXT_END = b"% END ILLUSIE VOLUME I 3.2.1.11--3.2.1.20\n\n"
SIMPLICIAL_MODULE_TRIANGLES_START = b"% BEGIN ILLUSIE VOLUME I 3.2.2--3.2.2.10\n"
SIMPLICIAL_MODULE_TRIANGLES_END = b"% END ILLUSIE VOLUME I 3.2.2--3.2.2.10\n\n"
BISIMPLICIAL_DERIVED_MODULES_START = b"% BEGIN ILLUSIE VOLUME I 3.3.1--3.3.5\n"
BISIMPLICIAL_DERIVED_MODULES_END = b"% END ILLUSIE VOLUME I 3.3.1--3.3.5\n\n"
DERIVED_NONADDITIVE_FUNCTORS_START = b"% BEGIN ILLUSIE VOLUME I 4--4.2.2.6\n"
DERIVED_NONADDITIVE_FUNCTORS_END = b"% END ILLUSIE VOLUME I 4--4.2.2.6\n\n"

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()

def identity(path: Path) -> dict:
    data = path.read_bytes()
    return {"bytes": len(data), "sha256": sha(data)}

def source_section(text: str, page: int) -> str:
    # The current source span ends at the end of printed page 16.
    # Do not retain obsolete mid-page cuts from earlier section checkpoints.
    return text

def write_source_lock(root: Path, edition: Path, authority: Path) -> None:
    authority_id = identity(authority)
    assert authority_id["sha256"] == AUTHORITY_SHA256, "authority lock mismatch"
    files, anchors_by_lane = [], {}
    for lane in ("fr_diplomatic", "fr_corrected", "en"):
        anchors = []
        for page in range(1, 17):
            relative = f"tex/volume_I/{lane}/ch1/{page:03d}_p{page:03d}.tex"
            path = edition / relative
            text = source_section(path.read_text(encoding="utf-8"), page)
            page_anchors = re.findall(r"\\hypertarget\{([^}]+)\}", text)
            anchors.extend(page_anchors)
            files.append({"path": relative, "printed_page": page,
                          "physical_page": page + 18, **identity(path),
                          "section_anchors": page_anchors})
        anchors_by_lane[lane] = anchors
    assert anchors_by_lane["fr_diplomatic"] == anchors_by_lane["fr_corrected"]
    assert anchors_by_lane["fr_corrected"] == anchors_by_lane["en"]
    assert len(set(anchors_by_lane["en"])) == len(anchors_by_lane["en"])
    result = {"schema": "illusie-volume-I-source-lock/v1",
              "authority": {"doi": "10.1007/BFb0059052", **authority_id},
              "files": files, "section_anchors": anchors_by_lane["en"]}
    (root / "illusie_volume_I/source-lock.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

def composition(root: Path) -> tuple[bytes, bytes, bytes]:
    source = (root / "simplicial.tex").read_bytes()
    first_snippet = b"\n\n".join(
        (root / "illusie_volume_I" / name).read_bytes().rstrip()
        for name in ("relative-homotopy.tex", "localization.tex")) + b"\n"
    homotopy_sheaves_snippet = (
        root / "illusie_volume_I/homotopy-sheaves.tex").read_bytes()
    whitehead_snippet = (
        root / "illusie_volume_I/whitehead-free-abelian.tex").read_bytes()
    simplicial_topos_snippet = (
        root / "illusie_volume_I/simplicial-topos.tex").read_bytes()
    homotopy_localization_snippet = (
        root / "illusie_volume_I/homotopy-localization.tex").read_bytes()
    mapping_cylinder_snippet = (
        root / "illusie_volume_I/mapping-cylinder.tex").read_bytes()
    left_fractions_snippet = (
        root / "illusie_volume_I/left-fractions.tex").read_bytes()
    local_lifting_snippet = (
        root / "illusie_volume_I/local-lifting.tex").read_bytes()
    local_fibrations_snippet = (
        root / "illusie_volume_I/local-fibrations.tex").read_bytes()
    simplicial_group_fibrations_snippet = (
        root / "illusie_volume_I/simplicial-group-fibrations.tex").read_bytes()
    internal_hom_fibrations_snippet = (
        root / "illusie_volume_I/internal-hom-fibrations.tex").read_bytes()
    mapping_path_factorization_snippet = (
        root / "illusie_volume_I/mapping-path-factorization.tex").read_bytes()
    right_fractions_kan_snippet = (
        root / "illusie_volume_I/right-fractions-kan.tex").read_bytes()
    relative_variants_snippet = (
        root / "illusie_volume_I/relative-variants.tex").read_bytes()
    simplicial_rings_modules_snippet = (
        root / "illusie_volume_I/simplicial-rings-modules.tex").read_bytes()
    simplicial_module_homotopy_snippet = (
        root / "illusie_volume_I/simplicial-module-homotopy.tex").read_bytes()
    simplicial_shuffle_algebra_snippet = (
        root / "illusie_volume_I/simplicial-shuffle-algebra.tex").read_bytes()
    simplicial_module_hom_complex_snippet = (
        root / "illusie_volume_I/simplicial-module-hom-complex.tex").read_bytes()
    simplicial_module_mapping_cylinder_snippet = (
        root / "illusie_volume_I/simplicial-module-mapping-cylinder.tex").read_bytes()
    simplicial_module_fibrations_snippet = (
        root / "illusie_volume_I/simplicial-module-fibrations.tex").read_bytes()
    simplicial_module_fractions_snippet = (
        root / "illusie_volume_I/simplicial-module-fractions.tex").read_bytes()
    simplicial_module_suspension_snippet = (
        root / "illusie_volume_I/simplicial-module-suspension.tex").read_bytes()
    simplicial_module_stable_ext_snippet = (
        root / "illusie_volume_I/simplicial-module-stable-ext.tex").read_bytes()
    simplicial_module_triangles_snippet = (
        root / "illusie_volume_I/simplicial-module-triangles.tex").read_bytes()
    bisimplicial_derived_modules_snippet = (
        root / "illusie_volume_I/bisimplicial-derived-modules.tex").read_bytes()
    derived_nonadditive_functors_snippet = (
        root / "illusie_volume_I/derived-nonadditive-functors.tex").read_bytes()
    assert source.count(START) == source.count(END) == 1, "composition markers not unique"
    assert source.count(HOMOTOPY_SHEAVES_START) == 1
    assert source.count(HOMOTOPY_SHEAVES_END) == 1
    assert source.count(WHITEHEAD_START) == 1
    assert source.count(WHITEHEAD_END) == 1
    assert source.count(SIMPLICIAL_TOPOS_START) == 1
    assert source.count(SIMPLICIAL_TOPOS_END) == 1
    assert source.count(HOMOTOPY_LOCALIZATION_START) == 1
    assert source.count(HOMOTOPY_LOCALIZATION_END) == 1
    assert source.count(MAPPING_CYLINDER_START) == 1
    assert source.count(MAPPING_CYLINDER_END) == 1
    assert source.count(LEFT_FRACTIONS_START) == 1
    assert source.count(LEFT_FRACTIONS_END) == 1
    assert source.count(LOCAL_LIFTING_START) == 1
    assert source.count(LOCAL_LIFTING_END) == 1
    assert source.count(LOCAL_FIBRATIONS_START) == 1
    assert source.count(LOCAL_FIBRATIONS_END) == 1
    assert source.count(SIMPLICIAL_GROUP_FIBRATIONS_START) == 1
    assert source.count(SIMPLICIAL_GROUP_FIBRATIONS_END) == 1
    assert source.count(INTERNAL_HOM_FIBRATIONS_START) == 1
    assert source.count(INTERNAL_HOM_FIBRATIONS_END) == 1
    assert source.count(MAPPING_PATH_FACTORIZATION_START) == 1
    assert source.count(MAPPING_PATH_FACTORIZATION_END) == 1
    assert source.count(RIGHT_FRACTIONS_KAN_START) == 1
    assert source.count(RIGHT_FRACTIONS_KAN_END) == 1
    assert source.count(RELATIVE_VARIANTS_START) == 1
    assert source.count(RELATIVE_VARIANTS_END) == 1
    assert source.count(SIMPLICIAL_RINGS_MODULES_START) == 1
    assert source.count(SIMPLICIAL_RINGS_MODULES_END) == 1
    assert source.count(SIMPLICIAL_MODULE_HOMOTOPY_START) == 1
    assert source.count(SIMPLICIAL_MODULE_HOMOTOPY_END) == 1
    assert source.count(SIMPLICIAL_SHUFFLE_ALGEBRA_START) == 1
    assert source.count(SIMPLICIAL_SHUFFLE_ALGEBRA_END) == 1
    assert source.count(SIMPLICIAL_MODULE_HOM_COMPLEX_START) == 1
    assert source.count(SIMPLICIAL_MODULE_HOM_COMPLEX_END) == 1
    assert source.count(SIMPLICIAL_MODULE_MAPPING_CYLINDER_START) == 1
    assert source.count(SIMPLICIAL_MODULE_MAPPING_CYLINDER_END) == 1
    assert source.count(SIMPLICIAL_MODULE_FIBRATIONS_START) == 1
    assert source.count(SIMPLICIAL_MODULE_FIBRATIONS_END) == 1
    assert source.count(SIMPLICIAL_MODULE_FRACTIONS_START) == 1
    assert source.count(SIMPLICIAL_MODULE_FRACTIONS_END) == 1
    assert source.count(SIMPLICIAL_MODULE_SUSPENSION_START) == 1
    assert source.count(SIMPLICIAL_MODULE_SUSPENSION_END) == 1
    assert source.count(SIMPLICIAL_MODULE_STABLE_EXT_START) == 1
    assert source.count(SIMPLICIAL_MODULE_STABLE_EXT_END) == 1
    assert source.count(SIMPLICIAL_MODULE_TRIANGLES_START) == 1
    assert source.count(SIMPLICIAL_MODULE_TRIANGLES_END) == 1
    assert source.count(BISIMPLICIAL_DERIVED_MODULES_START) == 1
    assert source.count(BISIMPLICIAL_DERIVED_MODULES_END) == 1
    assert source.count(DERIVED_NONADDITIVE_FUNCTORS_START) == 1
    assert source.count(DERIVED_NONADDITIVE_FUNCTORS_END) == 1
    before, rest = source.split(START)
    inserted, after = rest.split(END)
    assert inserted == first_snippet, "first root insertion differs from reviewed snippets"
    without_first = before + after
    before, rest = without_first.split(HOMOTOPY_SHEAVES_START)
    inserted, after = rest.split(HOMOTOPY_SHEAVES_END)
    assert inserted == homotopy_sheaves_snippet, (
        "homotopy-sheaf root insertion differs from reviewed snippet")
    without_homotopy_sheaves = before + after
    before, rest = without_homotopy_sheaves.split(WHITEHEAD_START)
    inserted, after = rest.split(WHITEHEAD_END)
    assert inserted == whitehead_snippet, (
        "Whitehead root insertion differs from reviewed snippet")
    without_whitehead = before + after
    before, rest = without_whitehead.split(SIMPLICIAL_TOPOS_START)
    inserted, after = rest.split(SIMPLICIAL_TOPOS_END)
    assert inserted == simplicial_topos_snippet, (
        "simplicial-topos root insertion differs from reviewed snippet")
    without_simplicial_topos = before + after
    before, rest = without_simplicial_topos.split(HOMOTOPY_LOCALIZATION_START)
    inserted, after = rest.split(HOMOTOPY_LOCALIZATION_END)
    assert inserted == homotopy_localization_snippet, (
        "homotopy-localization root insertion differs from reviewed snippet")
    without_homotopy_localization = before + after
    before, rest = without_homotopy_localization.split(MAPPING_CYLINDER_START)
    inserted, after = rest.split(MAPPING_CYLINDER_END)
    assert inserted == mapping_cylinder_snippet, (
        "mapping-cylinder root insertion differs from reviewed snippet")
    without_mapping_cylinder = before + after
    before, rest = without_mapping_cylinder.split(LEFT_FRACTIONS_START)
    inserted, after = rest.split(LEFT_FRACTIONS_END)
    assert inserted == left_fractions_snippet, (
        "left-fractions root insertion differs from reviewed snippet")
    without_left_fractions = before + after
    before, rest = without_left_fractions.split(LOCAL_LIFTING_START)
    inserted, after = rest.split(LOCAL_LIFTING_END)
    assert inserted == local_lifting_snippet, (
        "local-lifting root insertion differs from reviewed snippet")
    without_local_lifting = before + after
    before, rest = without_local_lifting.split(LOCAL_FIBRATIONS_START)
    inserted, after = rest.split(LOCAL_FIBRATIONS_END)
    assert inserted == local_fibrations_snippet, (
        "local-fibrations root insertion differs from reviewed snippet")
    without_local_fibrations = before + after
    before, rest = without_local_fibrations.split(SIMPLICIAL_GROUP_FIBRATIONS_START)
    inserted, after = rest.split(SIMPLICIAL_GROUP_FIBRATIONS_END)
    assert inserted == simplicial_group_fibrations_snippet, (
        "simplicial-group-fibrations root insertion differs from reviewed snippet")
    without_simplicial_group_fibrations = before + after
    before, rest = without_simplicial_group_fibrations.split(
        INTERNAL_HOM_FIBRATIONS_START)
    inserted, after = rest.split(INTERNAL_HOM_FIBRATIONS_END)
    assert inserted == internal_hom_fibrations_snippet, (
        "internal-hom-fibrations root insertion differs from reviewed snippet")
    without_internal_hom_fibrations = before + after
    before, rest = without_internal_hom_fibrations.split(
        MAPPING_PATH_FACTORIZATION_START)
    inserted, after = rest.split(MAPPING_PATH_FACTORIZATION_END)
    assert inserted == mapping_path_factorization_snippet, (
        "mapping-path-factorization root insertion differs from reviewed snippet")
    without_mapping_path_factorization = before + after
    before, rest = without_mapping_path_factorization.split(
        RIGHT_FRACTIONS_KAN_START)
    inserted, after = rest.split(RIGHT_FRACTIONS_KAN_END)
    assert inserted == right_fractions_kan_snippet, (
        "right-fractions-kan root insertion differs from reviewed snippet")
    without_right_fractions_kan = before + after
    before, rest = without_right_fractions_kan.split(RELATIVE_VARIANTS_START)
    inserted, after = rest.split(RELATIVE_VARIANTS_END)
    assert inserted == relative_variants_snippet, (
        "relative-variants root insertion differs from reviewed snippet")
    without_relative_variants = before + after
    before, rest = without_relative_variants.split(
        SIMPLICIAL_RINGS_MODULES_START)
    inserted, after = rest.split(SIMPLICIAL_RINGS_MODULES_END)
    assert inserted == simplicial_rings_modules_snippet, (
        "simplicial-rings-modules root insertion differs from reviewed snippet")
    without_simplicial_rings_modules = before + after
    before, rest = without_simplicial_rings_modules.split(
        SIMPLICIAL_MODULE_HOMOTOPY_START)
    inserted, after = rest.split(SIMPLICIAL_MODULE_HOMOTOPY_END)
    assert inserted == simplicial_module_homotopy_snippet, (
        "simplicial-module-homotopy root insertion differs from reviewed snippet")
    without_simplicial_module_homotopy = before + after
    before, rest = without_simplicial_module_homotopy.split(
        SIMPLICIAL_SHUFFLE_ALGEBRA_START)
    inserted, after = rest.split(SIMPLICIAL_SHUFFLE_ALGEBRA_END)
    assert inserted == simplicial_shuffle_algebra_snippet, (
        "simplicial-shuffle-algebra root insertion differs from reviewed snippet")
    without_simplicial_shuffle_algebra = before + after
    before, rest = without_simplicial_shuffle_algebra.split(
        SIMPLICIAL_MODULE_HOM_COMPLEX_START)
    inserted, after = rest.split(SIMPLICIAL_MODULE_HOM_COMPLEX_END)
    assert inserted == simplicial_module_hom_complex_snippet, (
        "simplicial-module-hom-complex root insertion differs from reviewed snippet")
    without_simplicial_module_hom_complex = before + after
    before, rest = without_simplicial_module_hom_complex.split(
        SIMPLICIAL_MODULE_MAPPING_CYLINDER_START)
    inserted, after = rest.split(SIMPLICIAL_MODULE_MAPPING_CYLINDER_END)
    assert inserted == simplicial_module_mapping_cylinder_snippet, (
        "simplicial-module-mapping-cylinder root insertion differs from reviewed snippet")
    without_simplicial_module_mapping_cylinder = before + after
    before, rest = without_simplicial_module_mapping_cylinder.split(
        SIMPLICIAL_MODULE_FIBRATIONS_START)
    inserted, after = rest.split(SIMPLICIAL_MODULE_FIBRATIONS_END)
    assert inserted == simplicial_module_fibrations_snippet, (
        "simplicial-module-fibrations root insertion differs from reviewed snippet")
    without_simplicial_module_fibrations = before + after
    before, rest = without_simplicial_module_fibrations.split(
        SIMPLICIAL_MODULE_FRACTIONS_START)
    inserted, after = rest.split(SIMPLICIAL_MODULE_FRACTIONS_END)
    assert inserted == simplicial_module_fractions_snippet, (
        "simplicial-module-fractions root insertion differs from reviewed snippet")
    without_simplicial_module_fractions = before + after
    before, rest = without_simplicial_module_fractions.split(
        SIMPLICIAL_MODULE_SUSPENSION_START)
    inserted, after = rest.split(SIMPLICIAL_MODULE_SUSPENSION_END)
    assert inserted == simplicial_module_suspension_snippet, (
        "simplicial-module-suspension root insertion differs from reviewed snippet")
    without_simplicial_module_suspension = before + after
    before, rest = without_simplicial_module_suspension.split(
        SIMPLICIAL_MODULE_STABLE_EXT_START)
    inserted, after = rest.split(SIMPLICIAL_MODULE_STABLE_EXT_END)
    assert inserted == simplicial_module_stable_ext_snippet, (
        "simplicial-module-stable-ext root insertion differs from reviewed snippet")
    without_simplicial_module_stable_ext = before + after
    before, rest = without_simplicial_module_stable_ext.split(
        SIMPLICIAL_MODULE_TRIANGLES_START)
    inserted, after = rest.split(SIMPLICIAL_MODULE_TRIANGLES_END)
    assert inserted == simplicial_module_triangles_snippet, (
        "simplicial-module-triangles root insertion differs from reviewed snippet")
    without_simplicial_module_triangles = before + after
    before, rest = without_simplicial_module_triangles.split(
        BISIMPLICIAL_DERIVED_MODULES_START)
    inserted, after = rest.split(BISIMPLICIAL_DERIVED_MODULES_END)
    assert inserted == bisimplicial_derived_modules_snippet, (
        "bisimplicial-derived-modules root insertion differs from reviewed snippet")
    without_bisimplicial_derived_modules = before + after
    before, rest = without_bisimplicial_derived_modules.split(
        DERIVED_NONADDITIVE_FUNCTORS_START)
    inserted, after = rest.split(DERIVED_NONADDITIVE_FUNCTORS_END)
    assert inserted == derived_nonadditive_functors_snippet, (
        "derived-nonadditive-functors root insertion differs from reviewed snippet")
    preimage = before + after
    assert sha(preimage) == BASE_SHA256, (
        "changes outside the bounded insertion", sha(preimage), BASE_SHA256)
    snippet = (first_snippet + b"\n" + homotopy_sheaves_snippet +
               whitehead_snippet + simplicial_topos_snippet +
               homotopy_localization_snippet + mapping_cylinder_snippet +
               left_fractions_snippet + local_lifting_snippet +
               local_fibrations_snippet + simplicial_group_fibrations_snippet +
               internal_hom_fibrations_snippet + mapping_path_factorization_snippet +
               right_fractions_kan_snippet + relative_variants_snippet +
               simplicial_rings_modules_snippet +
                simplicial_module_homotopy_snippet +
                simplicial_shuffle_algebra_snippet +
                simplicial_module_hom_complex_snippet +
                simplicial_module_mapping_cylinder_snippet +
                simplicial_module_fibrations_snippet +
                simplicial_module_fractions_snippet +
                simplicial_module_suspension_snippet +
                 simplicial_module_stable_ext_snippet +
                 simplicial_module_triangles_snippet +
                 bisimplicial_derived_modules_snippet +
                 derived_nonadditive_functors_snippet)
    return source, snippet, preimage

def validate(root: Path) -> dict:
    dossier = root / "illusie_volume_I"
    source, snippet, preimage = composition(root)
    mapping = json.loads((dossier / "map.json").read_text(encoding="utf-8"))
    lock = json.loads((dossier / "source-lock.json").read_text(encoding="utf-8"))
    mapped = list(mapping["structural_anchors"])
    for row in mapping["decisions"]:
        prefix = row.get("anchor_prefix", mapping["anchor_prefix"])
        mapped.extend(prefix + suffix for suffix in row["anchors"])
    assert len(mapped) == len(set(mapped)), "duplicate source disposition"
    assert set(mapped) == set(lock["section_anchors"]), "source coverage gap or surplus"
    assert lock["authority"]["sha256"] == AUTHORITY_SHA256
    tags = dict(line.split(",", 1) for line in
                (root / "tags/tags").read_text(encoding="utf-8").splitlines()
                if line and not line.startswith("#") and "," in line)
    local_labels = re.findall(rb"\\label\{([^}]+)\}", snippet)
    bad_controls = [
        (offset, byte)
        for offset, byte in enumerate(snippet)
        if byte < 0x20 and byte not in (0x09, 0x0A, 0x0D)
    ]
    assert not bad_controls, ("forbidden control bytes in composed snippets",
                              bad_controls[:20])
    assert len(local_labels) == len(set(local_labels)) == 198
    assert b"section-illusie-I-homotopy-sheaves" in local_labels
    assert b"lemma-illusie-I-homotopy-sheaves-colimits-pullback" in local_labels
    assert b"section-illusie-I-whitehead-free-abelian" in local_labels
    assert b"definition-illusie-I-n-equivalence" in local_labels
    assert b"lemma-illusie-I-relative-hurewicz-free-abelian" in local_labels
    assert b"lemma-illusie-I-local-filtered-colimit" in local_labels
    assert b"lemma-illusie-I-local-finite-type-approximation" in local_labels
    assert b"lemma-illusie-I-local-colimit-free-modules" in local_labels
    assert b"theorem-illusie-I-free-abelian-n-equivalence" in local_labels
    assert b"corollary-illusie-I-free-abelian-equivalence" in local_labels
    assert b"section-illusie-I-simplicial-topos" in local_labels
    assert b"lemma-illusie-I-simplicial-sheaves-topos" in local_labels
    assert b"lemma-illusie-I-simplicial-topos-morphism" in local_labels
    assert b"section-illusie-I-homotopy-localization" in local_labels
    assert b"lemma-illusie-I-homotopy-category-localization" in local_labels
    assert b"corollary-illusie-I-localization-in-stages" in local_labels
    assert b"section-illusie-I-mapping-cylinder" in local_labels
    assert b"lemma-illusie-I-mapping-cylinder-factorization" in local_labels
    assert b"section-illusie-I-left-fractions" in local_labels
    assert b"lemma-illusie-I-simplicial-gluing" in local_labels
    assert b"theorem-illusie-I-left-fractions" in local_labels
    assert b"section-illusie-I-local-lifting" in local_labels
    assert b"definition-illusie-I-finitely-weakly-saturated" in local_labels
    assert b"lemma-illusie-I-strict-anodyne-pushout-product" in local_labels
    assert b"definition-illusie-I-local-lifting" in local_labels
    assert b"lemma-illusie-I-local-lifting-saturation" in local_labels
    assert b"section-illusie-I-local-fibrations" in local_labels
    assert b"definition-illusie-I-local-kan-fibration" in local_labels
    assert b"lemma-illusie-I-local-kan-stability" in local_labels
    assert b"lemma-illusie-I-ex-infinity-simplicial-sets" in local_labels
    assert b"proposition-illusie-I-ex-infinity-sheaves" in local_labels
    assert b"section-illusie-I-simplicial-group-fibrations" in local_labels
    assert b"lemma-illusie-I-moore-epimorphisms" in local_labels
    assert b"proposition-illusie-I-simplicial-group-fibration-criterion" in local_labels
    assert b"proposition-illusie-I-simplicial-group-fibrant-equivalence" in local_labels
    assert b"proposition-illusie-I-fibrant-equivalence-base-change" in local_labels
    assert b"section-illusie-I-internal-hom-fibrations" in local_labels
    assert b"proposition-illusie-I-relative-internal-hom-fibration" in local_labels
    assert b"corollary-illusie-I-internal-hom-preserves-fibrations" in local_labels
    assert b"corollary-illusie-I-internal-hom-restriction-fibration" in local_labels
    assert b"section-illusie-I-mapping-path-factorization" in local_labels
    assert b"proposition-illusie-I-mapping-path-factorization" in local_labels
    assert b"section-illusie-I-right-fractions-kan" in local_labels
    assert b"theorem-illusie-I-right-fractions-kan" in local_labels
    assert b"corollary-illusie-I-kan-localization-equivalence" in local_labels
    assert b"section-illusie-I-relative-variants" in local_labels
    assert b"lemma-illusie-I-relative-homotopy-localization" in local_labels
    assert b"lemma-illusie-I-relative-mapping-cylinder-factorization" in local_labels
    assert b"theorem-illusie-I-relative-left-fractions" in local_labels
    assert b"definition-illusie-I-relative-diagram-mapping-object" in local_labels
    assert b"proposition-illusie-I-relative-diagram-fibration" in local_labels
    assert b"proposition-illusie-I-relative-mapping-path-factorization" in local_labels
    assert b"proposition-illusie-I-relative-fibrant-replacement" in local_labels
    assert b"theorem-illusie-I-relative-right-fractions" in local_labels
    assert b"section-illusie-I-simplicial-rings-modules" in local_labels
    assert b"definition-illusie-I-simplicial-rings-modules" in local_labels
    assert b"lemma-illusie-I-simplicial-module-closed" in local_labels
    assert b"lemma-illusie-I-simplicial-algebra-mapping-objects" in local_labels
    assert b"section-illusie-I-simplicial-module-homotopy" in local_labels
    assert b"lemma-illusie-I-variable-ring-modules" in local_labels
    assert b"definition-illusie-I-module-homotopy" in local_labels
    assert b"lemma-illusie-I-module-homotopy-classes" in local_labels
    assert b"lemma-illusie-I-module-homotopy-localization" in local_labels
    assert b"definition-illusie-I-algebra-homotopy" in local_labels
    assert b"lemma-illusie-I-algebra-homotopy-localization" in local_labels
    assert b"section-illusie-I-simplicial-shuffle-algebra" in local_labels
    assert b"definition-illusie-I-shuffle-tensor-map" in local_labels
    assert b"theorem-illusie-I-simplicial-shuffle-algebra" in local_labels
    assert b"lemma-illusie-I-simplicial-shuffle-divided-powers" in local_labels
    assert b"corollary-illusie-I-simplicial-homology-algebra" in local_labels
    assert b"lemma-illusie-I-simplicial-shuffle-module" in local_labels
    assert b"section-illusie-I-simplicial-module-hom-complex" in local_labels
    assert b"definition-illusie-I-homological-hom-complex" in local_labels
    assert b"lemma-illusie-I-associated-tensor-homotopy-equivalence" in local_labels
    assert b"theorem-illusie-I-simplicial-hom-comparison" in local_labels
    assert b"corollary-illusie-I-global-simplicial-hom-comparison" in local_labels
    assert b"section-illusie-I-simplicial-module-mapping-cylinder" in local_labels
    assert b"lemma-illusie-I-simplicial-module-mapping-cylinder" in local_labels
    assert b"section-illusie-I-simplicial-module-fibrations" in local_labels
    assert b"definition-illusie-I-simplicial-module-fibration" in local_labels
    assert b"proposition-illusie-I-simplicial-module-fibration-criterion" in local_labels
    assert b"proposition-illusie-I-simplicial-module-fibration-factorization" in local_labels
    assert b"section-illusie-I-simplicial-module-fractions" in local_labels
    assert b"lemma-illusie-I-simplicial-module-quasi-isomorphism-pushout" in local_labels
    assert b"lemma-illusie-I-simplicial-module-quasi-isomorphism-pullback" in local_labels
    assert b"theorem-illusie-I-simplicial-module-algebra-fractions" in local_labels
    assert b"section-illusie-I-simplicial-module-suspension" in local_labels
    assert b"lemma-illusie-I-reduced-interval-circle" in local_labels
    assert b"lemma-illusie-I-simplicial-module-cone-suspension" in local_labels
    assert b"lemma-illusie-I-simplicial-module-path-loop" in local_labels
    assert b"lemma-illusie-I-cone-path-adjunctions" in local_labels
    assert b"lemma-illusie-I-suspension-loop-comparison" in local_labels
    assert b"corollary-illusie-I-suspension-loop-quasi-isomorphisms" in local_labels
    assert b"section-illusie-I-simplicial-module-stable-ext" in local_labels
    assert b"lemma-illusie-I-derived-suspension-loop" in local_labels
    assert b"definition-illusie-I-stable-ext" in local_labels
    assert b"lemma-illusie-I-stable-ext-suspension-loop-shifts" in local_labels
    assert b"proposition-illusie-I-stable-ext-derived-comparison" in local_labels
    assert b"lemma-illusie-I-derived-free-module-adjunction" in local_labels
    assert b"definition-illusie-I-mixed-hom-complex" in local_labels
    assert b"lemma-illusie-I-mixed-hom-suspension" in local_labels
    assert b"theorem-illusie-I-hypercover-stable-ext" in local_labels
    assert b"section-illusie-I-simplicial-module-triangles" in local_labels
    assert b"lemma-illusie-I-simplicial-module-mapping-cone" in local_labels
    assert b"lemma-illusie-I-simplicial-module-mapping-fibre" in local_labels
    assert b"proposition-illusie-I-normalization-cone-triangle" in local_labels
    assert b"proposition-illusie-I-normalization-detects-distinguished-triangles" in local_labels
    assert b"corollary-illusie-I-distinguished-triangle-homotopy-sequence" in local_labels
    assert b"lemma-illusie-I-simplicial-module-cone-rotation" in local_labels
    assert b"corollary-illusie-I-simplicial-module-distinguished-rotation" in local_labels
    assert b"lemma-illusie-I-nullhomotopy-cone-fibre-factorization" in local_labels
    assert b"proposition-illusie-I-distinguished-triangle-stable-ext-sequences" in local_labels
    assert b"section-illusie-I-simplicial-module-extension-classes" in local_labels
    assert b"proposition-illusie-I-simplicial-extension-triangle-class" in local_labels
    assert b"lemma-illusie-I-suspension-loop-extension-signs" in local_labels
    assert b"lemma-illusie-I-extension-class-vanishing-after-replacement" in local_labels
    assert b"theorem-illusie-I-stable-ext-one-extension-presentations" in local_labels
    assert b"section-illusie-I-true-triangles" in local_labels
    assert b"definition-illusie-I-true-triangle-category" in local_labels
    assert b"proposition-illusie-I-true-triangle-functor" in local_labels
    assert b"section-illusie-I-bisimplicial-derived-modules" in local_labels
    assert b"lemma-illusie-I-bisimplicial-module-cones-diagonal" in local_labels
    assert b"proposition-illusie-I-bisimplicial-module-localizations" in local_labels
    assert b"proposition-illusie-I-bisimplicial-dold-kan-localizations" in local_labels
    assert b"lemma-illusie-I-flat-simplicial-tensor-quasi-isomorphism" in local_labels
    assert b"proposition-illusie-I-bisimplicial-derived-tensor-localization" in local_labels
    assert b"theorem-illusie-I-simplicial-derived-tensor" in local_labels
    assert b"proposition-illusie-I-simplicial-derived-tensor-exact" in local_labels
    assert b"proposition-illusie-I-constant-ring-derived-tensor-comparison" in local_labels
    assert b"proposition-illusie-I-simplicial-vertical-tor-spectral-sequence" in local_labels
    assert b"proposition-illusie-I-simplicial-shuffle-tensor-homology" in local_labels
    assert b"definition-illusie-I-special-simplicial-module" in local_labels
    assert b"lemma-illusie-I-special-simplicial-module-kunneth" in local_labels
    assert b"lemma-illusie-I-functorial-special-simplicial-resolution" in local_labels
    assert b"theorem-illusie-I-simplicial-eilenberg-moore-tor-spectral-sequence" in local_labels
    assert b"proposition-illusie-I-simplicial-derived-tensor-spectral-sequence-properties" in local_labels
    assert b"theorem-illusie-I-simplicial-derived-extension-of-scalars" in local_labels
    assert b"proposition-illusie-I-simplicial-derived-extension-true-triangles" in local_labels
    assert b"proposition-illusie-I-simplicial-derived-extension-stable-ext-adjunction" in local_labels
    assert b"corollary-illusie-I-simplicial-derived-equivalence-quasi-isomorphic-rings" in local_labels
    assert b"proposition-illusie-I-simplicial-derived-extension-transitivity" in local_labels
    assert b"lemma-illusie-I-simplicial-algebra-free-resolution" in local_labels
    assert b"theorem-illusie-I-simplicial-derived-tensor-algebras" in local_labels
    assert b"section-illusie-I-derived-nonadditive-functors" in local_labels
    assert b"definition-illusie-I-second-quadrant-boundary-embedding" in local_labels
    assert b"lemma-illusie-I-second-quadrant-boundary-cohomology" in local_labels
    assert b"proposition-illusie-I-second-quadrant-derived-retraction" in local_labels
    assert b"proposition-illusie-I-mixed-dold-kan-localization" in local_labels
    assert b"definition-illusie-I-nonadditive-complex-extension" in local_labels
    assert b"lemma-illusie-I-nonadditive-extension-amplitude" in local_labels
    assert b"proposition-illusie-I-nonadditive-extension-homotopy" in local_labels
    assert b"proposition-illusie-I-nonadditive-extension-composition" in local_labels
    assert b"remark-illusie-I-nonadditive-extension-composition-failure" in local_labels
    assert b"theorem-illusie-I-local-lazard" in local_labels
    assert b"lemma-illusie-I-flat-local-factorization-finite-free" in local_labels
    assert b"proposition-illusie-I-acyclic-flat-complex-local-colimit" in local_labels
    assert b"lemma-illusie-I-nonadditive-flat-quasi-isomorphism" in local_labels
    assert b"theorem-illusie-I-nonadditive-left-derived-functor" in local_labels
    assert b"proposition-illusie-I-derived-nonadditive-local-colimits" in local_labels
    assert b"proposition-illusie-I-derived-nonadditive-amplitude" in local_labels
    assert b"corollary-illusie-I-derived-homogeneous-powers-amplitude" in local_labels
    assert b"proposition-illusie-I-mixed-normalization-product" in local_labels
    assert b"proposition-illusie-I-derived-homogeneous-power-products" in local_labels
    assert b"definition-illusie-I-relative-koszul-complexes" in local_labels
    assert b"lemma-illusie-I-relative-koszul-functoriality" in local_labels
    assert b"definition-illusie-I-koszul-complex-to-ring" in local_labels
    assert b"lemma-illusie-I-koszul-complex-base-change" in local_labels
    assert b"definition-illusie-I-koszul-morphisms-ideals" in local_labels
    assert (
        b"lemma-illusie-I-symmetric-algebra-koszul-epimorphism"
        in local_labels)
    assert b"proposition-illusie-I-koszul-ideal-structure" in local_labels
    assert b"lemma-illusie-I-koszul-ideal-base-change" in local_labels
    assert b"proposition-illusie-I-relative-koszul-duality-tensor" in local_labels
    assert b"theorem-illusie-I-flat-koszul-resolutions" in local_labels
    assert b"corollary-illusie-I-flat-koszul-exact-sequences" in local_labels
    assert b"theorem-illusie-I-derived-homogeneous-power-decalage" in local_labels
    assert b"lemma-illusie-I-tensor-resolution-boundary-sign" in local_labels
    assert b"proposition-illusie-I-flat-symmetric-algebra-cotangent" in local_labels
    assert b"corollary-illusie-I-simplicial-flat-symmetric-algebra-cotangent" in local_labels
    assert b"theorem-illusie-I-simplicial-cotangent-homotopy-invariance" in local_labels
    assert b"corollary-illusie-I-simplicial-differentials-quasi-isomorphic-base-change" in local_labels
    assert b"proposition-illusie-I-simplicial-cotangent-left-derived-functor" in local_labels
    assert b"theorem-illusie-I-simplicial-cotangent-derived-dual-numbers" in local_labels
    assert b"definition-illusie-I-simplicial-cotangent-transitivity-sequence" in local_labels
    assert b"theorem-illusie-I-simplicial-cotangent-transitivity" in local_labels
    assert b"corollary-illusie-I-simplicial-cotangent-transitivity-homotopy-invariance" in local_labels
    assert b"corollary-illusie-I-simplicial-cotangent-transitivity-differentials" in local_labels
    assert b"theorem-illusie-I-simplicial-cotangent-homotopy-pushout-base-change" in local_labels
    assert b"corollary-illusie-I-simplicial-cotangent-base-change-tor-criteria" in local_labels
    assert b"corollary-illusie-I-cotangent-base-change-ringed-topoi" in local_labels
    for row in mapping["decisions"]:
        assert len(row["tags"]) == len(row["labels"]), row["id"]
        for tag, label in zip(row["tags"], row["labels"]):
            assert tags.get(tag) == label, f"unverified tag mapping {tag}: {label}"
            parts = label.split("-")
            target = None
            raw_label = ""
            for cut in range(len(parts), 0, -1):
                candidate = root / ("-".join(parts[:cut]) + ".tex")
                if candidate.exists():
                    target = candidate.read_bytes()
                    raw_label = "-".join(parts[cut:])
                    break
            assert target is not None and raw_label, label
            assert target.count((r"\label{" + raw_label + "}").encode()) == 1, label
        for label in row.get("local_labels", []):
            assert label.encode() in local_labels, label
    effective = ["simplicial-" + label.decode() for label in local_labels]
    assert not set(effective) & set(tags.values()), "local label has permanent tag"
    for label in local_labels:
        assert source.count(b"\\label{" + label + b"}") == 1
    # References within the inserted text must resolve either in the live
    # chapter or to a permanent cross-chapter label in the tag table.
    tagged_labels = set(tags.values())
    for label in re.findall(rb"\\ref\{([^}]+)\}", snippet):
        if source.count(b"\\label{" + label + b"}") == 1:
            continue
        assert label.decode() in tagged_labels, label
    stack = []
    for token in re.finditer(rb"\\(begin|end)\{([^}]+)\}", snippet):
        kind, environment = token.group(1), token.group(2)
        if kind == b"begin":
            stack.append(environment)
        else:
            assert stack and stack.pop() == environment, (
                "unbalanced environment", environment)
    assert not stack, ("unclosed environments", stack)
    check = json.loads((dossier / "check.json").read_text(encoding="utf-8"))
    for key, data in (("source_postimage", source), ("snippet", snippet),
                      ("source_preimage", preimage)):
        assert check[key] == {"bytes": len(data), "sha256": sha(data)}, key
    pending = mapping["completion"]["pending_decisions"]
    assert all(item in {row["id"] for row in mapping["decisions"]} for item in pending)
    return {"status": "PASS", "scope": "inventory, labels, and composition only",
            "mathematical_dispositions_complete": not pending,
            "pending_decisions": pending, "source_anchors": len(mapped),
            "decisions": len(mapping["decisions"]), "local_labels": effective,
            "source_preimage": preimage,
            "current_source_sha256": sha(source)}

def write_check(root: Path) -> None:
    source, snippet, preimage = composition(root)
    check = {"schema": "illusie-volume-I-composition/v1",
             "base_commit": "f73b18165c7162b8386de06cc3c50bd4ced745b6",
             "source": "simplicial.tex", "official_tags_assigned": [],
             "fragments": ["relative-homotopy.tex", "localization.tex",
                           "homotopy-sheaves.tex",
                           "whitehead-free-abelian.tex",
                           "simplicial-topos.tex",
                           "homotopy-localization.tex",
                           "mapping-cylinder.tex",
                           "left-fractions.tex",
                           "local-lifting.tex",
                           "local-fibrations.tex",
                           "simplicial-group-fibrations.tex",
                           "internal-hom-fibrations.tex",
                           "mapping-path-factorization.tex",
                           "right-fractions-kan.tex",
                           "relative-variants.tex",
                           "simplicial-rings-modules.tex",
                           "simplicial-module-homotopy.tex",
                           "simplicial-shuffle-algebra.tex",
                           "simplicial-module-hom-complex.tex",
                           "simplicial-module-mapping-cylinder.tex",
                           "simplicial-module-fibrations.tex",
                           "simplicial-module-fractions.tex",
                           "simplicial-module-suspension.tex",
                           "simplicial-module-stable-ext.tex",
                           "simplicial-module-triangles.tex",
                           "bisimplicial-derived-modules.tex",
                           "derived-nonadditive-functors.tex"],
             "source_postimage": {"bytes": len(source), "sha256": sha(source)},
             "snippet": {"bytes": len(snippet), "sha256": sha(snippet)},
             "source_preimage": {"bytes": len(preimage), "sha256": sha(preimage)}}
    (root / "illusie_volume_I/check.json").write_text(
        json.dumps(check, indent=2) + "\n", encoding="utf-8", newline="\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--edition-root", type=Path)
    parser.add_argument("--authority", type=Path)
    parser.add_argument("--write-check", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    if args.edition_root:
        if not args.authority:
            parser.error("--authority is required with --edition-root")
        write_source_lock(root, args.edition_root, args.authority)
    if args.write_check:
        write_check(root)
    result = validate(root)
    result.pop("source_preimage")
    print(json.dumps(result, indent=2))
