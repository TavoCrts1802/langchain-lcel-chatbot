# Terminal Chatbot with LangChain (LCEL)

An interactive command-line chatbot built with Python, LangChain Expression Language (LCEL), and Google Gemini. Users can define a custom role/persona for the assistant at startup and chat in real time.

## Problem It Solves
Calling an LLM directly with hardcoded strings makes prompts difficult to maintain and reuse. This project solves that by separating prompt templates from model execution and chaining components declaratively using LCEL (`prompt | llm | parser`).

## What I Learned
- Structuring conversations using **Chat Models** and message roles (`system`, `human`).
- Building reusable templates with dynamic variables using `ChatPromptTemplate`.
- Composing modular pipelines with **LCEL** (`|`) and `StrOutputParser`.
- Writing clean, PEP 8–compliant Python with docstrings, input validation, and environment variable security (`python-dotenv`).

## Tech Stack
- Python 3
- LangChain (`langchain-core`, `langchain-google-genai`)
- Google Gemini (`gemini-3.5-flash-lite`)
- `python-dotenv`

## How to Run
1. Clone this repository:
   ```bash
   git clone https://github.com/TavoCrts1802/langchain-lcel-chatbot.git
   cd langchain-lcel-chatbot
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .\.venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create a `.env` file in the root directory and add your API key:
   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```
5. Run the chatbot:
   ```bash
   python chatbot.py
   ```