# DocuMind – AI Document Assistant 🤖

An AI-powered document assistant that transforms long text documents into meaningful summaries, key insights, quizzes, and interactive question-answering experiences.

## 📌 About the Project

DocuMind started as an **AI Text Summarizer** and evolved into an AI-powered Document Q&A Tool.

The project uses Google's Gemini API to understand text documents, divide them into smaller sections, generate meaningful summaries, extract important information, and answer follow-up questions based on document context.

The main goal is to make reading and understanding lengthy documents easier, faster, and more interactive.

## ✨ Features

### Task 1 – AI Text Summarizer
- Reads `.txt` files.
- Generates concise summaries in 3 bullet points.
- Uses Google Gemini API.
- Handles empty files and missing file paths.
- Keeps API keys secure using environment variables.

### Task 2 – DocuMind AI Document Assistant
- **Document Section Splitting:** Divides documents into smaller sections using headings or paragraphs.
- **Section-wise Summarization:** Summarizes each section separately.
- **Combined Summary:** Combines individual summaries into one meaningful document summary.
- **Key Points Extraction:** Extracts 5–8 important points.
- **Quiz Generation:** Generates 3–5 questions with their answers.
- **Follow-up Questions:** Allows users to ask questions using the document summary as context.

## 🛠️ Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- python-dotenv
- Regular Expressions
- Git and GitHub
- VS Code

## 📂 Project Structure

```text
DocuMind/
│
├── main.py
├── prompts.py
├── document_processor.py
├── conversation.py
├── sample.txt
├── requirements.txt
├── README.md
├── .gitignore
└── .env


### 4. Install Dependencies

```bash
pip install -r requirements.txt
```


## ▶️ How to Run

Run the following command in the terminal:

```bash
python main.py
```

Enter the path of your text document when prompted.

For example:

```text
sample.txt
```

## 📋 Available Menu Options

1. Summarize Document
2. Extract Key Points
3. Generate Quiz
4. Ask Follow-up Question
5. Exit

## 🔮 Future Improvements

- Support for PDF and DOCX files.
- Improved document retrieval using embeddings.
- Retrieval-Augmented Generation (RAG).
- More advanced conversational memory.
- Improved document search and analysis.

## 👩‍💻 Learning Outcomes

Through this project, I explored:

- Making API calls using Python.
- Working with Large Language Models (LLMs).
- Prompt engineering and reusable prompt templates.
- Document processing and text splitting.
- Error handling and environment variable management.
- Building interactive command-line applications.
- Using Git and GitHub for version control.

## 🙌 Acknowledgement

This project was developed as part of my **Generative AI Internship at SkillMe**.

I am continuously learning and improving DocuMind by adding new features and exploring AI-powered document processing.

---

**Made with Python and Generative AI ❤️**
