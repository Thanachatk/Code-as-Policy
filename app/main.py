from app.stages.programming import programming_stage
from app.speech_to_text.audio_input import record_audio
from app.speech_to_text.stt_model import model_speech_to_text

def main() -> None:

    record_audio(16000,5,"audio.wav")
    message = model_speech_to_text("audio.wav")["text"]
    initial_state = {"user_request" : message}
    result = programming_stage(initial_state)
    print("\n===== PROGRAMMING STAGE =====")
    print(result["task_plan"])


if __name__ == "__main__":
    main()
