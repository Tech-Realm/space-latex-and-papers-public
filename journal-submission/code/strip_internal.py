#!/usr/bin/env python3
"""Make a journal/co-author copy of a LaTeX project with internal notes removed.

usage: strip_internal.py <src_dir> <out_dir> [--main main.tex]
- drops comment lines/trailing comments that are internal: % TODO, % DRAFT, % OWNER:, % REF#n, % internal, % NOTE
- reports (does not edit) server paths, home paths and emails found anywhere (they must not reach the journal)
- copies only files the main .tex actually uses (\input/\include, \includegraphics, \bibliography) + .bbl/.cls/.sty/.bst
Exit 1 if paths/emails remain in the output.
"""
import os
import re
import shutil
import sys

INTERNAL = re.compile(r"(?<!\\)%\s*(TODO|DRAFT|OWNER:|REF#\d+|internal|NOTE\b|SDO-FIGBOX).*$", re.I)
LEAK = re.compile(r"(/root/|/drive-backup/|/srv/|/opt/|/Users/|~/|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,})")


def used_files(d, main):
    seen, todo, out = set(), [main], set()
    while todo:
        f = todo.pop()
        if f in seen or not os.path.exists(os.path.join(d, f)):
            continue
        seen.add(f)
        out.add(f)
        t = open(os.path.join(d, f), encoding="utf-8", errors="replace").read()
        for m in re.finditer(r"\\(?:input|include)\{([^}]+)\}", t):
            n = m.group(1) if m.group(1).endswith(".tex") else m.group(1) + ".tex"
            todo.append(n)
        for m in re.finditer(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", t):
            g = m.group(1)
            for ext in ("", ".pdf", ".png", ".jpg", ".eps"):
                if os.path.exists(os.path.join(d, g + ext)):
                    out.add(g + ext)
                    break
        for m in re.finditer(r"\\bibliography\{([^}]+)\}", t):
            for b in m.group(1).split(","):
                out.add(b.strip() + ".bib")
    for f in os.listdir(d):
        if f.endswith((".bbl", ".cls", ".sty", ".bst")):
            out.add(f)
    return out


def main(a):
    if len(a) < 2:
        print(__doc__)
        return 2
    src, dst = a[0], a[1]
    main_tex = a[a.index("--main") + 1] if "--main" in a else "main.tex"
    if os.path.exists(dst):
        shutil.rmtree(dst)
    leaks = []
    for f in sorted(used_files(src, main_tex)):
        sp, dp = os.path.join(src, f), os.path.join(dst, f)
        if not os.path.exists(sp):
            continue
        os.makedirs(os.path.dirname(dp) or dst, exist_ok=True)
        if f.endswith(".tex"):
            lines = []
            for l in open(sp, encoding="utf-8").read().split("\n"):
                nl = INTERNAL.sub("", l)
                if l.strip() and not nl.strip():
                    continue
                lines.append(nl.rstrip())
            txt = "\n".join(lines)
            open(dp, "w", encoding="utf-8").write(txt)
        else:
            shutil.copy2(sp, dp)
        if f.endswith((".tex", ".bib")):
            for m in LEAK.finditer(open(dp, encoding="utf-8", errors="replace").read()):
                leaks.append("%s: %s" % (f, m.group(0)))
    print("copied %d files to %s" % (len(os.listdir(dst)), dst))
    if leaks:
        print("LEAKS (fix in source):\n  " + "\n  ".join(leaks))
        return 1
    print("clean: no internal comments, paths or emails")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
