# 🎯 Python Quiz Game

A beginner-friendly command-line quiz game that tests Python fundamentals knowledge. Players answer multiple-choice questions and receive instant feedback, a final score, and a performance rating at the end.

---

## ✨ Features

- **Multiple-Choice Format:** Seven Python fundamentals questions, each with four labeled options (A–D), keeping the experience structured and familiar.
- **Input Validation:** Rejects invalid entries and re-prompts the user until a valid option (A, B, C, or D) is provided — no crashes on bad input.
- **Instant Feedback:** Displays a ✅ for correct answers or an ❌ with the correct answer revealed for wrong ones, so players learn as they go.
- **Score Tracking:** Maintains a running score throughout the session and calculates a final accuracy percentage upon completion.
- **Performance Rating:** Delivers a contextual message based on the player's final score — Perfect, Great, or Keep Practicing — to encourage improvement.
- **Play Prompt:** Greets the user with an opt-in prompt before starting, allowing them to exit gracefully without forcing them into the game.

---

## 🛠 Tech Stack

- **Python 3:** Core language powering all game logic, input handling, and output formatting.
  - **`input()` / `print()`:** Drive the entire CLI interaction loop.
  - **f-Strings:** Used throughout for clean, readable dynamic output.
  - **Lists & Dictionaries:** Quiz data is stored as a list of dictionaries, making it easy to scale questions without restructuring code.
  - **`enumerate()`:** Powers the question counter for natural 1-based indexing during the loop.
  - **`while` Loop:** Handles the input validation retry logic cleanly within each question cycle.

---

## 📖 How to Use

1. **Run the Script:** Execute the file from your terminal with `python quiz_game.py`.
2. **Opt In:** Type `Yes` when prompted to begin the quiz.
3. **Answer Questions:** For each question, enter `A`, `B`, `C`, or `D` and press Enter.
4. **Review Feedback:** Read the instant response after each answer to track your understanding.
5. **See Your Results:** After all seven questions, your final score, accuracy rate, and performance message will be displayed.

---

## 🔮 Future Improvements

- **Question Bank Expansion:** Add more questions covering additional Python topics like loops, OOP, and error handling.
- **Difficulty Levels:** Introduce Easy, Medium, and Hard tiers so players can progress as their skills improve.
- **Randomized Order:** Shuffle questions and answer options on each run to prevent memorization and keep the game fresh.
- **High Score Tracking:** Persist top scores to a local file so players can track improvement across multiple sessions.
- **Timed Mode:** Add a per-question countdown timer to increase challenge and simulate real quiz conditions.

---

## 👤 About

This project was developed as a foundational Python exercise to demonstrate core programming concepts including data structures, control flow, and user input handling. It prioritizes **clean, readable logic** — showing that even simple scripts can be well-structured and user-friendly.
