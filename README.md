
# AI-Powered Test Case Generator

An AI-powered application that converts software requirements into structured test cases using Python, Streamlit, and Google Gemini AI.

## Project Overview

This project helps QA engineers generate test cases quickly from natural-language software requirements.

## Features

- Generate test cases from user requirements.
- AI-powered test scenario generation.
- Positive, negative, boundary, and validation scenarios.
- Test data and expected results.
- Priority classification (High, Medium, Low).
- Export generated test cases to CSV.

## Technologies Used

- Python
- Google Gemini AI
- Streamlit
- Pandas
- CSV

## How to Run

1. Clone this repository.
2. Install the required packages:

   pip install streamlit pandas google-genai

3. Create `.streamlit/secrets.toml` and add your Gemini API key:

   GEMINI_API_KEY = "YOUR_API_KEY"

4. Run the application:

   python -m streamlit run streamlit_app.py

## Security

The Gemini API key is stored locally in Streamlit secrets and should never be committed to GitHub.

## Author

Deval Patil

QA Engineer | Manual Testing | Automation Testing | API Testing | AI-Powered QA Projects

## Application Screenshot

![AI Test Case Generator](screenshots/ai-test-case-generator.png)
