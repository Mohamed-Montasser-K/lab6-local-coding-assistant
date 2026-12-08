import gradio as gr
import requests
from fastapi import FastAPI


MODEL_NAME = "qwen2.5-coder:0.5b"
OLLAMA_ENDPOINT = "http://127.0.0.1:11434/api/generate"


def generate_code(prompt: str) -> str:
    prompt = prompt.strip()
    if not prompt:
        raise gr.Error("Enter a prompt for a Python function.")

    payload = {
        "model": MODEL_NAME,
        "system": "You are a Python coding assistant. Return only runnable Python code without Markdown fences.",
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0, "num_predict": 384},
    }

    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload, timeout=120)
        response.raise_for_status()
        code = response.json().get("response", "").strip()
    except requests.exceptions.ConnectionError as error:
        raise gr.Error("Start Ollama and try again.") from error
    except requests.exceptions.HTTPError as error:
        if error.response.status_code == 404:
            raise gr.Error(f"Run `ollama pull {MODEL_NAME}` and try again.") from error
        raise gr.Error(f"Ollama returned HTTP {error.response.status_code}.") from error
    except requests.exceptions.RequestException as error:
        raise gr.Error("The Ollama request failed. Try again.") from error

    if code.startswith("```") and code.endswith("```") and "\n" in code:
        code = code.partition("\n")[2][:-3].strip()
    if not code:
        raise gr.Error("Ollama returned an empty response. Try again.")
    return code


gui = gr.Interface(
    fn=generate_code,
    inputs=gr.Textbox(lines=3, label="Prompt", placeholder="Describe a Python function."),
    outputs=gr.Code(language="python", label="Generated Python", interactive=False),
    title="Local Python Coding Assistant",
    description=f"Model: `{MODEL_NAME}` via local Ollama",
    examples=[["Write a Python function called is_even that returns True if an integer is even."]],
    cache_examples=False,
    submit_btn="Generate Code",
)

app = FastAPI(title="Local Python Coding Assistant")
app = gr.mount_gradio_app(app, gui, path="/")
