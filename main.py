from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

# 加载 .env 文件中的环境变量
load_dotenv()

# 初始化 ChatOpenAI 模型
# 请确保您已设置 OPENAI_API_KEY 环境变量，或者在 .env 文件中设置
# 初始化 ChatOpenAI 模型
# 请确保您已设置 OPENAI_API_KEY 和 OPENAI_API_BASE 环境变量，或者在 .env 文件中设置
chat_model = ChatOpenAI(
    temperature=0,
    model_name=os.getenv("OPENAI_CHAT_MODEL_NAME", "gpt-3.5-turbo"), # 默认使用 gpt-3.5-turbo
    base_url=os.getenv("OPENAI_API_BASE")
)

# 定义提示模板
prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个乐于助人的AI助手。"),
    ("user", "{question}")
])

# 构建链
chain = prompt | chat_model | StrOutputParser()

# 定义一个函数来调用聊天机器人
def ask_chat_bot(question: str) -> str:
    """
    调用聊天机器人并返回其回答。
    Args:
        question (str): 用户提出的问题。
    Returns:
        str: 聊天机器人的回答。
    """
    return chain.invoke({"question": question})

if __name__ == "__main__":
    print("欢迎使用 LangChain 聊天机器人示例！")
    print("输入 'exit' 退出。")
    while True:
        user_input = input("你: ")
        if user_input.lower() == 'exit':
            break
        response = ask_chat_bot(user_input)
        print(f"AI: {response}")