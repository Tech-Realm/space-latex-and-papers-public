# journal-submission

## Goal

A submission package with nothing internal in it (no TODO/DRAFT/REF comments, server paths, emails, unused figures).

## Steps

1. `python3 code/strip_internal.py paper/ out/journal --main main.tex` (exit 1 lists leaks to fix in the source).
2. Compile the stripped copy (compile-latex pack) and diff page count with the marked build.
3. Check new references resolve (DOIs on Crossref, see research/cite-sources).
4. Zip `out/journal` for Overleaf or the journal system; the owner uploads/sends.

## Edge cases

- Comments with `\%` (escaped percent) are content, not comments; the stripper keeps them.
- Figures referenced without extension: the stripper finds .pdf/.png/.jpg/.eps.

## Don'ts

- Don't send anything to co-authors, editors or journals; the owner sends. Prepare files and open them for him.
- Don't change numbers in a paper without the script/run that produced them.
- Don't leave internal comments, server paths or chat quotes in a copy that leaves us.
