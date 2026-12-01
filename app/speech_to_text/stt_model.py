from pathlib import Path

import soundfile as sf
import torch
from transformers import AutoModelForSpeechSeq2Seq, AutoProcessor, pipeline

def model_speech_to_text(audio_path: Path, model_id: str = "openai/whisper-large-v3-turbo") -> dict:
    device = "cuda:0" if torch.cuda.is_available() else "cpu"
    torch_dtype = torch.bfloat16 if torch.cuda.is_available() else torch.float32

    model = AutoModelForSpeechSeq2Seq.from_pretrained(
        model_id,
        torch_dtype=torch_dtype,
        low_cpu_mem_usage=True,
        use_safetensors=True,
    )
    model.to(device)

    processor = AutoProcessor.from_pretrained(model_id)
    transcriber = pipeline(
        "automatic-speech-recognition",
        model=model,
        tokenizer=processor.tokenizer,
        feature_extractor=processor.feature_extractor,
        # Thai language prompting adds 3 decoder tokens. Whisper supports at
        # most 448 total decoder tokens, so leave room for that prompt.
        max_new_tokens=445,
        chunk_length_s=30,
        batch_size=16 if torch.cuda.is_available() else 1,
        return_timestamps=True,
        torch_dtype=torch_dtype,
        device=device,
    )
    audio, sample_rate = sf.read(audio_path, dtype="float32")
    if audio.ndim == 2:
        audio = audio.mean(axis=1)
    if sample_rate != processor.feature_extractor.sampling_rate:
        raise ValueError(
            f"Expected {processor.feature_extractor.sampling_rate} Hz audio, got {sample_rate} Hz"
        )
    return transcriber(audio, generate_kwargs={"language": "thai"})
