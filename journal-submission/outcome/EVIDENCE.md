# Evidence: journal-submission

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check journal-submission`.

## Checks

```yaml
checks:
  - name: strip
    run: "python3 code/strip_internal.py outcome/fixtures/paper outcome/out/journal --main main.tex"
    expect_stdout: "clean"
  - name: no-internal-left
    run: "! grep -nE '%\\s*(TODO|DRAFT|REF#)' outcome/out/journal/main.tex"
  - name: leak-detected
    run: "mkdir -p outcome/out/leaky && cp outcome/fixtures/paper/* outcome/out/leaky/ && echo 'see /drive-backup/x' >> outcome/out/leaky/main.tex && python3 code/strip_internal.py outcome/out/leaky outcome/out/leaky-j --main main.tex"
    expect_exit: 1
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:16:22 | local | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T17:59:17 | local | default | darwin-a8f040c2 | PASS | 0.9 |
| 2026-12-04T17:59:17 | local | default | darwin-a8f040c2 | PASS | 0.34 |
| 2026-12-04T17:59:18 | local | default | darwin-a8f040c2 | PASS | 0.61 |
| 2026-12-04T18:11:45 | local | default | darwin-a8f040c2 | PASS | 0.81 |
| 2026-12-04T18:11:46 | local | default | darwin-a8f040c2 | PASS | 1.01 |
| 2026-12-04T18:11:47 | local | default | darwin-a8f040c2 | PASS | 0.95 |

## Inputs (fixtures)

- `outcome/fixtures/paper`

