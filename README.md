# StudyBuddy AI – AI Study Assistant

## About
StudyBuddy AI is a simple AI-powered study assistant designed to help college students understand academic concepts through clear and easy-to-follow explanations.

## Week 1 – First LLM API Integration
This project connects to Google's Gemini API to generate responses to student questions.

## Features
- Answers study-related questions.
- Supports subject selection (Python, DBMS, Cybersecurity, General Studies).
- Uses Google Gemini API.
- Loads the API key securely using environment variables.
- Supports continuous terminal-based conversations.
- Handles API errors.

## Technologies Used
- Python
- Google Gemini API
- google-genai
- python-dotenv

## Setup Instructions

1. Clone or download this repository.
2. Create a virtual environment:
   `python -m venv venv`
3. Activate it on Windows:
   `venv\Scripts\activate`
4. Install dependencies:
   `python -m pip install google-genai python-dotenv`
5. Create a `.env` file in the project folder and add your Gemini API key:
   `GEMINI_API_KEY=your_api_key_here`
6. Run the application:
   `python main.py`

## Usage
Run the application and enter a study-related question. Type `quit` to exit.

## Security
The `.env` file containing the API key is excluded from Git using `.gitignore`. Never upload or share your actual API key.
