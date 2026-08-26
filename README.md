# Website Change Intelligence

[English](README.md) | [Español](README.es.md)

A snapshot comparison engine that separates meaningful content changes from formatting noise and classifies price, contact, critical-section, and general text changes.

## What it does

- Normalizes HTML into visible text before comparison.
- Detects added and removed text, prices, contacts, and critical headings.
- Produces a deterministic severity and classification.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
website-change-intelligence examples/old.html examples/new.html --critical-heading Pricing
```

## Example

```text
Classification: PRICE_CHANGED
Severity: high
```

## Design

The project exposes a deterministic Python core and a small command-line interface. It has no mandatory external services and can be extended through adapters without changing its decision logic.

## Limitations

- The tool compares supplied snapshots; scheduling and fetching are external concerns.
- Meaning depends on configured critical headings and organization-specific rules.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Author

Carlos Perasso

## License

MIT
