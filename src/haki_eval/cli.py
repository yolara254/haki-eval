"""Command-line interface for baseline HAKI-EVAL metrics."""
import argparse
import json

from .metrics import character_error_rate, precision_recall_f1, word_error_rate


def main() -> None:
    parser = argparse.ArgumentParser(description="HAKI-EVAL metric utilities")
    sub = parser.add_subparsers(dest="command", required=True)
    ocr = sub.add_parser("ocr", help="Calculate OCR WER and CER")
    ocr.add_argument("--reference", required=True)
    ocr.add_argument("--hypothesis", required=True)
    det = sub.add_parser("detection", help="Calculate identifier-detection metrics from counts")
    det.add_argument("--tp", type=int, required=True)
    det.add_argument("--fp", type=int, required=True)
    det.add_argument("--fn", type=int, required=True)
    args = parser.parse_args()
    if args.command == "ocr":
        result = {"wer": word_error_rate(args.reference, args.hypothesis),
                  "cer": character_error_rate(args.reference, args.hypothesis)}
    else:
        result = precision_recall_f1(args.tp, args.fp, args.fn)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
