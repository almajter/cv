# CV

LaTeX sources for my CV and cover letter.

## Build

Needs a TeX distribution with `latexmk` and `pdflatex` (e.g. `brew install --cask mactex`).

```sh
./build.sh          # cv.pdf (and cover.pdf if cover.tex exists)
./build.sh cv       # only cv.pdf
./build.sh cover    # only cover.pdf
./build.sh docx     # cover.tex -> cover.docx (needs pandoc and uv)
```

PDFs are written next to their sources and are not committed.

## Contact details

The header reads `contact.tex`, which is gitignored. Without it the build uses
`contact.example.tex` (placeholder data). To build with real details, copy the
example to `contact.tex` and fill it in.
