#!/usr/bin/env python3
"""
render_teardown.py — turn a pricing-teardown memo (.md, in the iy-pricing-teardown
format) into the IY-branded deliverable: a self-contained HTML file and a Letter PDF.

Usage:
    python3 render_teardown.py Teardown_Lindy_2026-10-13.md
    python3 render_teardown.py memo.md --out /path/to/outdir --no-pdf

Needs: python3, the `markdown` package (pip install markdown), and Playwright with
Chromium for the PDF step (pip install playwright && playwright install chromium).
qpdf is used to join the cover and the interior when it is on PATH; otherwise the
PDF is produced in one pass and the running footer is simply omitted.

The memo's shape is fixed by the skill:
    # Pricing teardown: <Product> (<Vendor>)
    Prepared for: ...
    Read date: ... · Pricing page: ...
    Index category: ... · Comparison set: ... · Scope: ...
    ## The read / ## 1. The model / ## 2. The meter / ## 3. What the page commits you to
    ## 4. Three changes that would move revenue (### 1. ... [RECOMMENDATION]) / ## Evidence / ## Edges
    Full version only, after Part 4: ## 5. The recommended structure, and ## Session (the
    60-minute agenda) after Edges. The cover's contents block is built from whatever
    sections the memo has, so a four-part memo lists 01-04 and a full version lists 05.
"""
import argparse
import base64
import html
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:
    import markdown
except ImportError:  # pragma: no cover
    sys.exit("The `markdown` package is missing: pip install markdown")

KIT = Path(__file__).resolve().parent
FONTS = {
    "FONT_BOLDONSE": "Boldonse-Regular.ttf",
    "FONT_JBM_400": "JetBrainsMono-Regular.ttf",
    "FONT_JBM_500": "JetBrainsMono-Medium.ttf",
    "FONT_JBM_600": "JetBrainsMono-SemiBold.ttf",
    "FONT_JBM_700": "JetBrainsMono-Bold.ttf",
}
LABELS = ("OBSERVED", "ANALYSIS", "MODELED", "RECOMMENDATION", "REPORTED", "RESEARCH")
METER_KEYS = (
    "Billable unit", "In-plan unit price", "Top-up / overage", "Spread",
    "Countable before purchase", "Rises with value", "Variance carried by",
)
MD_EXT = ["tables", "sane_lists"]


# ----------------------------------------------------------------------------- helpers
def font_data_uri(name: str) -> str:
    p = KIT / "fonts" / name
    if not p.exists():
        return ""  # CSS falls back to the system stack named in the template
    return "data:font/ttf;base64," + base64.b64encode(p.read_bytes()).decode("ascii")


def chip(label: str) -> str:
    return f'<span class="lbl lbl-{label.lower()}">{label}</span>'


def labelize(h: str) -> str:
    """Turn [OBSERVED]-style labels (bare or inside <code>) into chips."""
    pat = "|".join(LABELS)
    h = re.sub(rf"<code>\[({pat})\]</code>", lambda m: chip(m.group(1)), h)
    h = re.sub(rf"\[({pat})\]", lambda m: chip(m.group(1)), h)
    # keep a chip and the punctuation that follows it on one line
    h = re.sub(r'(<span class="lbl[^"]*">[A-Z]+</span>)([.,;:)])',
               r'<span style="white-space:nowrap">\1\2</span>', h)
    return h


def derived_marks(h: str) -> str:
    return h.replace("⌁", '<span class="derived">⌁</span>')


def md(text: str) -> str:
    return labelize(derived_marks(markdown.markdown(text, extensions=MD_EXT)))


def space_bold_leads(text: str) -> str:
    """A line that starts with **Key:** directly under another line would be merged
    into the previous paragraph by Markdown. Give each its own paragraph."""
    out, prev = [], ""
    for line in text.splitlines():
        if re.match(r"^\*\*[^*]+:\*\*", line) and prev.strip():
            out.append("")
        out.append(line)
        prev = line
    return "\n".join(out)


# ----------------------------------------------------------------------------- parsing
def parse_header(block: str) -> dict:
    meta = {"PRODUCT": "", "VENDOR": "", "PREPARED_FOR": "", "READ_DATE": "",
            "PRICING_PAGE": "", "CATEGORY": "", "COMPARISON_SET": "", "SCOPE": ""}
    m = re.search(r"^#\s+Pricing teardown:\s*(.+?)\s*(?:\((.+?)\))?\s*$", block, re.M)
    if m:
        meta["PRODUCT"] = m.group(1).strip()
        meta["VENDOR"] = (m.group(2) or "").strip()
    keymap = {
        "prepared for": "PREPARED_FOR", "read date": "READ_DATE", "pricing page": "PRICING_PAGE",
        "index category": "CATEGORY", "comparison set": "COMPARISON_SET", "scope": "SCOPE",
    }
    for line in block.splitlines():
        if line.startswith("#"):
            continue
        for piece in re.split(r"\s+·\s+", line):
            if ":" not in piece:
                continue
            k, v = piece.split(":", 1)
            key = keymap.get(k.strip().lower())
            if key:
                meta[key] = v.strip()
    return meta


