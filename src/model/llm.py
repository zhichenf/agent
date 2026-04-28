from dotenv import load_dotenv
from langchain_community.llms import Tongyi
from langchain_core.callbacks import StreamingStdOutCallbackHandler

load_dotenv()


def get_llm(model: str = "qwen-turbo"):
    return Tongyi(model_name=model)


def basic_example():
    llm = get_llm()
    response = llm.invoke("Hello, introduce yourself")
    return response


def stream_example():
    llm = get_llm()
    chunks = []
    for chunk in llm.stream("Tell me a joke, about 200 words", streaming=True):
        chunks.append(chunk)
        print(chunk, end="", flush=True)        # 不换行打印，立刻输出到终端
    return chunks


if __name__ == "__main__":
    print("Basic LLM Example:")
    print(basic_example())
    print("\nStream LLM Example:")
    for chunk in stream_example():
        print(chunk)
