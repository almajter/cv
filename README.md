# CV

LaTeX source for my CV.

## Build

Needs a TeX distribution with `latexmk` and `pdflatex` (e.g. `brew install --cask mactex`).

```sh
./build.sh          # cv.pdf
```

The PDF is not committed. GitHub Actions builds it on every push to `main` and
attaches it to the [`latest` release](https://github.com/almajter/cv/releases/tag/latest)
(without phone, email and address).

## Contact details

The header reads `contact.tex`, which is gitignored. Without it the phone, email
and address line is left out. To build with real details, copy
`contact.example.tex` to `contact.tex` and fill it in.