def split_sections(body: str):
    """Yield (heading, text) for each '## ' section, in order."""
    parts = re.split(r"^##\s+(?=\S)", body, flags=re.M)
    for chunk in parts[1:]:
        heading, _, text = chunk.partition("\n")
        yield heading.strip(), text.strip("\n")


# ----------------------------------------------------------------------------- renderers
def render_read(text: str) -> str:
    return f'<section class="read"><div class="eyebrow">The read</div>{md(text)}</section>'


def render_meter_spec(text: str) -> str:
    """Pull the two spec lines out of Part 2 and render them as a spec block."""
    lines = text.splitlines()
    spec, rest = [], []
    for ln in lines:
        if any(ln.strip().startswith(k + ":") for k in METER_KEYS):
            spec.append(ln.strip())
        else:
            rest.append(ln)
    if not spec:
        return md(text)
    keypat = "|".join(re.escape(k) for k in METER_KEYS)
    rows = []
    for ln in spec:
        ln = html.escape(ln)
        ln = re.sub(rf"({keypat}):", r'<b>\1</b>', ln)
        rows.append(f'<div class="spec-line">{derived_marks(ln)}</div>')
    spec_html = '<div class="spec">' + "".join(rows) + "</div>"
    return spec_html + md("\n".join(rest).strip())


def render_changes(text: str) -> str:
    chunks = re.split(r"^###\s+(?=\S)", text, flags=re.M)
    lead = md(chunks[0]) if chunks[0].strip() else ""
    cards = []
    for chunk in chunks[1:]:
        head, _, body = chunk.partition("\n")
        head = head.strip()
        label = ""
        lm = re.search(r"\[(" + "|".join(LABELS) + r")\]\s*$", head)
        if lm:
            label = chip(lm.group(1))
            head = head[: lm.start()].rstrip()
        nm = re.match(r"^(\d+)\.\s+(.*)$", head)
        num, title = (nm.group(1), nm.group(2)) if nm else ("", head)
        body_html = md(space_bold_leads(body.strip()))
        cards.append(
            '<article class="change">'
            '<div class="change-head">'
            f'<div class="change-num">{html.escape(num)}</div>'
            f'<h3>{html.escape(title)}</h3>'
            f'<div>{label}</div>'
            "</div>"
            f"{body_html}"
            "</article>"
        )
    return lead + "".join(cards)


def render_evidence(text: str) -> str:
    h = md(text)
    # bare label words in the last column of the evidence table
    pat = "|".join(LABELS)
    h = re.sub(rf"<td>({pat})</td>", lambda m: f"<td>{chip(m.group(1))}</td>", h)
    return h


def render_part(num: str, title: str, inner: str, extra_class: str = "") -> str:
    n = num.zfill(2) if num else ""
    numdiv = f'<div class="part-num">{n}</div>' if n else '<div class="part-num"></div>'
    return (
        f'<section class="part part-{num or title.lower()} {extra_class}">'
        f'<div class="part-head">{numdiv}<h2>Part {n}<span class="sub">{html.escape(title)}</span></h2></div>'
        f"{inner}</section>"
    ) if n else (
        f'<section class="part {extra_class}">'
        f'<div class="part-head"><div class="part-num"></div><h2>{html.escape(title)}</h2></div>'
        f"{inner}</section>"
    )


def render_body(body: str) -> str:
    out = []
    for heading, text in split_sections(body):
        hl = heading.lower()
        nm = re.match(r"^(\d+)\.\s+(.*)$", heading)
        if hl == "the read":
            out.append(render_read(text))
        elif nm:
            num, title = nm.group(1), nm.group(2)
            if num == "2":
                inner = render_meter_spec(text)
            elif num == "4":
                inner = render_changes(text)
            else:
                inner = md(space_bold_leads(text))
            out.append(render_part(num, title, inner))
        elif hl == "evidence":
            out.append(render_part("", "Evidence", render_evidence(text), "evidence"))
        elif hl == "edges":
            out.append(render_part("", "Edges", md(text), "edges"))
        else:
            out.append(render_part("", heading, md(space_bold_leads(text))))
    return "\n".join(out)


# ----------------------------------------------------------------------------- build
SPEC_CSS = """
.spec { border: 1px solid var(--jet); padding: 0.12in 0.16in; margin: 0 0 0.16in 0; font-size: 9pt; line-height: 1.7; break-inside: avoid; }
.spec b { font-weight: 600; letter-spacing: 0.12em; text-transform: uppercase; font-size: 7.25pt; }
"""


