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

Make sure the Ollama service is running. The example request is in `app/main.py`; `python app.py` also starts it from the project root.

For the experimental audio modules, install `pip install -r requirements-audio.txt`. Recording requires a working microphone and PortAudio. Speech recognition downloads the configured Whisper model on first use; the audio modules are not yet connected to the main application.
