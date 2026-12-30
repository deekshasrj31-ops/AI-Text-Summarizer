# DocuMind – Document Q&A Tool with Retrieval

## About the Project
DocuMind is an AI-powered document assistant that helps users understand long text documents. It can summarize documents, extract important points, generate quiz questions, and answer follow-up questions.

## Features
- Splits documents into smaller sections.
- Generates summaries of individual sections.
- Combines section summaries into one final summary.
- Extracts 5–8 important key points.
- Generates 3–5 quiz questions with answers.
- Supports follow-up questions using document context.

## Technologies Used
- Python
- Google Gemini API
- python-dotenv
- Regular Expressions

## Installation

1. Clone the repository.
2. Open the project folder in VS Code.
3. Install the required libraries:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project folder and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Do not upload your `.env` file to GitHub.

## How to Run

Run the application using:

```bash
python main.py
```

Follow the instructions displayed in the terminal.

## Project Structure

```text
DocuMind/
│
├── main.py
├── prompts.py
├── document_processor.py
├── conversation.py
├── sample.txt
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Future Improvements
- Support for PDF and DOCX documents.
- Improved document retrieval.
- Better question-answering capabilities.