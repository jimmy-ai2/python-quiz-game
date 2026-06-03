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
        {
            "question": "Which built-in function returns the length of a list?",
            "options": ["A) size()", "B) count()", "C) len()", "D) length()"],
            "answer": "C",
        },
        {
            "question": "What will `bool(0)` evaluate to in Python?",
            "options": ["A) True", "B) None", "C) 0", "D) False"],
            "answer": "D",
        },
        {
            "question": "Which loop is guaranteed to execute at least once?",
            "options": [
                "A) for loop",
                "B) while loop",
                "C) Python has no such loop",
                "D) do-while loop",
            ],
            "answer": "C",
        },
        {
            "question": "How do you add an item to the end of a list in Python?",
            "options": [
                "A) list.add()",
                "B) list.append()",
                "C) list.push()",
                "D) list.insert()",
            ],
            "answer": "B",
        },
        {
            "question": "What keyword is used to handle exceptions in Python?",
            "options": ["A) catch", "B) error", "C) rescue", "D) except"],
            "answer": "D",
        },
        {
            "question": "What is the output of `print(10 // 3)`?",
            "options": ["A) 3.33", "B) 4", "C) 3", "D) 1"],
            "answer": "C",
        },
        {
            "question": "Which of these is used to define a class in Python?",
            "options": ["A) def", "B) class", "C) object", "D) struct"],
            "answer": "B",
        },
        {
            "question": "What does `range(5)` produce?",
            "options": [
                "A) [1, 2, 3, 4, 5]",
                "B) [0, 1, 2, 3, 4, 5]",
                "C) [0, 1, 2, 3, 4]",
                "D) [1, 2, 3, 4]",
            ],
            "answer": "C",
        },
        {
            "question": "Which method removes and returns the last item in a list?",
            "options": [
                "A) list.delete()",
                "B) list.remove()",
                "C) list.pop()",
                "D) list.discard()",
            ],
            "answer": "C",
        },
        {
            "question": "What is the correct way to open a file for reading in Python?",
            "options": [
                "A) open('file.txt', 'w')",
                "B) open('file.txt', 'r')",
                "C) open('file.txt', 'x')",
                "D) open('file.txt', 'a')",
            ],
            "answer": "B",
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
