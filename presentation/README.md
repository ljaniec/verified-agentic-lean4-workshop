# Present the workshop

Use the [18-slide deck](workshop-slides.pdf) alongside the
[browser exercises](../course/browser/README.md). Slides 1–9 introduce Lean 4
in about 15 minutes. Start Task 00 on slides 10–11, then move through Tasks
01–05 at the group's pace. Slides 17–18 close with discussion.

| Material | Ready to use | Editable source |
| --- | --- | --- |
| Slides with links to all six starters | [Project the PDF](workshop-slides.pdf) | [Beamer source](workshop-slides.tex) |
| One-page cue sheet | [Print on A4](workshop-agenda.pdf) | [Agenda](workshop-agenda.md) |
| Five pages of speaker notes and proofs | [Print on A4](speaker_notes.pdf) | [Speaker notes](speaker_notes.md) |

The [standalone QR code](assets/lean-web-qr.svg) and the code on slide 10
open [Lean Web](https://live.lean-lang.org/). The closing slide links to
[the workshop repository](https://github.com/ljaniec/verified-agentic-lean4-workshop).
See the [rehearsal checklist](../docs/facilitator-rehearsal.md) before presenting.

## Rebuild the PDFs

Run the following from the repository root. Participants can use the PDFs
above without any of these tools.

For the slides, install XeLaTeX, `latexmk`, Beamer, TikZ, `qrcode`, `fancyvrb`,
`booktabs`, Latin Modern and DejaVu Sans Mono. On Debian or Ubuntu these are
available through `latexmk`, `texlive-xetex`, `texlive-latex-extra`,
`texlive-pictures`, `lmodern` and `fonts-dejavu-core`.

```bash
mkdir -p build/slides
latexmk -xelatex -halt-on-error -outdir=build/slides presentation/workshop-slides.tex
cp build/slides/workshop-slides.pdf presentation/workshop-slides.pdf
```

For both handouts, install `uv` and the DejaVu Sans, Sans Bold and Sans Mono
TrueType fonts. The [renderer](render_handouts.py) pins ReportLab in its
script metadata. Set `DEJAVU_FONT_DIR` if the fonts are outside
`/usr/share/fonts/truetype/dejavu`.

```bash
uv run --script presentation/render_handouts.py
```

The renderer accepts headings, paragraphs, bold text, inline code and fenced
code blocks. Use `<!-- pagebreak -->` between pages. Review the rendered pages
and try the links after editing. Keep the sources and rebuilt PDFs in the same
change.

Materials by Łukasz Janiec. Originally presented by Mariusz Pawlus.
