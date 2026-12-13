# PC-000076 · A continuous fast O-mode launch band

**52,940–80,000 ppm** of the launch plasma frequency is certified from
$R=1$ to $R=10$. The lower edge is 8,137 ppm below the 61,077 ppm record.
The smallest verified terminal ratio exceeds 1.00000276. The result concerns
the prescribed cold dipole and boundary, not propagation to infinity.

`submission/band.json` is the entire submission. `generate_certificate.py`
searches with a floating-point predictor. Only the separate, unmodified
interval checker certifies the band. `Proof.md` explains the enclosure;
`log.md` records the sweep and controls. `check_output.txt` contains the
official JSON verdict without edits.

## Sources

Frozen task [PC-000076](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks/tree/c8eaa2a1b604f4106a012d66f660644cbb6a8568/tasks/PC-000076/tests/verifier),
in `tests/verifier/statement.md` and `tests/verifier/records.json`,
attributes the 61,077 ppm estimate to Barnard & Arons (1986),
DOI `10.1086/163979`, §III(a)(i), Eq. (36) and the refraction-limiting
criterion on p. 144.

## Replay

From this directory, use Python 3 (tested with 3.13.13). The generator needs
only the standard library. The checker needs `mpmath` (tested with 1.3.0).
Set `TASK` to the PC-000076 task root if needed.

```sh
set -eu
TASK=${TASK:-../../hf_pc_tasks/tasks/PC-000076}
PY=${PY:-python3}
tmp=$(mktemp -d)
"$PY" generate_certificate.py --output "$tmp/submission"
cmp submission/band.json "$tmp/submission/band.json"
"$PY" "$TASK/tests/verifier/check.py" "$tmp/submission" > "$tmp/verdict"
cmp check_output.txt "$tmp/verdict"
cat "$tmp/verdict"
```

Use `--sweep` to repeat the comparison of two through eight frequency
intervals rather than searching just the selected three-interval family.
Both modes produced the same submission. The default output location is
`submission/` beside the script.
