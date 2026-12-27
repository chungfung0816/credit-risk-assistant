#  .venv\Scripts\python -m pip install sentence-transformers

import json

from sentence_transformers import SentenceTransformer

# 1. Load the pieces from step 2
with open("chunks.json", encoding="utf-8") as file:
    chunks = json.load(file)

# 2. Turn every piece into numbers that describe its meaning
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
texts = [chunk["text"] for chunk in chunks]
vectors = model.encode(texts, normalize_embeddings=True)
print("Pieces and numbers per piece:", vectors.shape)


# 3. Find the pieces closest in meaning to a question
def search(question, how_many=3):
    question_vector = model.encode(question, normalize_embeddings=True)
    scores = vectors @ question_vector
    best = scores.argsort()[::-1][:how_many]
    return [(float(scores[i]), chunks[i]) for i in best]


if __name__ == "__main__":
    question = "Who is responsible for approving the credit risk strategy?"
    print("\nQuestion:", question)
    for score, chunk in search(question):
        print("\nScore:", round(score, 2), "| Page:", chunk["page"])
        print(chunk["text"][:200])
