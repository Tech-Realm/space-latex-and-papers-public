# referee-revision

## Goal

A revision where every referee point maps to a marked change and a reply, with marked and clean PDFs from one source.

## Steps

1. Number the referee points (REF#1..n); list them in the response letter skeleton (`code/response_to_referee.tex`).
2. Edit with `\added[id=R1]{...}` / `\deleted[id=R1]{...}`; put `% REF#n why` next to each edit.
3. Markup style per the owner: additions bold, black; deletions invisible; no colour, no margin notes (see the preamble in the fixture).
4. Mark prose the owner must rewrite with `% DRAFT - reword`; decisions for him with `% OWNER:`.
5. `sh code/make_versions.sh paper/main.tex build/` -> main-marked.pdf and main-clean.pdf.
6. Compile the response letter; check every REF#n has a reply.
7. Before it leaves us: run the journal-submission pack's strip_internal.py.

## Edge cases

- When several agents revise in parallel, give each a branch and pick one; never overwrite main mid-way.
- Co-authors may prefer minimal prose: put new content in figures/captions/one table and facts in `% TODO(text, Ref #n)` comments.

## Don'ts

- Don't send anything to co-authors, editors or journals; the owner sends. Prepare files and open them for him.
- Don't change numbers in a paper without the script/run that produced them.
- Don't leave internal comments, server paths or chat quotes in a copy that leaves us.
