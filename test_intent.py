from intent_and_safety import detect_intent


def run_tests():
    test_cases = [
        "top 5 users",
        "give sql for top 5 users",
        "only query for top users",
        "delete all data",
        "how to cook pasta",
        "what tables exist"
    ]

    for q in test_cases:
        print(f"Input: {q}")
        print(f"Intent: {detect_intent(q)}")
        print("-" * 40)


if __name__ == "__main__":
    run_tests()