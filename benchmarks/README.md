# Model-level regression corpus

`model_cases.jsonl` contains 15 cases covering facts, negation, scope, conditions,
numbers, code, step order, and uncertainty. Each line is one JSON object:

- `id`: stable case id
- `category`: `fact`, `negation`, `scope`, `condition`, `number`, `code`, `order`, or `uncertainty`
- `input`: the user text given to the model
- `must_keep`: strings that must survive (case-insensitive substring check)
- `must_not_contain`: strings that must not appear
- `ordered`: optional strings whose occurrences must appear in this order

## Run the checks

```bash
python scripts/model_regression.py --self-check
python scripts/model_regression_test.py
python scripts/model_regression.py --outputs path/to/outputs
```

`--outputs` expects one directory per model, containing `<case_id>.txt` files.
The evaluator requires at least two model directories so a result cannot be
mistaken for cross-model validation; pass `--allow-single-model` only when you
explicitly record that a single model was tested.

## Status

These checks validate the corpus and the evaluator. **No live model outputs are
bundled, and CI does not call a model.** The deterministic reference compressor
and rule text are tested in CI; real model responses must be collected by the
user and evaluated with the command above. Until that is done, do not claim
cross-model semantic-loss measurements from this repository.
