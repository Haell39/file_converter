import re


def convert_document(
    input_path: str,
    output_path: str,
    input_format: str,
    output_format: str,
) -> None:
    key = (input_format, output_format)
    handlers = {
        ("pdf",  "txt"):  _pdf_to_txt,
        ("docx", "txt"):  _docx_to_txt,
        ("txt",  "pdf"):  _txt_to_pdf,
        ("txt",  "md"):   _copy_as_is,
        ("md",   "html"): _md_to_html,
        ("md",   "txt"):  _md_to_txt,
        ("md",   "pdf"):  _md_to_pdf,
    }
    handler = handlers.get(key)
    if handler is None:
        raise ValueError(f"Unsupported document conversion: {input_format} → {output_format}")
    handler(input_path, output_path)


# ── Helpers ──────────────────────────────────────────────────────────────────

def _pdf_to_txt(src: str, dst: str) -> None:
    import pypdf
    pages = []
    with open(src, "rb") as f:
        reader = pypdf.PdfReader(f)
        for page in reader.pages:
            pages.append(page.extract_text() or "")
    with open(dst, "w", encoding="utf-8") as f:
        f.write("\n\n".join(pages))


def _docx_to_txt(src: str, dst: str) -> None:
    from docx import Document
    doc = Document(src)
    lines = [para.text for para in doc.paragraphs]
    with open(dst, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def _txt_to_pdf(src: str, dst: str) -> None:
    from fpdf import FPDF
    with open(src, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Helvetica", size=11)
    
    for line in text.splitlines():
        clean_line = line.encode('latin-1', 'replace').decode('latin-1')
        if not clean_line.strip():
            pdf.ln(6)
            continue
        try:
            pdf.multi_cell(0, 6, clean_line)
        except Exception:
            max_chars_per_line = 90
            for i in range(0, len(clean_line), max_chars_per_line):
                try:
                    pdf.multi_cell(0, 6, clean_line[i:i+max_chars_per_line])
                except Exception:
                    pass
                    
    pdf.output(dst)


def _copy_as_is(src: str, dst: str) -> None:
    with open(src, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()
    with open(dst, "w", encoding="utf-8") as f:
        f.write(content)


def _md_to_html(src: str, dst: str) -> None:
    import markdown2
    with open(src, "r", encoding="utf-8") as f:
        md = f.read()
    body = markdown2.markdown(
        md,
        extras=["fenced-code-blocks", "tables", "strike", "header-ids"],
    )
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Converted Document</title>
  <style>
    body {{ font-family: system-ui, -apple-system, sans-serif; max-width: 800px;
           margin: 48px auto; padding: 0 24px; line-height: 1.7; color: #1a1a1a; }}
    h1,h2,h3 {{ border-bottom: 1px solid #e5e5e5; padding-bottom: .3em; }}
    code {{ background: #f5f5f5; padding: 2px 5px; border-radius: 4px; font-size: .9em; }}
    pre  {{ background: #f5f5f5; padding: 16px; border-radius: 8px; overflow-x: auto; }}
    blockquote {{ border-left: 3px solid #ccc; margin: 0; padding: 0 1em; color: #555; }}
    table {{ border-collapse: collapse; width: 100%; }}
    th,td {{ border: 1px solid #ddd; padding: 8px 12px; text-align: left; }}
    th {{ background: #f9f9f9; }}
  </style>
</head>
<body>{body}</body>
</html>"""
    with open(dst, "w", encoding="utf-8") as f:
        f.write(html)


def _md_to_txt(src: str, dst: str) -> None:
    with open(src, "r", encoding="utf-8") as f:
        content = f.read()
    content = re.sub(r"#{1,6}\s+", "", content)          # headings
    content = re.sub(r"\*\*(.+?)\*\*", r"\1", content)   # bold
    content = re.sub(r"\*(.+?)\*", r"\1", content)       # italic
    content = re.sub(r"`(.+?)`", r"\1", content)          # inline code
    content = re.sub(r"\[(.+?)\]\(.+?\)", r"\1", content) # links
    content = re.sub(r"!\[.*?\]\(.+?\)", "", content)     # images
    with open(dst, "w", encoding="utf-8") as f:
        f.write(content)


def _md_to_pdf(src: str, dst: str) -> None:
    import re
    from fpdf import FPDF

    with open(src, "r", encoding="utf-8") as f:
        md_content = f.read()

    # Simplificando o MD para extrair o texto limpo para o PDF
    text = re.sub(r"#{1,6}\s+", "", md_content)          # headings
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)   # bold
    text = re.sub(r"\*(.+?)\*", r"\1", text)       # italic
    text = re.sub(r"`(.+?)`", r"\1", text)          # inline code
    text = re.sub(r"\[(.+?)\]\(.+?\)", r"\1", text) # links
    text = re.sub(r"!\[.*?\]\(.+?\)", "", text)     # images

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Helvetica", size=11)
    
    # fpdf's multi_cell will throw "Not enough horizontal space" if a line has no spaces and is longer than the page width.
    for line in text.splitlines():
        clean_line = line.encode('latin-1', 'replace').decode('latin-1')
        
        # Safe default if line is completely empty or just spaces
        if not clean_line.strip():
            pdf.ln(6)
            continue
            
        try:
            pdf.multi_cell(0, 6, clean_line)
        except Exception:
            # Fallback: slice string into smaller pieces if it's too long and causes horizontal space errors
            max_chars_per_line = 90
            for i in range(0, len(clean_line), max_chars_per_line):
                try:
                    pdf.multi_cell(0, 6, clean_line[i:i+max_chars_per_line])
                except Exception:
                    pass # Skip unrenderable slices
        
    pdf.output(dst)
