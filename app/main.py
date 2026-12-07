import gradio as gr
import requests
from fastapi import FastAPI

MODEL_NAME = "qwen2.5:3b"
LOCAL_OLLAMA_ENDPOINT = "http://127.0.0.1:11434/api/generate"
EXAMPLE_PROMPT = (
    "Write a Python function is_even(n: int) -> bool that returns True "
    "when n is even and False otherwise."
)


def generate_text(prompt: str) -> str:
    prompt = prompt.strip()
    if not prompt:
        return "Please enter a Python coding request."

    try:
        response = requests.post(
            LOCAL_OLLAMA_ENDPOINT,
            json={
                "model": MODEL_NAME,
                "system": (
                    "You are a Python coding assistant. For function requests, "
                    "return only the Python code without Markdown fences."
                ),
                "prompt": prompt,
                "stream": False,
                "options": {"num_ctx": 2048, "num_predict": 512, "temperature": 0.1},
            },
            timeout=180,
        )
        if response.status_code == 404:
            return f"Model unavailable. Run 'ollama pull {MODEL_NAME}' and try again."
        response.raise_for_status()
        result = response.json()
    except requests.exceptions.Timeout:
        return "Ollama took too long to respond. Try again or use a shorter prompt."
    except requests.exceptions.ConnectionError:
        return "Could not connect to Ollama. Start the Ollama desktop app or run 'ollama serve'."
    except (requests.exceptions.RequestException, ValueError) as error:
        return f"Ollama request failed: {error}"

    return result.get("response", "").strip() or "Ollama returned an empty response."


gui = gr.Interface(
    fn=generate_text,
    inputs=gr.Textbox(lines=4, label="Python coding request", placeholder=EXAMPLE_PROMPT),
    outputs=gr.Textbox(lines=12, label="Generated code"),
    examples=[[EXAMPLE_PROMPT]],
    cache_examples=False,
    title="Local Python Coding Assistant",
    description=f"Generate Python functions with {MODEL_NAME} running locally in Ollama.",
    submit_btn="Generate",
)

app = gr.mount_gradio_app(FastAPI(title="Local Python Coding Assistant"), gui, path="/")
