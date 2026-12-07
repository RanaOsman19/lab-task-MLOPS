# Local Python Coding Assistant

This task uses the Ollama chat model **qwen2.5:3b** with instructions to generate Python functions. Gradio
provides the interface, FastAPI serves it, and Ollama generates the response
locally. The initial setup downloads the model and Python dependencies. After
setup, the app can generate code without an internet connection or API key.

## Run on Windows PowerShell

Install Python 3.11 or 3.12 and [Ollama](https://ollama.com/download).
Open the Ollama desktop app, then run these commands in the project folder.

```powershell
ollama list
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Confirm that `qwen2.5:3b` appears in the list. If it is missing, run
`ollama pull qwen2.5:3b`.

Using the virtual environment's Python directly avoids PowerShell activation
and execution policy issues. On Linux or macOS, use `.venv/bin/python` for
the last two commands.

## Generate a function and capture the submission screenshot

1. Open [the local app](http://127.0.0.1:8000).
2. Select the example “Write a Python function is_even(n: int) -> bool
   that returns True when n is even and False otherwise.” or enter an example of your own.
3. Click **Generate**. Check that the returned function handles both an even
   integer and an odd integer.
