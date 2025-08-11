#!/usr/bin/env python3
"""
极简版通用聊天机器人
"""

import os
import sys
from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

class MinimalChatBot:
    """极简通用聊天机器人"""
    
    def __init__(self):
        # 设置LLM
        api_key = os.getenv("OPENAI_API_KEY")
        model_name = os.getenv("OPENAI_CHAT_MODEL_NAME", "gpt-3.5-turbo")
        
        if not api_key:
            raise ValueError("请设置 OPENAI_API_KEY 环境变量")
        
        self.llm = ChatOpenAI(
            api_key=api_key,
            model=model_name,
            temperature=0.7
        )
    
    def chat(self, user_input: str) -> str:
        """直接聊天"""
        try:
            messages = [
                SystemMessage(content="你是一个智能助手，请直接回答用户的问题。"),
                HumanMessage(content=user_input)
            ]
            response = self.llm.invoke(messages)
            return response.content
            
        except Exception as e:
            return f"抱歉，处理您的请求时出现了错误：{str(e)}"
    
    def start_interactive_chat(self):
        """启动交互式聊天"""
        print("=== 极简聊天机器人 ===")
        print("输入 'exit' 退出聊天\n")
        
        while True:
            try:
                user_input = input("你: ").strip()
                if user_input.lower() in ['exit', 'quit', '退出']:
                    print("再见！")
                    break
                
                if not user_input:
                    continue
                
                response = self.chat(user_input)
                print(f"AI: {response}\n")
                
            except KeyboardInterrupt:
                print("\n再见！")
                break
            except Exception as e:
                print(f"发生错误：{str(e)}")

def test_minimal_chat():
    """测试极简版聊天"""
    print("=== 测试极简版聊天 ===\n")
    
    try:
        chatbot = MinimalChatBot()
        
        # 测试用例
        test_cases = [
            "1+1=？",
            "什么是人工智能？",
            "中国的首都是哪里？",
            "25乘以4等于多少？",
            "太阳为什么东升西落？"
        ]
        
        for test_input in test_cases:
            print(f"用户: {test_input}")
            response = chatbot.chat(test_input)
            print(f"AI: {response}")
            print("-" * 50)
            
    except Exception as e:
        print(f"测试失败：{str(e)}")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        test_minimal_chat()
    else:
        chatbot = MinimalChatBot()
        chatbot.start_interactive_chat()