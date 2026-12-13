# Python CLI Quiz Game

A command-line quiz game built in Python that loads questions from a text file, randomizes their order, evaluates user input case-insensitively, and displays final scores alongside missed questions.

## Features
- **File Parsing & Error Handling:** Reads `question|answer` pairs from `questions.txt` and safely skips blank or malformed lines.
- **Multiple Accepted Answers:** Supports comma-separated valid answers (e.g., `7,seven`).
- **Randomized Rounds:** Shuffles questions on every run and lets the user choose how many to answer.
- **Score & Review:** Displays total score, percentage, and a review list of any missed questions.

## How to Run
1. Ensure `quiz.py` and `questions.txt` are in the same directory.
2. Run the script in your terminal:
   ```bash
   python quiz.py
