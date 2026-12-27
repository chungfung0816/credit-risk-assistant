from search import search

MIN_SCORE = 0.3  # the same number as in answer.py
HOW_MANY = 2  # how many pieces to look at

# 1. Questions the document answers, with the correct page
in_document = [
    ("Who is responsible for approving the credit risk strategy?", 6),
    ("Who should implement the credit risk strategy?", 7),
    ("What extra risks come with lending to foreign borrowers?", 8),
    ("Can collateral replace a full check of the borrower?", 10),
    ("What is an internal risk rating system used for?", 14),
    ("How often should a borrower's rating be reviewed?", 15),
    ("Who should receive the results of stress tests?", 16),
    ("Who should the credit review function report to?", 17),
    ("What does a workout section do?", 18),
    ("What should supervisors do if a bank's system is not effective?", 19),
]

# 2. Questions the document does not answer
not_in_document = [
    "How do I bake a chocolate cake?",
    "What is the weather in Kuala Lumpur today?",
    "Who won the last World Cup?",
    "What interest rate should a bank charge on a credit card?",
    "How much salary does a credit officer earn?",
]

# 3. Did the search find the correct page, with a high enough score?
found = 0
for question, correct_page in in_document:
    results = search(question, how_many=HOW_MANY)
    score = results[0][0]
    pages = [chunk["page"] for _, chunk in results]
    ok = score >= MIN_SCORE and correct_page in pages
    found = found + ok
    print("OK  " if ok else "MISS", round(score, 2), "pages", pages, "|", question)

# 4. Did it refuse the questions it can't answer?
print()
refused = 0
for question in not_in_document:
    score = search(question, how_many=1)[0][0]
    ok = score < MIN_SCORE
    refused = refused + ok
    print("OK  " if ok else "MISS", round(score, 2), "|", question)

print("\nFound the right page:", found, "of", len(in_document))
print("Refused correctly:", refused, "of", len(not_in_document))
