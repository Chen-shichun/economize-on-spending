#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Check model outputs against the semantic regression corpus in benchmarks/."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES_PATH = ROOT / "benchmarks" / "model_cases.jsonl"
REQUIRED_CATEGORIES = {"fact", "negation", "scope", "condition", "number", "code", "order"}


def load_cases(path=CASES_PATH):
    cases = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                cases.append(json.loads(line))
    return cases


def evaluate_case(case, output):
    text = output.lower()
    failures = []
    for item in case.get("must_keep", []):
        if item.lower() not in text:
            failures.append(f"missing required: {item}")
    for item in case.get("must_not_contain", []):
        if item.lower() in text:
            failures.append(f"forbidden present: {item}")
    pos = -1
    for item in case.get("ordered", []):
        idx = text.find(item.lower(), pos + 1)
        if idx == -1:
            failures.append(f"ordered token missing or out of order: {item}")
            break
        pos = idx
    return failures


def self_check(cases):
    required = {'id', 'category', 'input', 'must_keep'}
    ids = set()
    categories = set()
    for line_no, case in enumerate(cases, 1):
        if not isinstance(case, dict) or not required <= case.keys():
            raise AssertionError(f"case {line_no}: missing fields")
        if case["id"] in ids:
            raise AssertionError(f"duplicate id: {case['id']}")
        ids.add(case["id"])
        categories.add(case["category"])
        if evaluate_case(case, case['input']):
            raise AssertionError(f"case {case['id']} input fails its own checks: " + str(evaluate_case(case, case["input"])))
        ordered = case.get("ordered", [])
        missing = set(ordered) - set(case["must_keep"])
        if missing:
            raise AssertionError(f"case {case['id']} ordered items missing from must_keep: {sorted(missing)}")
    missing_categories = sorted(REQUIRED_CATEGORIES - categories)
    if missing_categories:
        raise AssertionError(f"missing categories: {missing_categories}")
    return len(cases), sorted(categories)


def evaluate_outputs(outdir, cases, allow_single=False):
    outdir = Path(outdir)
    if not outdir.is_dir():
        raise SystemExit(f"outputs directory not found: {outdir}")
    model_dirs = sorted(p for p in outdir.iterdir() if p.is_dir())
    if len(model_dirs) < 2 and not allow_single:
        raise SystemExit(
            "at least two model output directories are required; "
            "use --allow-single-model to validate only one model explicitly"
        )
    report = {}
    for model_dir in model_dirs:
        results = {}
        for case in cases:
            path = model_dir / f"{case['id']}.txt"
            if not path.is_file():
                results[case["id"]] = [f"missing output file: {path.name}"]
                continue
            results[case["id"]] = evaluate_case(case, path.read_text(encoding="utf-8"))
        report[model_dir.name] = results
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-check", action="store_true", help="validate the corpus without model outputs")
    parser.add_argument("--outputs", help="directory containing <model>/<case_id>.txt outputs")
    parser.add_argument("--allow-single-model", action="store_true")
    args = parser.parse_args()
    cases = load_cases()
    if args.self_check:
        count, categories = self_check(cases)
        print("PASS corpus: %d cases; categories=%s" % (count, ",".join(categories)))
    if args.outputs:
        report = evaluate_outputs(args.outputs, cases, args.allow_single_model)
        failed = 0
        for model, results in report.items():
            bad = sum(1 for errors in results.values() if errors)
            print(f"{model}: {len(results) - bad}/{len(results)} passed")
            for case_id, errors in results.items():
                for error in errors:
                    print(f"  {case_id}: {error}")
            failed += bad
        if failed:
            return 1
    if not args.self_check and not args.outputs:
        parser.print_help()
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
