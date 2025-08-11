#!/usr/bin/env python3
"""
测试通用聊天功能的脚本
"""

import os
import sys
sys.path.append('.')

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

def test_direct_llm():
    """直接测试LLM的通用问答能力"""
    print("=== 直接测试LLM通用问答 ===\n")
    
    try:
        # 直接创建LLM实例
        from dotenv import load_dotenv
        load_dotenv()
        
        import os
        api_key = os.getenv("OPENAI_API_KEY")
        model_name = os.getenv("OPENAI_CHAT_MODEL_NAME", "gpt-3.5-turbo")
        
        llm = ChatOpenAI(
            api_key=api_key,
            model=model_name,
            temperature=0.7
        )
        
        # 测试用例
        test_cases = [
            "1+1=？",
            "什么是人工智能？",
            "中国的首都是哪里？",
            "25乘以4等于多少？"
        ]
        
        for test_input in test_cases:
            print(f"用户: {test_input}")
            messages = [
                SystemMessage(content="你是一个智能助手，请直接回答用户的问题。"),
                HumanMessage(content=test_input)
            ]
            response = llm.invoke(messages)
            print(f"AI: {response.content}")
            print("-" * 50)
            
    except Exception as e:
        print(f"测试失败：{str(e)}")

if __name__ == "__main__":
    test_direct_llm()