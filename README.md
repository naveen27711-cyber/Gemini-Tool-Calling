# Gemini Tool Calling – Python Calculator

## About
A beginner-friendly project demonstrating how to use Gemini Function Calling to execute Python functions.

Gemini understands the user's request, selects the appropriate calculator function, and asks Python to execute it. Python returns the result to Gemini, which generates the final response.

## Features
- Addition
- Subtraction
- Multiplication
- Division
- Gemini Function Calling
- Python function execution
- Natural-language responses

## Tech Stack
- Python
- Google Gemini API
- Google GenAI SDK
- python-dotenv

## How It Works

1. User enters a calculation.
2. Gemini selects the appropriate function.
3. Gemini returns the function name and arguments.
4. Python executes the requested function.
5. Python sends the result back to Gemini.
6. Gemini generates the final answer.

## Installation

```bash
pip install google-genai python-dotenv
```

## Environment Setup

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

## Run

```bash
python main.py
```

## Example

**Input:**
```text
add 20 plus 30
```

**Output:**
```text
20 plus 30 is 50.
```

## Learning Outcome

Learned how LLMs use function calling to connect with external Python functions and execute real operations.

---

**Project Type:** Learning Project  
**Built with:** Python + Gemini API