#   py -m venv .venv
#  .venv\Scripts\python -m pip install pypdf

from pypdf import PdfReader

# 1. Open the PDF
reader = PdfReader("documents/credit-risk.pdf")
print("Pages:", len(reader.pages))

# 2. Take the text out of each page
pages = [page.extract_text() for page in reader.pages]

# 3. Look at the start of a page in the middle
middle = len(pages) // 2
print("\nPage", middle + 1)
print(pages[middle][:600])

# 4. Count the words in the whole document
total = 0
for text in pages:
    total = total + len(text.split())
print("\nTotal words:", total)