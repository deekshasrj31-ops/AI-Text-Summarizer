
from document_processor import (
    split_sections,
    summarize_document,
    extract_key_points,
    generate_quiz
)

from conversation import Conversation


def main():

    print("\n========== DOCUMIND AI ==========")
    print("Your Personal AI Document Assistant")

    # Get document path
    file_path = input("\nEnter your .txt file path: ").strip()

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

        if not text.strip():
            print("Error: Document is empty.")
            return

    except FileNotFoundError:
        print("Error: File not found.")
        return

    except OSError as error:
        print(f"File error: {error}")
        return

    # Split document into sections
    sections = split_sections(text)

    print(f"\nDocument divided into {len(sections)} sections.")

    if not sections:
        print("No sections found.")
        return

    # Generate combined summary
    try:
        summary = summarize_document(sections)

    except Exception as error:
        print(f"Summary error: {error}")
        return

    # Create conversation object
    conversation = Conversation(summary)

    # Display menu
    while True:

        print("\n========== DOCUMIND MENU ==========")
        print("1. Summarize Document")
        print("2. Extract Key Points")
        print("3. Generate Quiz")
        print("4. Ask Follow-up Question")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:

            if choice == "1":

                print("\n===== DOCUMENT SUMMARY =====")
                print(summary)

            elif choice == "2":

                print("\n===== KEY POINTS =====")
                points = extract_key_points(summary)
                print(points)

            elif choice == "3":

                print("\n===== QUIZ QUESTIONS =====")
                quiz = generate_quiz(summary)
                print(quiz)

            elif choice == "4":

                question = input("\nAsk your question: ")

                answer = conversation.ask(question)

                print("\n===== DOCUMIND ANSWER =====")
                print(answer)

            elif choice == "5":

                print("\nThank you for using DocuMind AI!")
                break

            else:
                print("Invalid choice. Please select 1 to 5.")

        except Exception as error:
            print(f"Something went wrong: {error}")


if __name__ == "__main__":
    main()
