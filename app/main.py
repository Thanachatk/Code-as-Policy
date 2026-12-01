from app.stages.programming import programming_stage


def main() -> None:
    initial_state = {"user_request": "เดินไปข้างหน้า 0.5 เมตร แล้วหมุนซ้าย 90 องศา"}
    result = programming_stage(initial_state)
    print("\n===== PROGRAMMING STAGE =====")
    print(result["task_plan"])


if __name__ == "__main__":
    main()
