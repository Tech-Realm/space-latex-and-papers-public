# Evidence: arxiv-submission

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check arxiv-submission`.

## Checks

```yaml
checks:
  - name: compile-for-bbl
    run: "mkdir -p outcome/out && sed 's/\\[MARKUP\\]{changes}/[final]{changes}/' outcome/fixtures/paper/main.tex > outcome/fixtures/paper/main-arx.tex && tectonic -X compile --keep-intermediates --outdir outcome/out outcome/fixtures/paper/main-arx.tex; rm -f outcome/fixtures/paper/main-arx.tex"
    timeout: 600
  - name: pack
    run: "sed 's/\\[MARKUP\\]{changes}/[final]{changes}/' outcome/fixtures/paper/main.tex > outcome/out/main.tex && cp outcome/fixtures/paper/refs.bib outcome/out/ && python3 code/arxiv_pack.py outcome/out outcome/out/arxiv.tar.gz --main main.tex --bbl outcome/out/main-arx.bbl"
    expect_stdout: "arXiv package"
  - name: no-comments-in-tar
    run: "tar -xzOf outcome/out/arxiv.tar.gz main.tex | grep -c '%' || true"
    expect_regex: "^0$"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:16:21 | local | default | darwin-a8f040c2 | PASS | 0.76 |
| 2026-12-04T10:14:07 | local | default | darwin-a8f040c2 | PASS | 1.52 |
| 2026-12-04T17:59:17 | local | default | darwin-a8f040c2 | PASS | 3.52 |
| 2026-12-04T17:59:20 | local | default | darwin-a8f040c2 | PASS | 2.93 |
| 2026-12-04T17:59:24 | local | default | darwin-a8f040c2 | PASS | 3.91 |
| 2026-12-04T18:11:19 | local | default | darwin-a8f040c2 | PASS | 2.88 |
| 2026-12-04T18:11:25 | local | default | darwin-a8f040c2 | PASS | 5.97 |
| 2026-12-04T18:11:27 | local | default | darwin-a8f040c2 | PASS | 2.4 |

## Inputs (fixtures)

- `outcome/fixtures/paper`

