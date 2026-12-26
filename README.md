# AI Text Summarizer

A beginner-friendly Generative AI internship project that summarizes text files into three concise bullet points using an LLM API.

## Features
- Summarizes text into 3 bullet points.
- Reads text from `.txt` files.
- Handles missing files and API errors.
- Provides a command-line interface.
- Keeps API credentials outside the source code.

## Technologies Used
- Python
- Google Gemini API
- Google Gen AI SDK
- python-dotenv
- Git and GitHub

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and configure your API key using the provider's approved setup.

5. Run the application:

```bash
python main.py
```

## Usage

Enter the path of a `.txt` file when prompted. The application will display its summary. Type `quit` to exit.

## Security

Never upload your `.env` file or expose your API credentials on GitHub.

## Author

Generative AI Internship – Week 1 Project