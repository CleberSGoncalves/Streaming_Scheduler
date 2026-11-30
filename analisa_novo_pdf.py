import pypdfium2 as pdfium
import re

doc = pdfium.PdfDocument("latest_bsa_new.pdf")
full_text = ""
for p in doc:
    full_text += p.get_textpage().get_text_bounded() + "\n"

print(f"Total caracteres: {len(full_text)}")
matches = []
for line in full_text.split("\n"):
    line_s = line.strip()
    if any(k in line_s.lower() for k in ["santos", "corinthians", "vitória", "vitoria", "atlético", "atletico"]):
        if " x " in line_s:
            matches.append(line_s)

print(f"Total linhas de jogos encontradas com esses times: {len(matches)}")
for m in matches[-35:]:
    print(m)
