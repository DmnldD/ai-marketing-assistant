# Marketing AI Chatbot (Gemini API)

## Overview
This is a Streamlit-based chatbot that uses Google's Gemini 2.5 Flash model to answer marketing-related questions.

It filters non-marketing queries and supports image uploads for more context-aware responses.

## Features
- Chat interface using Streamlit
- Gemini API integration
- Marketing query filtering system
- Image upload support
- Conversation memory

## Tech Stack
- Python
- Streamlit
- Google Gemini API
- Pillow
- python-dotenv

## How to Run
1. Install dependencies:
   pip install -r requirements.txt
   
   OR
   
   pip install google-genai, pip install pillow, pip install streamlit, pip install python-dotenv
   
   OR

   pip install streamlit google-genai pillow python-dotenv

2. Add API key in `.env` file

3. Run:
   streamlit run app.py

## API Key setup

This project requires a Google Gemini API key.

1. Create a `.env` file in the root folder
2. Add your key like this:

API_KEY=your_api_key_here

## Use Case
This tool demonstrates how AI can be used to automate marketing-related queries and content generation.

## Future Improvements
- Add CRM integration
- Automate email responses
- Build analytics dashboard
