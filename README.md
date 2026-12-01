# Policy as Code

A prototype that turns a natural-language request into a structured robot task plan using a local Ollama model. The QA and execution stages are not implemented yet; generated plans should be reviewed before use.

## Setup

Install Python 3.10 or newer and [Ollama](https://ollama.com/). From the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ollama pull qwen3.5:2b
python -m app.main
```

