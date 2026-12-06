#!/usr/bin/env python3
"""Package a LaTeX paper for arXiv: one flattened .tex (\input inlined), all comments removed (arXiv publishes the
source), the .bbl included (arXiv does not run bibtex on .bib reliably), only used figures, tar.gz output.

usage: arxiv_pack.py <src_dir> <out.tar.gz> --main main.tex --bbl build/main.bbl
Checks: no file > 10 MB, total < 50 MB, no absolute paths in \includegraphics, no comments left.
"""
import io
import os
import re
import sys
import tarfile


def strip_comments(t):
    out = []
    for l in t.split("\n"):
        nl = re.sub(r"(?<!\\)%.*$", "", l)
        if l.strip().startswith("%") and not nl.strip():
            continue
        out.append(nl.rstrip())
    return "\n".join(out)


def flatten(d, f, depth=0):
    t = open(os.path.join(d, f), encoding="utf-8").read()
    if depth > 10:
        return t

    def inc(m):
        n = m.group(1) if m.group(1).endswith(".tex") else m.group(1) + ".tex"
        return flatten(d, n, depth + 1) if os.path.exists(os.path.join(d, n)) else m.group(0)
    return re.sub(r"\\(?:input|include)\{([^}]+)\}", inc, t)


def main(a):
    if len(a) < 2:
        print(__doc__)
        return 2
    src, out = a[0], a[1]
    main_tex = a[a.index("--main") + 1] if "--main" in a else "main.tex"
    bbl = a[a.index("--bbl") + 1] if "--bbl" in a else None
    tex = strip_comments(flatten(src, main_tex))
    errs = []
    figs = []
    for m in re.finditer(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", tex):
        g = m.group(1)
        if g.startswith("/"):
            errs.append("absolute figure path: " + g)
        for ext in ("", ".pdf", ".png", ".jpg"):
            if os.path.exists(os.path.join(src, g + ext)):
                figs.append(g + ext)
                break
    base = os.path.splitext(main_tex)[0]
    files = {main_tex: tex.encode()}
    if bbl:
        files[base + ".bbl"] = open(bbl, "rb").read()
    else:
        errs.append("no .bbl given (compile first, then pass --bbl)")
    for g in figs:
        files[g] = open(os.path.join(src, g), "rb").read()
    total = sum(len(v) for v in files.values())
    for k, v in files.items():
        if len(v) > 10 * 1048576:
            errs.append("file over 10 MB: " + k)
    if total > 50 * 1048576:
        errs.append("package over 50 MB")
    if re.search(r"(?<!\\)%", tex):
        errs.append("comment left in tex")
    with tarfile.open(out, "w:gz") as tf:
        for k, v in files.items():
            ti = tarfile.TarInfo(k)
            ti.size = len(v)
            tf.addfile(ti, io.BytesIO(v))
    print("arXiv package: %s (%d files, %.1f KB)" % (out, len(files), total / 1024))
    for e in errs:
        print("ERROR", e)
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
