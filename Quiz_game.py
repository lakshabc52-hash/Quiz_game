# Quiz Game Program
def run_quiz():
    score = 0

    # Questions (dictionary format)
    questions = [
        {
            "question": "1. What is the capital of Pakistan?",
            "options": ["A. Karachi", "B. Lahore", "C. Islamabad", "D. Quetta"],
            "answer": "C"
        },
        {
            "question": "2. Which language is used for web apps?",
            "options": ["A. Python", "B. JavaScript", "C. HTML", "D. All of the above"],
            "answer": "D"
        },
        {
            "question": "3. What does CPU stand for?",
            "options": ["A. Central Process Unit", "B. Central Processing Unit", "C. Computer Personal Unit", "D. None"],
            "answer": "B"
        },
        {
            "question": "4. Which one is a database?",
            "options": ["A. MySQL", "B. HTML", "C. CSS", "D. Java"],
            "answer": "A"
        }
    ]

    print("🎯 Welcome to the Quiz Game!\n")

    # Loop through questions
    for q in questions:
        print(q["question"])
        for option in q["options"]:
            print(option)

        user_answer = input("Enter your answer (A/B/C/D): ").upper()

        # Conditional check
        if user_answer == q["answer"]:
            print("✅ Correct!\n")
            score += 1
        else:
            print(f"❌ Wrong! Correct answer is {q['answer']}\n")

    # Final result
    print("📊 Quiz Finished!")
    print(f"Your Score: {score}/{len(questions)}")

    percentage = (score / len(questions)) * 100

    if percentage >= 80:
        print("🏆 Excellent!")
    elif percentage >= 50:
        print("👍 Good job!")
    else:
        print("📚 Try again!")

# Run the quiz
run_quiz()