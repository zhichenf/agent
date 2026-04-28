# 模型聊天助手
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from openai import init_chat_model
from langchain.messages import HumanMessage, SystemMessage, BaseMessage, AIMessage
from langchain_core.prompts import PromptTemplate
from langchain.chat_models import init_chat_model, BaseChatModel
from pydantic import BaseModel

PROJ_DIR = Path(__file__).resolve().parent.parent

class ChatModel(BaseModel):
    def __init__(
        self,
        model_name: str,
        model_provider: str = "openai",
        template: float = 0,          # 默认专业性
        top_p: float = 0.1,
    ):
        load_dotenv(PROJ_DIR / ".env")
        self.api_key: str = os.getenv("DASHSCOPE_API_KEY")
        self.base_url: str = os.getenv("DASHSCOPE_BASE_URL")
        self.model: BaseChatModel = init_chat_model(
            model_name,
            model_provider=model_provider,        # langchain底层使用 OpenAI 兼容接口
            api_key=self.api_key,
            base_url=self.base_url,
            template=template,
            top_p=top_p,
        )
        template = PromptTemplate.from_template("你是一个专业的{role},请根据用户的提问提供专业的回答。如果用户表明")
        

        self.template_system_message = SystemMessage(content="")
        self.history: list[BaseMessage] = [self.template_system_message]     # 聊天历史，包含系统消息和用户消息
        self.max_epoch = 10
        self.max_history_length = 2 * self.max_epoch + 1     # 包含系统消息和用户消息

    def reset(self):
        self.history = [self.template_system_message]
        os.system('cls' if sys.platform == 'win32' else 'clear')

    def add_history(self, message: BaseMessage):
        # 当历史消息满时，删除最早一轮对话（user + ai）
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
    chat_model = ChatModel(model_name="gpt-3.5-turbo")
    print("欢迎使用聊天助手！输入 /exit 退出，输入 /clear 清除历史记录。")
    while True:
        user_input = input("你: ")
        response = chat_model.chat(HumanMessage(content=user_input))
        if response == "exit":
            print("再见！")
            break
        elif response == "clear":
            print("历史记录已清除。")

        