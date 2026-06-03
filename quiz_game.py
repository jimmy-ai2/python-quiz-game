def run_quiz():
    # Quiz questions, options, and correct answers
    quiz_data = [
        {
            "question": "Which keyword is used to create a function in Python?",
            "options": ["A) func", "B) define", "C) def", "D) function"],
            "answer": "C",
        },
        {
            "question": "What is the correct file extension for Python files?",
            "options": ["A) .py", "B) .pt", "C) .pyt", "D) .python"],
            "answer": "A",
        },
        {
            "question": "Which data type is used to store text in Python?",
            "options": ["A) int", "B) str", "C) text", "D) char"],
            "answer": "B",
        },
        {
            "question": "How do you start a single-line comment in Python?",
            "options": ["A) //", "B) /*", "C) <!--", "D) #"],
            "answer": "D",
        },
        {
            "question": "Which of the following data types is immutable in Python?",
            "options": ["A) List", "B) Dictionary", "C) Set", "D) Tuple"],
            "answer": "D",
        },
        {
            "question": "What does the expression 3**2 evaluate to in Python?",
            "options": ["A) 6", "B) 9", "C) 5", "D) 8"],
            "answer": "B",
        },
        {
            "question": "What is the output of the following code snippet?  print(type([]))",
            "options": [
                "A) <class 'tuple'>",
                "B) <class 'dict'>",
                "C) <class 'list'>",
                "D) <class 'set'>",
            ],
            "answer": "C",
        },
    ]

    # Choice to play
    answer = input("Do you want to play? (Yes or No) ")
    if answer.lower() != "yes":
        quit()

    # Initialize variables
    score = 0
    total_questions = len(quiz_data)

    print("====================================")
    print("      WELCOME TO THE PYTHON QUIZ     ")
    print("====================================\n")

    # Loop through each question
    for index, q_item in enumerate(quiz_data, 1):
        print(f"Question {index}: {q_item['question']}")

        # Print the choices
        for option in q_item["options"]:
            print(option)

        # Get input and validate choices
        while True:
            user_guess = input("Your answer (A, B, C, or D): ").strip().upper()
            if user_guess in ["A", "B", "C", "D"]:
                break
            print("Invalid input. Please type A, B, C, or D.")

        # Check if the answer is correct
        if user_guess == q_item["answer"]:
            print("✅ Correct!\n")
            score += 1
        else:
            print(f"❌ Incorrect. The correct answer was {q_item['answer']}.\n")

        print("-" * 36)

    # Display final results and statistics
    print("\n====================================")
    print("            QUIZ RESULTS            ")
    print("====================================")
    print(f"Final Score: {score} out of {total_questions}")

    percentage = (score / total_questions) * 100
    print(f"Accuracy Rate: {percentage:.1f}%")

    if percentage == 100:
        print("Perfect score! You are a Python expert!")
    elif percentage >= 70:
        print("Great job! You have a strong foundation.")
    else:
        print("Keep practicing! Consistency is key.")
    print("====================================")


# Execute the quiz game
if __name__ == "__main__":
    run_quiz()
