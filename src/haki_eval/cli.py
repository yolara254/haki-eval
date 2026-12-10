"""Command-line tools for synthetic HAKI-EVAL demonstrations and validation."""

import argparse
import json

from .dataset_validation import validate_datasets
from .metrics import (
    cer,
    exact_string_leakage,
    identifier_detection_metrics,
    pseudonymisation_coverage,
    wer,
)


def demo_report() -> dict:
    reference = "The applicant attended court on Monday"
    hypothesis = "The applicant attended court Monday"
    sensitive = ["Jane Example", "12345678"]
    transformed = "CLIENT_001 attended court. ID [REDACTED]."
    return {
        "notice": "Synthetic demonstration only; not a benchmark result.",
        "ocr": {"wer": wer(reference, hypothesis), "cer": cer(reference, hypothesis)},
        "identifier_detection": identifier_detection_metrics(
            {"PERSON_NAME", "NATIONAL_ID", "PHONE"}, {"PERSON_NAME", "NATIONAL_ID"}
        ).to_dict(),
        "pseudonymisation_coverage": pseudonymisation_coverage(sensitive, transformed),
        "exact_string_leakage": exact_string_leakage(sensitive, transformed).to_dict(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(prog="haki-eval")
    parser.add_argument("command", choices=["demo", "validate-datasets"])
    command = parser.parse_args().command

    if command == "demo":
        print(json.dumps(demo_report(), indent=2, sort_keys=True))
        return

    report = validate_datasets()
    print(json.dumps(report, indent=2, sort_keys=True))
    if report["status"] != "passed":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
