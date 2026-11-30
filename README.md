> **Need to check that the cargo weight on a packing list still fits the dry container you booked, before the box is packed? Start here.**
> payload-csv sums cargo kilograms by container, and compares the total with a published planning payload for 20GP, 40GP, 40HC and 45HC. It is an arithmetic check, not a weighbridge certificate.

<div align="center">

# payload-csv

**Does the cargo weight on this list still fit the dry container you booked?**

[![CI](https://github.com/purkat0301-sys/payload-csv/actions/workflows/ci.yml/badge.svg)](https://github.com/purkat0301-sys/payload-csv/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](pyproject.toml)
[![Dependencies: 0](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](pyproject.toml)

<img src="docs/messy.svg" alt="payload-csv reporting a 20GP over planning payload, a tight 40GP and an unknown box type" width="900">

<sub>Real output on the fictional file in <a href="examples">examples/</a>. Made with <a href="https://github.com/purkat0301-sys/readme-shots">readme-shots</a>.</sub>

</div>

---

## Why

A packing list can still add up to more kilograms than the dry box you booked, even when the cubic metres look fine. payload-csv is a local check on that CSV.

## Quick start

```bash
pip install git+https://github.com/purkat0301-sys/payload-csv

payload-csv load.csv
payload-csv load.csv --type 40HC --usable 0.95
payload-csv load.csv --payload 26500
```

Default columns (with aliases): optional `container` / `container_id`, `type` / `container_type` (or `--type`), and `kg` / `weight` / `cargo` / `cargo_kg`.

Planning payloads (kilograms), industry-typical figures assuming a common 30,480 kg maximum gross mass minus a typical tare, not a measurement of any one box:

| Type | Also accepted | Planning payload (kg) |
|---|---|---|
| 20GP | 20ST, 20DV, 20FT | 28,200 |
| 40GP | 40ST, 40DV, 40FT | 26,700 |
| 40HC | 40HQ | 26,500 |
| 45HC | 45HQ, 45FT | 25,600 |

Confirm the actual payload with the carrier or the equipment interchange receipt before booking. `--payload` overrides the table for every container in the file.

## What it checks

| Code | Meaning |
|---|---|
| `over-payload` | Cargo kg is above the planning payload |
| `tight-payload` | Warning: cargo kg is above `--usable` of payload (default 0.95) but still within the nominal figure |
| `unknown-type` | The type is not in the table above |
| `type-disagree` | Two rows for the same container id name different types |
| `missing-weight`, `bad-weight`, `bad-number` | Weight is empty, negative, or not a number |

Exit codes: `0` clean, `1` errors (or warnings with `--strict`), `2` usage or read error.

## Use it in CI

```yaml
- run: pip install git+https://github.com/purkat0301-sys/payload-csv
- run: payload-csv load.csv
```

## Limitations

- This is not a VGM certificate and not a weighbridge reading. Tare and dunnage are not added here; see [vgm-check](https://github.com/purkat0301-sys/vgm-check).
- Planning payloads vary by carrier, box and year. The defaults are typical, not a guarantee.
- Weights are treated as kilograms in 0.1.0.
- Tested on made-up files, not on a live booking extract.

## Compared with other options

[cube-csv](https://github.com/purkat0301-sys/cube-csv) checks cargo CBM against a planning capacity. payload-csv is the weight counterpart. A GitHub search on 2026-12-01 found no dedicated CSV CLI for that payload check. Related: [vgm-check](https://github.com/purkat0301-sys/vgm-check), [pack-csv](https://github.com/purkat0301-sys/pack-csv), [dim-csv](https://github.com/purkat0301-sys/dim-csv).

## Develop

```bash
python -m pip install -r requirements-dev.txt -e .
python -m pytest
```

Dependencies are pinned in `requirements-dev.txt`, and the workflow actions are pinned to commit SHAs. Plan: [ROADMAP.md](ROADMAP.md). Changes: [CHANGELOG.md](CHANGELOG.md). How it was checked: [docs/EVAL.md](docs/EVAL.md).

## License

MIT, see [LICENSE](LICENSE).
