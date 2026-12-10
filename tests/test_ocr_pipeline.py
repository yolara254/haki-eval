from PIL import Image

from haki_eval.ocr_baseline import VARIANTS, make_variants


def test_ocr_variant_generator_returns_expected_deterministic_profiles():
    master = Image.new("RGB", (300, 400), "white")
    variants = make_variants(master)
    assert set(variants) == set(VARIANTS)
    assert all(image.size == master.size for image in variants.values())
    assert variants["clean"].mode == "RGB"
    assert variants["grayscale"].mode == "RGB"


def test_ocr_variant_generator_handles_small_images():
    master = Image.new("RGB", (1, 1), "white")
    variants = make_variants(master)
    assert all(image.size == (1, 1) for image in variants.values())
