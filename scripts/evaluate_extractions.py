"""Evaluate structured extraction predictions against synthetic ground truth."""
from __future__ import annotations

import argparse
import json

from haki_eval.extraction import evaluate_extraction_records, load_extraction_jsonl


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gold", required=True, help="Ground-truth JSONL path")
    parser.add_argument("--predictions", required=True, help="Prediction JSONL path")
    parser.add_argument("--output", help="Optional JSON report output path")
    args = parser.parse_args()
    report = evaluate_extraction_records(
        load_extraction_jsonl(args.gold), load_extraction_jsonl(args.predictions)
    )
    rendered = json.dumps(report, indent=2, sort_keys=True)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as stream:
            stream.write(rendered + "\n")
    print(rendered)


if __name__ == "__main__":
    main()
