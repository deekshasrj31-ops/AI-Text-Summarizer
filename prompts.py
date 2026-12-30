
SYSTEM_PROMPT = """
You are DocuMind, an AI document assistant.
Your job is to understand documents and provide
accurate, clear and useful information.

Always use the given document as your source.
Do not invent facts that are not present in the document.
"""


def summarize(text):
    return f"""
    Summarize the following text in exactly 3
    clear and concise bullet points.

    Document:
    {text}
    """


def key_points(text):
    return f"""
    Extract 5 to 8 important key points from the
    following document.

    Return the points as clear bullet points.
    Use only information from the document.

    Document:
    {text}
    """


def generate_questions(text):
    return f"""
    Generate 3 to 5 useful quiz questions with
    their correct answers based on the document.

    Make sure every question is related to the
    given document.

    Document:
    {text}
    """
