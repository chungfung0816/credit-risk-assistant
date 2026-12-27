# Credit risk assistant

**In short:** ask a question about credit risk, and it finds the right part of a banking document, answers, and shows the pages it searched. If the document doesn't cover the question, it aims to say "I don't know".

## Part of a series

1. [Credit risk service](https://github.com/chungfung0816/credit-risk-service): predicts who may miss a payment
2. **Credit risk assistant** (this project): answers questions from a credit risk document
3. **Credit risk platform** (planned): retrains and monitors the model automatically

## How it works

| Step | File | What it does |
|---|---|---|
| 1. Read | `read_docs.py` | Gets the text out of the PDF |
| 2. Split | `split_docs.py` | Cuts it into 72 pieces of up to 150 words, with 30 words of overlap |
| 3. Search | `search.py` | Finds the pieces closest in meaning to the question |
| 4. Answer | `answer.py` | A small language model answers using only those pieces |
| 5. Measure | `measure.py` | Tests the search with 15 questions |

This method is called RAG (retrieval-augmented generation).

## Results

A question is refused when its best score is below the limit.

| Limit | Found the right page | Refused correctly |
|---|---|---|
| 0.3 | 9 of 10 | 3 of 5 |
| **0.4 (chosen)** | 7 of 10 | **5 of 5** |

I chose 0.4 because, for a bank, saying "I don't know" is safer than making up an answer.

## What went wrong, and what I learned

- **The first model was too heavy.** Qwen2.5-1.5B crashed my laptop, so I switched to the 0.5B version, which used about half the memory in testing.
- **The smaller model made up an answer.** Asked what interest rate to charge on a credit card, it said "at least 8% per annum", which is not in the document. Raising the limit to 0.4 blocks this question.
- **A high score can still be wrong.** "Who should implement the credit risk strategy?" had the highest score, 0.77, but found page 6 instead of page 7.

## How to run it (Windows)

    py -m venv .venv
    .venv\Scripts\python -m pip install -r requirements.txt

Download [Principles for the management of credit risk](https://www.bis.org/publications/202504-guidelines-principles-management-credit-risk.pdf) and save it as `documents/credit-risk.pdf`. Then:

    .venv\Scripts\python split_docs.py
    .venv\Scripts\python answer.py
    .venv\Scripts\python measure.py

## Limits and next steps

- 15 questions is a small test, and I chose the limit using the same questions. New questions may do worse.
- I measured the search, not the wording of the answers.
- It reads one document, in English.
- Next: add more test questions, and try a stronger model on Amazon Bedrock.