
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")


def summarize(text):
    """Generate a summary in exactly 3 bullet points."""

    if not API_KEY:
        raise ValueError("Gemini API key is missing. Check your .env file.")

    if not text.strip():
        raise ValueError("Input text cannot be empty.")

    client = genai.Client(api_key=API_KEY)

    prompt = f"""
    Summarize the following text in exactly 3
    clear and concise bullet points.

    Text:
    {text}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    if not response.text:
        raise RuntimeError("The AI returned an empty response.")

    return response.text


def main():
    print("===== AI TEXT SUMMARIZER =====")
    print("Enter a .txt file path or type 'quit' to exit.")

    while True:
        file_path = input("\nFile path: ").strip()

        if file_path.lower() == "quit":
            print("Thank you for using AI Text Summarizer!")
            break

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                text = file.read()

            summary = summarize(text)

            print("\n===== SUMMARY =====")
            print(summary)

        except FileNotFoundError:
            print("Error: File not found. Check the file path.")

        except ValueError as error:
            print(f"Input Error: {error}")

        except Exception as error:
            print(f"Something went wrong: {error}")


if __name__ == "__main__":
    main()
