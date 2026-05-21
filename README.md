# Mycroft AI Assistant

Mycroft is an AI assistant powered by Google Gemini that can interact with you through natural language and perform actions by calling functions.

## Setup

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd <repository_name>
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up your Google Gemini API Key:**
    Create a `.env` file in the root directory of the project and add your Gemini API key:
    ```
    GEMINI_API_KEY="YOUR_API_KEY"
    ```

## Usage

Run the `main.py` script with your desired prompt:

```bash
python main.py "Your prompt here"
```

To enable verbose output, use the `--verbose` flag:

```bash
python main.py "Your prompt here" --verbose
```

## How it works

The AI assistant uses the Google Gemini model to understand your prompts. It can then identify and call predefined functions to fulfill your requests. The responses from these functions are fed back to the AI to generate a comprehensive answer.

## Note

This project was made as a guided project while learning on the boot.dev learning platform.