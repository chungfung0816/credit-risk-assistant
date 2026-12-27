import torch
from transformers import pipeline

from search import search

torch.set_num_threads(2)  # leave some of the processor free for your laptop

MIN_SCORE = 0.3  # below this, the document probably doesn't cover the question

writer = pipeline("text-generation", model="Qwen/Qwen2.5-0.5B-Instruct", dtype="auto")

RULES = (
    "Answer the question using only the text provided. "
    "Reply in one or two short sentences. "
    "If the text does not contain the answer, reply exactly: I don't know."
)


def answer(question):
    # 1. Find the best pieces, and stop if nothing is close enough
    results = search(question, how_many=2)

    if results[0][0] < MIN_SCORE:
        return "I don't know. The document doesn't seem to cover this.", []

    # 2. Give the pieces and the question to the language model
    context = "\n\n".join(chunk["text"] for score, chunk in results)
    messages = [
        {"role": "system", "content": RULES},
        {"role": "user", "content": f"Text:\n{context}\n\nQuestion: {question}"},
    ]
    output = writer(messages, max_new_tokens=100, do_sample=False)
    reply = output[0]["generated_text"][-1]["content"]

    # 3. Return the answer with the pages it was given
    pages = sorted({chunk["page"] for score, chunk in results})
    return reply, pages


if __name__ == "__main__":
    questions = [
        "Who is responsible for approving the credit risk strategy?",
        "How do I bake a chocolate cake?",
    ]
    for question in questions:
        reply, pages = answer(question)
        print("\nQuestion:", question)
        print("Answer:", reply)
        print("Pages searched:", pages)
