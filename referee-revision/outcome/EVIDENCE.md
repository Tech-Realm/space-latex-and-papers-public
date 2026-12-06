# Evidence: referee-revision

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check referee-revision`.

## Checks

```yaml
checks:
  - name: build-both
    run: "sh code/make_versions.sh outcome/fixtures/paper/main.tex outcome/out"
    timeout: 900
  - name: marked-has-addition
    run: "sh ../compile-latex/code/check_paper.sh outcome/out/main-marked.pdf 'tested from 0.5 to 15 px'"
    expect_stdout: "OK"
  - name: clean-drops-deletion
    run: "pdftotext outcome/out/main-clean.pdf - | grep -c 'This sentence was removed' || true"
    expect_regex: "^0$"
  - name: response-letter
    run: "sh ../compile-latex/code/compile.sh code/response_to_referee.tex outcome/out >/dev/null && sh ../compile-latex/code/check_paper.sh outcome/out/response_to_referee.pdf 'Referee comment 2'"
    timeout: 600
    expect_stdout: "OK"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:16:23 | local | default | darwin-a8f040c2 | PASS | 1.55 |
| 2026-12-04T17:59:29 | local | default | darwin-a8f040c2 | PASS | 10.06 |
| 2026-12-04T17:59:39 | local | default | darwin-a8f040c2 | PASS | 9.91 |
| 2026-12-04T17:59:46 | local | default | darwin-a8f040c2 | PASS | 7.29 |
| 2026-12-04T18:12:01 | local | default | darwin-a8f040c2 | PASS | 13.71 |
| 2026-12-04T18:12:15 | local | default | darwin-a8f040c2 | PASS | 13.44 |
| 2026-12-04T18:12:32 | local | default | darwin-a8f040c2 | PASS | 17.3 |

## Inputs (fixtures)

- `outcome/fixtures/paper`