def render_contents(body: str) -> str:
    """Cover contents block, built from the memo's own sections.

    Numbered parts list as 01..0n; the unnumbered sections after them (Evidence,
    Edges, Session) share one trailing row. A four-part memo lists 01-04 and
    'Evidence · Edges'; a full-version memo lists 05 and 'Evidence · Edges · Session'.
    """
    rows, tail = [], []
    for heading, _ in split_sections(body):
        nm = re.match(r"^(\d+)\.\s+(.*)$", heading)
        if nm:
            rows.append((nm.group(1).zfill(2), nm.group(2)))
        elif heading.lower() != "the read":
            tail.append(heading)
    out = [
        f'    <div class="row"><span class="n">{html.escape(n)}</span><span>{html.escape(t)}</span></div>'
        for n, t in rows
    ]
    if tail:
        out.append(
            '    <div class="row"><span class="n">&nbsp;</span><span>'
            + html.escape(" · ".join(tail))
            + "</span></div>"
        )
    return "\n".join(out)


def build_html(memo_path: Path) -> tuple[str, dict]:
    raw = memo_path.read_text(encoding="utf-8")
    first = re.search(r"^##\s", raw, re.M)
    header, body = (raw[: first.start()], raw[first.start():]) if first else (raw, "")
    meta = parse_header(header)
    template = (KIT / "template.html").read_text(encoding="utf-8")

    domain = re.sub(r"^https?://(www\.)?", "", meta["PRICING_PAGE"]).split("/")[0]
    vendor_line = meta["VENDOR"] or meta["PRODUCT"]
    if domain:
        vendor_line = f"{vendor_line} · {domain}"

    fills = {
        "DOC_TITLE": f"Pricing teardown: {meta['PRODUCT']} · IgnatiusTheYoungerAI",
        "PRODUCT": html.escape(meta["PRODUCT"]),
        "VENDOR_LINE": html.escape(vendor_line),
        "PREPARED_FOR": html.escape(meta["PREPARED_FOR"] or "public read"),
        "READ_DATE": html.escape(meta["READ_DATE"]),
        "PRICING_PAGE": html.escape(meta["PRICING_PAGE"]),
        "CATEGORY": html.escape(meta["CATEGORY"]),
        "COMPARISON_SET": html.escape(meta["COMPARISON_SET"]),
        "SCOPE": html.escape(meta["SCOPE"]),
        "YEAR": (meta["READ_DATE"] or "")[:4],
        "BODY": render_body(body),
        "CONTENTS": render_contents(body),
    }
    for k, f in FONTS.items():
        fills[k] = font_data_uri(f)

    out = template.replace("</style>", SPEC_CSS + "</style>", 1)
    for k, v in fills.items():
        out = out.replace("{{" + k + "}}", v)
    return out, meta


def footer_template(meta: dict) -> str:
    left = html.escape(f"IGNATIUSTHEYOUNGERAI · PRICING TEARDOWN: {meta['PRODUCT'].upper()}")
    right = html.escape(f"READ {meta['READ_DATE']} · ")
    return (
        '<div style="font-family: ui-monospace, Menlo, Consolas, monospace; font-size: 6.5px; '
        'letter-spacing: 0.14em; color: #787A76; width: 100%; padding: 0 0.7in; '
        'display: flex; justify-content: space-between;">'
        f"<span>{left}</span><span>{right}<span class=\"pageNumber\"></span></span></div>"
    )


def build_pdf(html_path: Path, pdf_path: Path, meta: dict) -> None:
    from playwright.sync_api import sync_playwright

    tmp_cover = pdf_path.with_suffix(".cover.pdf")
    tmp_body = pdf_path.with_suffix(".body.pdf")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(html_path.resolve().as_uri(), wait_until="load")
        page.emulate_media(media="print")
        page.wait_for_timeout(300)  # let embedded fonts settle
        common = dict(prefer_css_page_size=True, print_background=True)
        if shutil.which("qpdf"):
            page.pdf(path=str(tmp_cover), page_ranges="1", **common)
            page.pdf(
                path=str(tmp_body), page_ranges="2-", display_header_footer=True,
                header_template="<span></span>", footer_template=footer_template(meta), **common,
            )
            browser.close()
            subprocess.run(
                ["qpdf", "--empty", "--pages", str(tmp_cover), str(tmp_body), "--", str(pdf_path)],
                check=True,
            )
            tmp_cover.unlink(missing_ok=True)
            tmp_body.unlink(missing_ok=True)
        else:
            page.pdf(path=str(pdf_path), **common)
            browser.close()


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("memo", help="path to the teardown memo (.md)")
    ap.add_argument("--out", help="output directory (default: beside the memo)")
    ap.add_argument("--no-pdf", action="store_true", help="write the HTML only")
    args = ap.parse_args()

    memo = Path(args.memo)
    outdir = Path(args.out) if args.out else memo.parent
    outdir.mkdir(parents=True, exist_ok=True)

    html_out, meta = build_html(memo)
    stem = memo.stem
    html_path = outdir / f"{stem}.html"
    html_path.write_text(html_out, encoding="utf-8")
    print(f"HTML  {html_path}")

    if not args.no_pdf:
        pdf_path = outdir / f"{stem}.pdf"
        build_pdf(html_path, pdf_path, meta)
        print(f"PDF   {pdf_path}")


if __name__ == "__main__":
    main()
