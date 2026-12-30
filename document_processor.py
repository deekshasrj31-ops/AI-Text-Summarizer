
import os
import re
from dotenv import load_dotenv
from google import genai

from prompts import (
    SYSTEM_PROMPT,
    summarize,
    key_points,
    generate_questions
)


# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key is missing. Check your .env file.")

# Create Gemini client
client = genai.Client(api_key=API_KEY)


# STEP 1: Split document into sections

def split_sections(text):
    """
    Split a document into smaller sections
    using headings or blank lines.
    """

    sections = re.split(r'\n(?=#{1,6}\s)', text)

    sections = [
        section.strip()
        for section in sections
        if section.strip()
    ]

    # If headings are not found, split by paragraphs
    if len(sections) <= 1:
        sections = re.split(r'\n\s*\n', text)

        sections = [
            section.strip()
            for section in sections
            if section.strip()
        ]

    return sections


# STEP 2: Summarize each section and combine

def summarize_document(sections):
    """
    Summarize each section individually
    and combine all summaries into one final summary.
    """

    if not sections:
        raise ValueError("No sections found in the document.")

    section_summaries = []

    # Summarize each section
    for index, section in enumerate(sections, start=1):

        print(f"Summarizing section {index}...")

        prompt = summarize(section)

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=SYSTEM_PROMPT + "\n" + prompt
        )

        if not response.text:
            raise RuntimeError(
                f"Empty response for section {index}."
            )

        section_summaries.append(response.text)

    # Combine all section summaries
    combined_text = "\n".join(section_summaries)

    final_prompt = f"""
    Combine the following section summaries
    into one coherent and meaningful summary.

    Avoid repetition and retain all important information.

    Section Summaries:
    {combined_text}
    """

    final_response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=SYSTEM_PROMPT + "\n" + final_prompt
    )

    if not final_response.text:
        raise RuntimeError("Final summary is empty.")

    return final_response.text


# STEP 3: Extract key points

def extract_key_points(combined_summary):
    """
    Extract 5 to 8 important key points
    from the combined document summary.
    """

    print("Extracting key points...")

    prompt = key_points(combined_summary)

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=SYSTEM_PROMPT + "\n" + prompt
    )

    if not response.text:
        raise RuntimeError("Could not generate key points.")

    return response.text



# STEP 4: Generate quiz questions

def generate_quiz(combined_summary):
    """
    Generate 3 to 5 questions with answers
    based on the document summary.
    """

    print("Generating quiz questions...")

    prompt = generate_questions(combined_summary)

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=SYSTEM_PROMPT + "\n" + prompt
    )

    if not response.text:
        raise RuntimeError("Could not generate quiz questions.")

    return response.text
