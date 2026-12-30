
import os
from dotenv import load_dotenv
from google import genai

from prompts import SYSTEM_PROMPT


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key is missing.")

client = genai.Client(api_key=API_KEY)


class Conversation:
    """
    Handle follow-up questions using
    the document summary as context.
    """

    def __init__(self, document_summary):
        self.document_summary = document_summary
        self.history = []

    def ask(self, question):

        if not question.strip():
            return "Please enter a valid question."

        conversation_prompt = f"""
        {SYSTEM_PROMPT}

        Use the following document summary
        to answer the user's question.

        Document Summary:
        {self.document_summary}

        Previous Conversation:
        {self.history}

        User Question:
        {question}

        Answer clearly and accurately.
        If the answer is not available in the
        document, say so.
        """

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=conversation_prompt
        )

        if not response.text:
            raise RuntimeError("Empty AI response.")

        answer = response.text

        self.history.append({
            "question": question,
            "answer": answer
        })

        return answer
