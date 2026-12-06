# arxiv-submission

## Goal

An arXiv-ready source tarball that compiles on arXiv and exposes no comments.

## Steps

1. Compile locally first (compile-latex) with `--keep-intermediates` so the .bbl exists.
2. `python3 code/arxiv_pack.py paper/ out/arxiv.tar.gz --main main.tex --bbl build/main.bbl`.
3. Upload on arxiv.org/submit, pick the category, check the arXiv-generated PDF page by page.

## Edge cases

- arXiv shows the source: comments are public unless removed.
- Use the same TeX Live year as arXiv if a package breaks.

## Don'ts

- Don't send anything to co-authors, editors or journals; the owner sends. Prepare files and open them for him.
- Don't change numbers in a paper without the script/run that produced them.
- Don't leave internal comments, server paths or chat quotes in a copy that leaves us.
