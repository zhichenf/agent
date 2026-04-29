# 模型聊天助手,shell单进程
import os
import sys
from pathlib import Path
from tempfile import template
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage, BaseMessage, AIMessage
from langchain.chat_models import init_chat_model, BaseChatModel


PROJ_DIR = Path(__file__).resolve().parent.parent.parent

def clear_console():
    os.system('cls' if sys.platform == 'win32' else 'clear')

class ChatModel:
    def __init__(
        self,
        model_name: str,
        model_provider: str = "openai",
        temperature: float = 0,
        top_p: float = 0.1,
    ):
        load_dotenv(PROJ_DIR / ".env")
        self.api_key = os.getenv("DASHSCOPE_API_KEY")
        self.base_url = os.getenv("DASHSCOPE_BASE_URL")
        self.model: BaseChatModel = init_chat_model(
            model_name,
            model_provider=model_provider,
            api_key=self.api_key,
            base_url=self.base_url,
            temperature=temperature,
            top_p=top_p,
        )
        print(f"已初始化模型: {model_name}，提供商: {model_provider}: url={self.base_url}")
        self.template_system_message = SystemMessage( content=
            """你是一个专业、友好、有帮助的 AI 编程问题助手。
            - 根据用户的问题提供准确、详细的回答
            - 保持礼貌和耐心
            - 如果不确定某事，请坦诚表示不知道
            - 适当使用表情使回复更生动
            - 回答要简洁明了"""
        )
        self.history: list[BaseMessage] = [self.template_system_message]
        self.max_epoch = 10
        self.max_history_length = 2 * self.max_epoch + 1

    def reset(self):
        self.history = [self.template_system_message]
        clear_console()

    def add_history(self, message: BaseMessage):
        if len(self.history) >= self.max_history_length:
            self.history.pop(1)
            self.history.pop(1)
        self.history.append(message)

    def chat(self, query: HumanMessage):
        content = query.content
        if content.strip().lower() == "/exit":
            return "exit"
        elif content.strip().lower() == "/clear":
            self.reset()
            return "clear"
        
        self.add_history(query)
        full_response = ""
        for chunk in self.model.stream(self.history):
            print(chunk.content, end="", flush=True)
            full_response += chunk.content
        print()
        self.add_history(AIMessage(content=full_response))
        return full_response

if __name__ == "__main__":
    clear_console()
    chat_model = ChatModel(model_name="qwen-max")
    print("欢迎使用聊天助手！输入 /exit 退出，输入 /clear 清除历史记录。")
    while True:
        user_input = input("你: ")
        response = chat_model.chat(HumanMessage(content=user_input))
        if response == "exit":
            print("再见！")
            break
        elif response == "clear":
            print("欢迎使用聊天助手！输入 /exit 退出，输入 /clear 清除历史记录。")