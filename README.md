# Groq AI and Ollama Integration

## Description
This project demonstrates integrating Large Language Models (LLMs) using Python, Groq API, and Ollama.

## Project Structure
- `1_groq_demo.py`: Basic Groq API query demonstration.
- `2_groq_message_response.py`: System instructions and independent AI responses.
- `3_groq_chat.py`: Multi-turn conversational context flow.
- `request_api.py`: Direct REST API request using Python Requests library.
- `venv_setup.txt`: Instructions for environment setup.
- `ollama_windows_powershell_guide.md`: Guide for running local models via Ollama.

## Setup & Execution
1. Create Virtual Environment: `python -m venv .venv`
2. Activate: `.\.venv\Scripts\Activate.ps1`
3. Install dependencies: `pip install requests llm llm-groq`
4. Set API key: `$env:GROQ_API_KEY = "your_key"`

## Running Programs
- `python 1_groq_demo.py`
- `python 2_groq_message_response.py`
- `python 3_groq_chat.py`
- `python request_api.py`
## Day-02: Support-Ticket Classifier

- `tickets.json`: Sample support tickets dataset across categories.
- `compare.py` & `compare_output.txt`: Zero-shot vs. few-shot classification comparison and output log.
- `json_test.py` & `jsonTest_output.txt`: Strict JSON response validation test and output log.
- `submission.txt`: Final evaluation summary and notes.
