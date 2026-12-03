# python-cinder

Small utilities for turning a stream of records into weighted items.

## Install

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
python -m src.main --count 25
```

`--count` controls how many items are produced. Each item carries a name and a
weight, so downstream code can rank or sample without re-parsing the input.
