import json

from pypdf import PdfReader

CHUNK_SIZE = 150  # words in each piece
OVERLAP = 30      # words repeated from the piece before


def split_text(text):
    words = text.split()
    pieces = []
    start = 0
    while start < len(words):
        pieces.append(" ".join(words[start:start + CHUNK_SIZE]))
        if start + CHUNK_SIZE >= len(words):
            break
        start = start + CHUNK_SIZE - OVERLAP
    return pieces


# 1. Cut every page into pieces, and remember the page number
reader = PdfReader("documents/credit-risk.pdf")
chunks = []
for number, page in enumerate(reader.pages, start=1):
    if number < 5:
        continue  # skip the cover and contents pages
    for piece in split_text(page.extract_text()):
        chunks.append({"page": number, "text": piece})

# 2. Save the pieces to a file for the next step
with open("chunks.json", "w", encoding="utf-8") as file:
    json.dump(chunks, file, indent=2, ensure_ascii=False)

print("Pieces:", len(chunks))
print("First piece is from page", chunks[0]["page"])
print(chunks[0]["text"][:300])