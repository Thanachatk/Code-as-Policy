from langchain_ollama import ChatOllama

LOCAL_LLM = "qwen3.5:2b"

llm = ChatOllama(
    model=LOCAL_LLM,
    temperature=0,
    reasoning=False,
    keep_alive="30m",
    num_predict=256,
    num_ctx=2048,
)

llm_json_mode = ChatOllama(
    model=LOCAL_LLM,
    temperature=0,
    format="json",
)
