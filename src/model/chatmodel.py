from dotenv import load_dotenv
from langchain_community.chat_models import ChatTongyi
from langchain_core.messages import (
    HumanMessage,
    SystemMessage,
    AIMessage,
    ToolMessage,
)

load_dotenv()


def get_chat_model(model: str = "qwen-plus", streaming: bool = False):
    return ChatTongyi(model_name=model, streaming=streaming)


def human_message_example():
    chat = get_chat_model()
    messages = [HumanMessage(content="Hello")]
    return chat.invoke(messages)


def system_human_example():
    chat = get_chat_model()
    messages = [
        SystemMessage(content="You are a helpful assistant"),
        HumanMessage(content="What is Python?")
    ]
    return chat.invoke(messages)


def multi_turn_example():
    chat = get_chat_model()
    messages = [
        SystemMessage(content="You are a helpful assistant"),
        HumanMessage(content="What is 2+2?"),
        AIMessage(content="2+2 equals 4."),
        HumanMessage(content="Thanks!")
    ]
    return chat.invoke(messages)


def tool_message_example():
    chat = get_chat_model()
    messages = [
        HumanMessage(content="What's the weather?"),
        AIMessage(content="", tool_calls=[{"name": "get_weather", "args": {}, "id": "call_123"}]),
        ToolMessage(content="sunny, 25°C", tool_call_id="call_123")
    ]
    return chat.invoke(messages)


if __name__ == "__main__":
    print("HumanMessage Example:")
    print(human_message_example())

    print("\nSystem + Human Example:")
    print(system_human_example())

    print("\nMulti-turn Example:")
    print(multi_turn_example())

    print("\nToolMessage Example:")
    print(tool_message_example())

