# Groq AI and Ollama Integration

## Description
This project demonstrates integrating Large Language Models (LLMs) using Python, Groq API, and Ollama.

## Day-01: Groq & Ollama Integration

### Project Structure
- `Day-01/groq/1_groq_demo.py`: Basic Groq API query demonstration.
- `Day-01/groq/2_groq_message_response.py`: System instructions and independent AI responses.
- `Day-01/groq/3_groq_chat.py`: Multi-turn conversational context flow.
- `Day-01/groq/request_api.py`: Direct REST API request using Python Requests library.
- `Day-01/venv_setup.txt`: Instructions for environment setup.
- `Day-01/ollama/ollama_windows_powershell_guide.md`: Guide for running local models via Ollama.

### Setup & Execution
1. Create Virtual Environment: `python -m venv .venv`
2. Activate: `.\.venv\Scripts\Activate.ps1`
3. Install dependencies: `pip install requests llm llm-groq`
4. Set API key: `$env:GROQ_API_KEY = "your_key"`

### Running Programs
- `python Day-01/groq/1_groq_demo.py`
- `python Day-01/groq/2_groq_message_response.py`
- `python Day-01/groq/3_groq_chat.py`
- `python Day-01/groq/request_api.py`

## Day-02: Support-Ticket Classifier

- `Day-02/tickets.json`: Sample support tickets dataset across categories.
- `Day-02/compare.py` & `Day-02/compare_output.txt`: Zero-shot vs. few-shot classification comparison and output log.
- `Day-02/json_test.py` & `Day-02/jsonTest_output.txt`: Strict JSON response validation test and output log.
- `Day-02/submission.txt`: Final evaluation summary and notes.
- `tickets.json`: Sample support tickets dataset across categories.
- `compare.py` & `compare_output.txt`: Zero-shot vs. few-shot classification comparison and output log.
- `json_test.py` & `jsonTest_output.txt`: Strict JSON response validation test and output log.
- `submission.txt`: Final evaluation summary and notes.
