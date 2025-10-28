# Rulify Sample

This folder contains three example scenarios showing how to use Rulify:

1. Basic usage with hand-written Python rules
2. Loading rules from JSON with the JSON loader
3. Performance test with 1,000 random users using JSON rules

## 1) Basic Usage

Run:

```bash
python simple_usage.py
```

What it shows:
- How to define conditions and actions as Python callables
- How to set priorities and run the engine

## 2) JSON Loader Usage

Run:

```bash
python json_usage.py
```

What it shows:
- How to load rules from `rules.json`
- Supported schema features:
  - Conditions with `all`/`any` and comparators: `==`, `!=`, `>`, `>=`, `<`, `<=`
  - Actions of type `compute` (executes an expression)
  - Actions of type `if` (executes an expression if condition evaluates to True)
  - `foreach` to iterate over a list in the context and bind each element as `item`

Important: The JSON loader evaluates expressions in a restricted environment but still executes Python code. Only use trusted JSON inputs.

## 3) Performance Test with 1,000 Random Users

Run:

```bash
python perf_test.py
```