<!-- lp:generated:start -->
# LaTeX & papers (public packs): pack index

Space `latex-and-papers-public` · category documents-research · visibility public-approved · owner waleed

## documents-research

### arxiv-submission 1.0.0

Package a paper for arXiv: flatten inputs, remove all comments, include the .bbl, only used figures, size checks, tar.gz.

Goal: An arXiv-ready source tarball that compiles on arXiv and exposes no comments.

- path: `arxiv-submission/`
- keys: none
- tools: python3, tectonic, tar
- tested with: claude-opus-4
- checks: L2 test-verified · 3/3 via local · reliability 8/8

### compile-latex 1.0.0

Compile a LaTeX paper to PDF with tectonic (or latexmk/pdflatex) and check for unresolved references and citations.

Goal: A PDF build that is reproducible on any machine and fails loudly on ?? references or [?] citations.

- path: `compile-latex/`
- keys: none
- tools: tectonic, pdfinfo, pdftotext
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via local · reliability 7/7

### journal-submission 1.0.0

Prepare a journal or co-author copy: strip internal comments, detect leaked paths/emails, copy only used files, zip for Overleaf/journal.

Goal: A submission package with nothing internal in it (no TODO/DRAFT/REF comments, server paths, emails, unused figures).

- path: `journal-submission/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 3/3 via local · reliability 7/7

### referee-revision 1.0.0

Answer a referee report: changes-package markup, REF#n comments, marked + clean builds, response letter.

Goal: A revision where every referee point maps to a marked change and a reply, with marked and clean PDFs from one source.

- path: `referee-revision/`
- keys: none
- tools: tectonic, pdftotext
- tested with: claude-opus-4
- checks: L2 test-verified · 4/4 via local · reliability 7/7
<!-- lp:generated:end -->
