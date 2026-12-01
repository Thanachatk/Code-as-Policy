from pathlib import Path

import sounddevice as sd
import soundfile as sf


def record_audio(
    sample_rate: int, duration: int, audio_path: Path = Path("recording.wav")
) -> Path:
    """Record mono audio and return the path to the WAV file."""
    if sample_rate <= 0 or duration <= 0:
        raise ValueError("sample_rate and duration must be positive")
    try:
        device = sd.default.device[0]
        info = sd.query_devices(device, "input")
        if info["max_input_channels"] < 1:
            raise RuntimeError("No microphone input available")
        print(f"Microphone: {info['name']}")
        print(f"Recording for {duration} seconds...")
        audio = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="float32",
        )
        sd.wait()
        sf.write(audio_path, audio, sample_rate)
    except Exception as error:
        raise RuntimeError(
            "Could not record audio; check the microphone and audio settings"
        ) from error
    return audio_path
