import random


def load_questions(path):
    """Reads questions from a text file and returns a list of dictionaries."""
    questions = []
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line_num, line in enumerate(file, start=1):
                clean_line = line.strip()

                # Skip empty lines
                if not clean_line:
                    continue

                # Skip lines missing the '|' delimiter and print a warning
                if "|" not in clean_line:
                    print(f"⚠️ Warning: Skipping malformed line {line_num}: '{clean_line}'")
                    continue

                # Split on the first '|' only (in case the question itself contains '|')
                question_text, raw_answers = clean_line.split("|", 1)

                # Stretch Goal: Split answers by comma and clean each one
                accepted_answers = [
                    ans.strip().lower() for ans in raw_answers.split(",") if ans.strip()
                ]

                if not question_text.strip() or not accepted_answers:
                    print(f"⚠️ Warning: Skipping incomplete line {line_num}: '{clean_line}'")
                    continue

                questions.append({
                    "question": question_text.strip(),
                    "answers": accepted_answers,
                    "display_answer": raw_answers.strip()  # Kept for clean display at the end
                })
    except FileNotFoundError:
        print(f"❌ Error: Could not find '{path}'. Make sure it is in the same folder.")

    return questions


def ask_question(q, current_num, total_num):
    """Displays a single question, checks user input, and returns True or False."""
    print(f"\nQuestion {current_num} of {total_num}:")
    print(q["question"])
    user_answer = input("Your answer: ").strip().lower()

    if user_answer in q["answers"]:
        print("✅ Correct!")
        return True
    else:
        print(f"❌ Incorrect! The correct answer was: {q['display_answer']}")
        return False


def get_question_count(max_questions):
    """Prompts the user to choose how many questions they want to answer."""
    while True:
        choice = input(f"\nHow many questions would you like to answer? (1-{max_questions}): ").strip()
        if choice.isdigit():
            count = int(choice)
            if 1 <= count <= max_questions:
                return count
        print(f"Please enter a valid number between 1 and {max_questions}.")


def play_quiz():
    """Main game loop."""
    file_path = "questions.txt"
    all_questions = load_questions(file_path)

    if not all_questions:
        print("No valid questions loaded. Exiting game.")
        return

    print("\n🎉 Welcome to the Python Quiz Game! 🎉")

    while True:
        # Shuffle a copy or the list itself so every round is in a new order
        random.shuffle(all_questions)

        num_to_ask = get_question_count(len(all_questions))
        selected_questions = all_questions[:num_to_ask]

        score = 0
        missed_questions = []

        # Ask questions one by one
        for i, q in enumerate(selected_questions, start=1):
            is_correct = ask_question(q, i, num_to_ask)
            if is_correct:
                score += 1
            else:
                missed_questions.append(q)

        # Calculate and display final results
        percentage = (score / num_to_ask) * 100
        print("\n" + "=" * 40)
        print("🏁 QUIZ COMPLETE! 🏁")
        print(f"Final Score: {score}/{num_to_ask} ({percentage:.1f}%)")
        print("=" * 40)

        # Review missed questions
        if missed_questions:
            print("\n📝 Review the questions you missed:")
            for item in missed_questions:
                print(f"  • Q: {item['question']}")
                print(f"    A: {item['display_answer']}")
        else:
            print("\n🌟 Perfect score! You didn't miss a single question!")

        # Play again loop
        while True:
            again = input("\nPlay again? (y/n): ").strip().lower()
            if again in ("y", "yes"):
                break
            elif again in ("n", "no"):
                print("Thanks for playing! Goodbye! 👋")
                return
            else:
                print("Please enter 'y' or 'n'.")


if __name__ == "__main__":
    play_quiz()