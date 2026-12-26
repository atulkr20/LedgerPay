from search import search

tests = [
    ("Can I retry a failed payment?", "Is it safe to retry"),
    ("Why did I get a 409?", "Request already processing"),
    ("Do I need a special header to send money?", "Idempotency key"),
    ("I don't have enough balance, what happens?", "Insufficient funds"),
    ("The receiver account is missing", "Account not found"),
    ("Can I transfer zero rupees?", "Invalid input"),
]

passed = 0
for question, expected_heading in tests:
    results = search(question)
    top_content = results[0][1]

    if top_content.startswith(expected_heading):
        passed = passed + 1
        print("PASS:", question)
    else:
        print("FAIL:", question, "-> got", top_content.splitlines()[0])

print(f"Score: {passed}/{len(tests)}")