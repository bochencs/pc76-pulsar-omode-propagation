# Verification log · PC-000076

2026-12-13 · Python 3.13.13 · mpmath 1.3.0 for the official verifier.

## Mesh search

Starting at 80000 ppm, use secant estimates and adjacent integer trials to
extend one closed interval to the left at a time. Use the largest uniform
radial count allowed for each partition size. The binary64 predictor omits
directed rounding. The following are search results, not a proof that every
smaller endpoint fails.

| Frequency intervals | Radial cells each | Proposed first edge (ppm) |
|---:|---:|---:|
| 2 | 768 | 53581 |
| 3 | 682 | 52940 |
| 4 | 512 | 53403 |
| 5 | 409 | 54031 |
| 6 | 341 | 54702 |
| 7 | 292 | 55406 |
| 8 | 256 | 56119 |

The selected partition lowers the preliminary 53000 ppm endpoint by 60 ppm.
The official 30-digit interval routine `certify_cell` confirmed all three
terminal bounds in `Proof.md`. Its lower bounds at the adjacent trial pairs
`[52939,53793]`, `[53792,57980]` and `[57979,80000]` were below one.

## Independent replay and controls

Running the original `tests/verifier/check.py` on the sweep output gave the
verbatim L3 verdict in `check_output.txt`. Regenerating the selected family
from a temporary working directory reproduced all 101 submission bytes,
and a second official run reproduced the verdict bytes. Both `-O` and `-OO`
failed before the generator created its output directory.

Each control ran in a separate copy with exactly one change. Both returned
`valid: false`, L0 and `improves_record: false`.

| Change | Official reason |
|---|---|
| `frequency_edges_ppm[0] = 52939` | Terminal refraction condition was not certified on [52939, 53793] ppm |
| `radial_cells = 683` | Use at most 2048 frequency and radius cells in total |

## Commands

Run from the package directory. All generated files go to temporary storage.

```sh
set -eu
PY=${PY:-../../.venv/bin/python}
TASK=${TASK:-../../hf_pc_tasks/tasks/PC-000076}
checker="$TASK/tests/verifier/check.py"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
"$PY" -B generate_certificate.py --output "$work/submission"
cmp submission/band.json "$work/submission/band.json"
"$PY" -B "$checker" "$work/submission" > "$work/verdict"
cmp check_output.txt "$work/verdict"
"$PY" -B generate_certificate.py --sweep --output "$work/sweep"
cmp submission/band.json "$work/sweep/band.json"
"$PY" -B "$checker" "$work/sweep" > "$work/verdict"
cmp check_output.txt "$work/verdict"
for mode in -O -OO; do
    exit_code=0
    "$PY" -B "$mode" generate_certificate.py --output "$work/$mode" || exit_code=$?
    test "$exit_code" -eq 1
    test ! -e "$work/$mode"
done
"$PY" -B - "$checker" "$work" <<'PY'
import json, subprocess, sys
from pathlib import Path

source = Path("submission/band.json")
changes = [
    (("frequency_edges_ppm", 0), 52939),
    (("radial_cells",), 683),
]
for index, (path, value) in enumerate(changes):
    data = json.loads(source.read_bytes())
    parent = data
    for key in path[:-1]:
        parent = parent[key]
    parent[path[-1]] = value
    case = Path(sys.argv[2], f"case-{index}")
    case.mkdir()
    (case / source.name).write_text(json.dumps(data))
    result = json.loads(subprocess.check_output([sys.executable, "-B", sys.argv[1], case]))
    print(result["message"])
    assert not result["valid"] and result["milestone"] == "L0" and not result["improves_record"]
PY
```

## SHA-256

```text
5d975c50a98e0a10c0577a60407f29382c331845c135cc0b5f8aa2726d7ca3bc  tests/verifier/check.py
b1cd61218692bd4cf1794e50481d06c5a13595a03d4f1e155e869eac925115c9  tests/verifier/records.json
29a1d8fa380ae1b27c578d7450f9773ea9e0073bc11cd8e5a7f68dc6004953e4  submission/band.json
708e885321a6e538b16daa301a6c561503ac5d07f92cfd65521fc3755b93c8eb  check_output.txt
```
