# Local Python Coding Assistant

The assistant uses `qwen2.5-coder:0.5b` to generate Python functions through a Gradio interface. Ollama runs the model locally.

## Run locally

Install Python 3.10 or newer and [Ollama](https://ollama.com/download). Start Ollama, then run the following from the project folder.

```powershell
ollama pull qwen2.5-coder:0.5b
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open [localhost:8000](http://127.0.0.1:8000). Select the `is_even` example and click **Generate Code**.
