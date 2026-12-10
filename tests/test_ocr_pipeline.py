from PIL import Image

from scripts.run_ocr_baseline import make_variants


def test_ocr_variant_generator_returns_expected_deterministic_profiles():
    master = Image.new("RGB", (300, 400), "white")
    variants = make_variants(master)
    assert set(variants) == {"clean", "grayscale", "blur", "skew_1_5deg", "downsample_50pct"}
    assert all(image.size == master.size for image in variants.values())
    assert variants["clean"].mode == "RGB"
