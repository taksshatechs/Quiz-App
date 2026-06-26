questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A. Berlin", "B. Madrid", "C. Paris", "D. Rome"],
        "answer": "C"
    },
    {
        "question": "Which planet is closest to the Sun?",
        "options": ["A. Earth", "B. Venus", "C. Mars", "D. Mercury"],
        "answer": "D"
    },
    {
        "question": "What is 12 x 12?",
        "options": ["A. 124", "B. 144", "C. 132", "D. 154"],
        "answer": "B"
    },
    {
        "question": "Who wrote 'Romeo and Juliet'?",
        "options": ["A. Dickens", "B. Hemingway", "C. Shakespeare", "D. Austen"],
        "answer": "C"
    },
    {
        "question": "What is the chemical symbol for water?",
        "options": ["A. O2", "B. CO2", "C. H2O", "D. HO"],
        "answer": "C"
    },
]

def run_quiz():
    print("=" * 40)
    print("       📝 Simple Quiz App")
    print("=" * 40)

    score = 0

    for i, q in enumerate(questions, 1):
        print(f"\nQ{i}: {q['question']}")
        for opt in q['options']:
            print(f"  {opt}")

        answer = input("Your answer (A/B/C/D): ").strip().upper()

        if answer == q['answer']:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! The answer was {q['answer']}.")

    print("\n" + "=" * 40)
    print(f"  Your Score: {score}/{len(questions)}")
    if score == len(questions):
        print("  Perfect score! 🎉")
    elif score >= len(questions) // 2:
        print("  Good job! 👍")
    else:
        print("  Better luck next time!")
    print("=" * 40)

if __name__ == "__main__":
    run_quiz()
