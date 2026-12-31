#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests for the model-regression corpus and evaluator."""
import tempfile
import unittest
from pathlib import Path

import model_regression as mr


class ModelRegressionTests(unittest.TestCase):
    def setUp(self):
        self.cases = mr.load_cases()

    def test_corpus_covers_required_categories(self):
        count, categories = mr.self_check(self.cases)
        self.assertGreaterEqual(count, 14)
        for category in ("fact", "negation", "scope", "condition", "number", "code", "order"):
            self.assertIn(category, categories)

    def test_every_input_passes_its_own_checks(self):
        for case in self.cases:
            self.assertEqual(mr.evaluate_case(case, case["input"]), [], case["id"])

    def test_changed_number_is_reported(self):
        case = next(c for c in self.cases if c["id"] == "zh-number")
        errors = mr.evaluate_case(case, case["input"].replace("1.2.3", "1.2.4"))
        self.assertTrue(any("1.2.3" in e for e in errors))

    def test_order_violation_is_reported(self):
        case = {"id": "order", "category": "order", "input": "a then b then c",
                "must_keep": ["a", "b", "c"], "ordered": ["a", "b", "c"]}
        self.assertEqual(mr.evaluate_case(case, "a then b then c"), [])
        self.assertTrue(mr.evaluate_case(case, "a then c then b"))

    def test_two_model_directories_are_required_by_default(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for model in ('model-a', 'model-b'):
                model_dir = root / model
                model_dir.mkdir()
                for case in self.cases:
                    (model_dir / (case["id"] + ".txt")).write_text(case["input"], encoding="utf-8")
            report = mr.evaluate_outputs(root, self.cases)
            self.assertEqual(set(report), {"model-a", "model-b"})
            self.assertTrue(all(all(v == [] for v in result.values()) for result in report.values()))
            single_root = root / 'single-root'
            single_dir = single_root / 'model-only'
            single_dir.mkdir(parents=True)
            for case in self.cases:
                (single_dir / (case["id"] + ".txt")).write_text(case["input"], encoding="utf-8")
            with self.assertRaises(SystemExit):
                mr.evaluate_outputs(single_root, self.cases)
            report = mr.evaluate_outputs(single_root, self.cases, allow_single=True)
            self.assertEqual(set(report), {"model-only"})


if __name__ == "__main__":
    unittest.main()
