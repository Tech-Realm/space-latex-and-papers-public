# Evidence: compile-latex

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check compile-latex`.

## Checks

```yaml
checks:
  - name: compile
    run: "sh code/compile.sh outcome/fixtures/paper/main-final.tex outcome/out"
    timeout: 600
  - name: check
    run: "sh code/check_paper.sh outcome/out/main-final.pdf 'A Test Pipeline Paper' 'Jane Doe and Rick Roe'"
    expect_stdout: "OK"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:16:21 | local | default | darwin-a8f040c2 | PASS | 0.59 |
| 2026-12-04T17:59:18 | local | default | darwin-a8f040c2 | PASS | 3.48 |
| 2026-12-04T17:59:21 | local | default | darwin-a8f040c2 | PASS | 3.1 |
| 2026-12-04T17:59:25 | local | default | darwin-a8f040c2 | PASS | 3.79 |
| 2026-12-04T18:11:33 | local | default | darwin-a8f040c2 | PASS | 4.67 |
| 2026-12-04T18:11:39 | local | default | darwin-a8f040c2 | PASS | 5.55 |
| 2026-12-04T18:11:43 | local | default | darwin-a8f040c2 | PASS | 3.45 |

## Inputs (fixtures)

- `outcome/fixtures/paper`

