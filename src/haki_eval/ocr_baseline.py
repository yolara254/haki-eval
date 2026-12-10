"""Synthetic OCR smoke-test runner for HAKI-EVAL.

Outputs are generated under evaluation/ocr_runs. This is a pipeline check, not a
validated or representative OCR benchmark.
"""
from __future__ import annotations

import json
import shutil
import subprocess
from io import BytesIO
from pathlib import Path

import cairosvg
import pytesseract
from PIL import Image, ImageFilter

from haki_eval.metrics import cer, wer

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "datasets/scanned_synthetic/ground_truth.jsonl"
OUTPUT = ROOT / "evaluation/ocr_runs"
DPI = 150
VARIANTS = ("clean", "grayscale", "blur", "skew_1_5deg", "downsample_50pct")


def make_variants(master: Image.Image) -> dict[str, Image.Image]:
    """Return deterministic single-factor variants derived from one clean raster."""
    clean = master.convert("RGB")
    gray = clean.convert("L").convert("RGB")
    blurred = clean.filter(ImageFilter.GaussianBlur(radius=1.0))
    skewed = clean.rotate(
        1.5, resample=Image.Resampling.BICUBIC, expand=False, fillcolor="white"
    )
    small = clean.resize(
        (max(1, clean.width // 2), max(1, clean.height // 2)),
        Image.Resampling.LANCZOS,
    )
    reduced = small.resize(clean.size, Image.Resampling.BICUBIC)
    return {
        "clean": clean,
        "grayscale": gray,
        "blur": blurred,
        "skew_1_5deg": skewed,
        "downsample_50pct": reduced,
    }


def run() -> dict:
    """Render each synthetic master, run Tesseract, and write JSON plus PNG outputs."""
    if shutil.which("tesseract") is None:
        raise RuntimeError("Tesseract executable is required; install tesseract-ocr.")

    rows = [
        json.loads(line)
        for line in MANIFEST.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    OUTPUT.mkdir(parents=True, exist_ok=True)
    results = []
    engine_version = subprocess.check_output(
        ["tesseract", "--version"], text=True
    ).splitlines()[0]

    for row in rows:
        svg_path = ROOT / row["image_path"]
        png_bytes = cairosvg.svg2png(
            url=str(svg_path), output_width=1275, output_height=1650
        )
        master = Image.open(BytesIO(png_bytes)).convert("RGB")

        for variant_name, image in make_variants(master).items():
            image_path = OUTPUT / row["document_id"] / f"{variant_name}.png"
            image_path.parent.mkdir(parents=True, exist_ok=True)
            image.save(image_path, format="PNG", dpi=(DPI, DPI))
            hypothesis = pytesseract.image_to_string(image, config="--psm 6")
            reference = row["reference_text"]
            results.append(
                {
                    "document_id": row["document_id"],
                    "source_record_id": row["source_record_id"],
                    "variant": variant_name,
                    "image_path": str(image_path.relative_to(ROOT)),
                    "engine": "Tesseract",
                    "engine_version": engine_version,
                    "config": "--psm 6",
                    "reference_text": reference,
                    "raw_ocr_text": hypothesis,
                    "wer": wer(reference, hypothesis),
                    "cer": cer(reference, hypothesis),
                }
            )

    summary = {
        "status": "synthetic_pipeline_smoke_test_not_validated_benchmark",
        "dataset": "five synthetic SVG page masters",
        "image_count": len(results),
        "variants": list(VARIANTS),
        "engine": "Tesseract",
        "records": results,
        "limitations": [
            "Only five synthetic single-page vector masters are used.",
            "Generated PNGs are controlled rasterisations, not real-world scans.",
            "No independent transcript adjudication has been completed.",
            "Scores are pipeline smoke-test measurements, not generalisable performance claims.",
        ],
    }
    output_file = OUTPUT / "ocr-baseline.json"
    output_file.write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    mean_wer = sum(item["wer"] for item in results) / len(results) if results else None
    mean_cer = sum(item["cer"] for item in results) / len(results) if results else None
    print(
        json.dumps(
            {
                "output": str(output_file.relative_to(ROOT)),
                "images": len(results),
                "mean_wer": mean_wer,
                "mean_cer": mean_cer,
            },
            indent=2,
        )
    )
    return summary
