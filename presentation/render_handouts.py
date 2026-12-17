# /// script
# requires-python = ">=3.11"
# dependencies = ["reportlab==4.4.10"]
# ///
"""Build the A4 handouts with DejaVu fonts and explicit Markdown page breaks."""

import os
import re
from html import escape
from io import BytesIO
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph, Preformatted

ROOT = Path(__file__).resolve().parent
FONT_DIR = Path(os.getenv("DEJAVU_FONT_DIR", "/usr/share/fonts/truetype/dejavu"))
WIDTH, HEIGHT = A4
MARGIN = 40
COLUMN = WIDTH - 2 * MARGIN

TITLE = ParagraphStyle(
    "title", fontName="Bold", fontSize=16, leading=20, textColor=HexColor("#7d2323")
)
HEADING = ParagraphStyle(
    "heading", fontName="Bold", fontSize=13, leading=17, spaceBefore=6
)
BODY = ParagraphStyle("body", fontName="Body", fontSize=11.2, leading=16)
CODE = ParagraphStyle("code", fontName="Mono", fontSize=10, leading=14, leftIndent=9)


def inline_code(match: re.Match[str]) -> str:
    value = match[1]
    code = f'<font name="Mono" size="10.5">{value.replace(" ", "&#160;")}</font>'
    if value.startswith("https://"):
        return f'<link href="{value}">{code}</link>'
    return code


def block(text: str) -> Paragraph | Preformatted:
    """Handle the headings, emphasis, inline code and fenced blocks in these notes."""
    if text.startswith("```"):
        lines = text.splitlines()
        if lines[-1] != "```":
            raise ValueError(f"Unclosed code block: {text}")
        code = lines[1:-1]
        for line in code:
            width = pdfmetrics.stringWidth(line, CODE.fontName, CODE.fontSize)
            if width + CODE.leftIndent > COLUMN:
                raise ValueError(f"Code line too wide: {line}")
        return Preformatted("\n".join(code), CODE)

    style = BODY
    for prefix, heading in (("# ", TITLE), ("## ", HEADING)):
        if text.startswith(prefix):
            style, text = heading, text.removeprefix(prefix)
            break
    text = escape(text.replace("\n", " "))
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"`([^`]+)`", inline_code, text)
    return Paragraph(text, style)


def render(stem: str, label: str) -> None:
    source = (ROOT / f"{stem}.md").read_text(encoding="utf-8")
    pages = source.split("<!-- pagebreak -->")
    output = BytesIO()
    canvas = Canvas(output, pagesize=A4, invariant=1, pageCompression=1)
    canvas.setTitle(f"From Hallucination to Proof | {label}")
    canvas.setAuthor("Łukasz Janiec")
    for number, page in enumerate(pages, 1):
        y = HEIGHT - 36
        for text in page.strip().split("\n\n"):
            item = block(text)
            _, height = item.wrap(COLUMN, y)
            y -= item.getSpaceBefore() + height
            if y < 46:
                raise ValueError(f"{stem} page {number} overflows near {text[:50]!r}")
            item.drawOn(canvas, MARGIN, y)
            y -= 7
        canvas.setFont("Body", 8)
        canvas.setFillColor(HexColor("#555555"))
        canvas.drawString(MARGIN, 24, f"From Hallucination to Proof · {label}")
        canvas.drawRightString(WIDTH - MARGIN, 24, f"{number} / {len(pages)}")
        canvas.showPage()
    canvas.save()
    (ROOT / f"{stem}.pdf").write_bytes(output.getvalue())


if __name__ == "__main__":
    for name, file in [
        ("Body", "DejaVuSans.ttf"),
        ("Bold", "DejaVuSans-Bold.ttf"),
        ("Mono", "DejaVuSansMono.ttf"),
    ]:
        pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / file)))
    pdfmetrics.registerFontFamily("Body", normal="Body", bold="Bold")
    render("speaker_notes", "Speaker notes")
    render("workshop-agenda", "Presenter cue sheet")
