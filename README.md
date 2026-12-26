# AI Text Summarizer 🚀

A beginner-friendly AI-powered text summarization tool built using Python and Google Gemini API.

## Features

- Summarizes text files using Google Gemini.
- Generates concise summaries in 3 bullet points.
- Secure API key management using `.env`.
- Handles missing files and invalid inputs.
- Interactive command-line interface.
- Type `quit` to exit the application.

## Technologies Used

- Python
- Google Gemini API
- Google GenAI SDK
- Python-dotenv
- Git and GitHub

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project folder:

```bash
cd AI-Text-Summarizer
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate it on Windows:

```bash
.venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## API Key Setup

1. Generate a Gemini API key from [Google AI Studio](https://aistudio.google.com/).
2. Create a `.env` file in the project directory.
3. Add your API key:

```env
GEMINI_API_KEY=your_api_key_here
```

**Never share or upload your API key.**

## Run the Project

```bash
python main.py
```

Enter the path of a `.txt` file when prompted.

Type `quit` to exit.

## Project Structure

```text
AI-Text-Summarizer/
├── main.py
├── .env
├── .gitignore
├── requirements.txt
├── README.md
└── sample.txt/article.txt
```

## Learning Outcomes

- Understanding LLM API integration.
- Managing API keys securely.
- Working with Python functions and exceptions.
- Building command-line applications.
- Using Git and GitHub for version control.

## Author

Created as part of Week 1 of my Generative AI Internship at SkillMe.
