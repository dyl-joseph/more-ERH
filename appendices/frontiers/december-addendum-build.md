# Build the 6 December status addendum

From the repository root, with a standard TeX Live installation and Python with `pypdf`:

```sh
mkdir -p /tmp/erh-latex
pdflatex -halt-on-error -output-directory=/tmp/erh-latex appendices/frontiers/erh-december-status.tex
pdflatex -halt-on-error -output-directory=/tmp/erh-latex appendices/frontiers/erh-december-status.tex
python appendices/frontiers/december-addendum-merge.py /tmp/erh-latex/erh-december-status.pdf \
  manuscripts/frontiers/erh-extension-prime-sign-and-sparse-tests-before-december-update.pdf \
  /tmp/erh-latex/erh-extension-prime-sign-and-sparse-tests.pdf
```

The published full PDF begins with the new status and technical addendum, followed by all 52 pages of the earlier manuscript. The older manuscript is also retained separately, byte for byte. For a standalone version see [the addendum](../../manuscripts/frontiers/erh-december-status-addendum.pdf). The LaTeX build and PDF assembly verify the artifact, not the underlying external ERH claims.
