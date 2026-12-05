from app.stages.programming import programming_stage
from app.stages.qa import QA_stage
from app.speech_to_text.audio_input import record_audio
from app.speech_to_text.stt_model import model_speech_to_text


def main() -> None:

    record_audio(16000, 5, "audio.wav")
    message = model_speech_to_text("audio.wav")["text"]
    print("===== Audio Input =====")
    print(message)
    feedback = ""
    for attempt in range(3):
        print("==========programming_stage===========")
        result = programming_stage(
            {
                "user_request": message,
                "feedback": feedback,
            }
        )
        print(result["generated_code"])
        print("=======QA_stage========")
        review = QA_stage(
            {
                "user_request": message,
                "generated_code": result["generated_code"],
            }
        )
        print(review["qa_status"])
        print(review["qa_report"])

        if review["qa_status"] == "approved":
            break

        feedback = review["qa_report"]
    else:
        print("Could not produce an approved result after 3 attempts.")


if __name__ == "__main__":
    main()
