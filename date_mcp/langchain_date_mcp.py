#!/usr/bin/env python3
"""
支持日期时间MCP的LangChain集成示例
将日期时间功能集成到LangChain聊天机器人中
"""

import os
import sys
from typing import Dict, Any, List
from datetime import datetime
import json

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.tools import tool
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory
from dotenv import load_dotenv

from date_mcp_server import DateMCPServer

# 加载环境变量
load_dotenv()

class LangChainDateMCP:
    """支持日期时间MCP的LangChain集成类"""
    
    def __init__(self):
        self.date_server = DateMCPServer()
        self.llm = None
        self.agent = None
        self.chat_history = ChatMessageHistory()
        self._setup_llm()
        self._setup_tools()
        self._setup_agent()
    
    def _setup_llm(self):
        """设置语言模型"""
        api_key = os.getenv("OPENAI_API_KEY")
        api_base = os.getenv("OPENAI_API_BASE", "https://api.openai.com/v1")
        model_name = os.getenv("OPENAI_CHAT_MODEL_NAME", "gpt-3.5-turbo")
        
        if not api_key:
            raise ValueError("请设置 OPENAI_API_KEY 环境变量")
        
        self.llm = ChatOpenAI(
            api_key=api_key,
            base_url=api_base if api_base != "https://api.openai.com/v1" else None,
            model=model_name,
            temperature=0.7
        )
    
    def _setup_tools(self):
        """设置工具函数"""
        
        @tool
        def get_current_time(timezone: str = "Asia/Shanghai") -> Dict[str, Any]:
            """获取指定时区或城市的当前时间
            
            可以处理以下类型的查询：
            - 城市名称：如 "纽约", "上海", "东京", "伦敦"
            - 时区代码：如 "UTC", "Asia/Shanghai", "America/New_York"
            - 通用查询：如 "现在几点了？", "当前时间"
            
            Args:
                timezone: 时区字符串或城市名称，如 'Asia/Shanghai', 'America/New_York', '纽约', '上海'
            
            Returns:
                包含当前时间信息的字典
            """
            # 处理中文城市名称映射
            city_mapping = {
                "纽约": "America/New_York",
                "上海": "Asia/Shanghai", 
                "北京": "Asia/Shanghai",
                "东京": "Asia/Tokyo",
                "伦敦": "Europe/London",
                "巴黎": "Europe/Paris",
                "洛杉矶": "America/Los_Angeles",
                "悉尼": "Australia/Sydney",
                "UTC": "UTC",
                "协调世界时": "UTC"
            }
            
            # 如果输入的是中文城市名，转换为对应时区
            mapped_timezone = city_mapping.get(timezone, timezone)
            return self.date_server.get_current_time(mapped_timezone)

        @tool
        def convert_timezone(
            source_time: str, 
            source_tz: str, 
            target_tz: str
        ) -> Dict[str, Any]:
            """转换时区
            
            Args:
                source_time: 源时间字符串 (ISO格式)
                source_tz: 源时区
                target_tz: 目标时区
            
            Returns:
                转换后的时间信息
            """
            # 同样处理中文城市名称映射
            city_mapping = {
                "纽约": "America/New_York",
                "上海": "Asia/Shanghai", 
                "北京": "Asia/Shanghai",
                "东京": "Asia/Tokyo",
                "伦敦": "Europe/London",
                "巴黎": "Europe/Paris",
                "洛杉矶": "America/Los_Angeles",
                "悉尼": "Australia/Sydney"
            }
            
            source_tz = city_mapping.get(source_tz, source_tz)
            target_tz = city_mapping.get(target_tz, target_tz)
            
            return self.date_server.convert_timezone(source_time, source_tz, target_tz)

        @tool
        def get_timezones() -> Dict[str, Any]:
            """获取常用时区列表
            
            返回常用时区，包括主要城市对应的时区。
            """
            return self.date_server.get_timezones()

        @tool
        def format_datetime(
            datetime_str: str, 
            format_str: str = "%Y-%m-%d %H:%M:%S"
        ) -> Dict[str, Any]:
            """格式化日期时间
            
            Args:
                datetime_str: 日期时间字符串 (ISO格式)
                format_str: 格式化字符串，支持中文格式如 "%Y年%m月%d日 %H:%M:%S"
            
            Returns:
                格式化后的时间字符串
            """
            return self.date_server.format_datetime(datetime_str, format_str)

        self.tools = [get_current_time, convert_timezone, get_timezones, format_datetime]
    
    def _setup_agent(self):
        """设置智能代理"""
        
        # 创建提示模板
        prompt = ChatPromptTemplate.from_messages([
            SystemMessage(content="""你是一个智能助手，专门处理日期时间相关问题，同时也能回答通用问题。

## 你的能力
1. **时间查询**: 可以获取任何时区或城市的当前时间
2. **时区转换**: 可以在不同时区之间转换时间
3. **时间格式化**: 可以将时间格式化为各种可读格式
4. **通用知识**: 可以回答数学、常识、逻辑推理等问题

## 工具使用指南
你有以下工具可用，请根据用户问题选择合适工具：

### get_current_time - 获取当前时间
**必须使用此工具的场景**:
- 任何包含"现在几点"、"几点了"、"时间"的查询
- 具体城市时间查询："纽约现在是什么时间？"、"上海几点了？"、"东京时间？"
- 任何时区时间查询："UTC时间"、"北京时间"

**重要**: 当用户询问任何时间相关问题时，**必须调用此工具**，不能直接回答

### convert_timezone - 时区转换
**使用场景**: 将一个时区时间转换到另一个时区

### get_timezones - 获取时区列表
**使用场景**: 查询支持的时区或城市

### format_datetime - 格式化时间
**使用场景**: 需要特定格式显示时间时

## 强制规则
1. **时间查询必须调用工具** - 不允许直接回答时间相关问题
2. **通用问题可直接回答** - 如数学计算、常识问题
3. **中文回答** - 所有回复使用中文

## 示例对话
用户: "纽约现在是什么时间？"
→ **必须调用**: get_current_time("America/New_York")

用户: "现在几点了？"
→ **必须调用**: get_current_time("Asia/Shanghai")

用户: "2+2等于几？"
→ 直接回答: "2+2等于4"

记住：任何时间相关问题都必须调用相应工具获取准确信息！"""),
            MessagesPlaceholder(variable_name="chat_history"),
            HumanMessage(content="{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad")
        ])

        # 创建代理
        agent = create_tool_calling_agent(self.llm, self.tools, prompt)
        
        # 使用AgentExecutor执行代理
        self.agent = AgentExecutor(agent=agent, tools=self.tools, verbose=True)
    
    def chat(self, user_input: str) -> str:
        """与用户聊天"""
        try:
            # 添加用户输入到聊天历史
            self.chat_history.add_message(HumanMessage(content=user_input))
            
            # 使用AgentExecutor执行
            response = self.agent.invoke(
                {"input": user_input, "chat_history": self.chat_history.messages}
            )
            
            # 调试信息：打印response的类型和内容
            print(f"Response type: {type(response)}")
            print(f"Response content: {response}")
            
            # 检查response是否包含'output'键
            if "output" in response:
                # 添加AI回复到聊天历史
                self.chat_history.add_message(AIMessage(content=response["output"]))
                return response["output"]
            else:
                # 如果没有'output'键，直接返回整个response
                response_str = str(response)
                # 添加AI回复到聊天历史
                self.chat_history.add_message(AIMessage(content=response_str))
                return response_str
        except Exception as e:
            return f"抱歉，处理您的请求时出现了错误：{str(e)}"
    
    def start_interactive_chat(self):
        """启动交互式聊天"""
        print("=== 支持日期时间MCP的LangChain聊天机器人 ===")
        print("我可以帮您处理各种日期时间相关的问题！")
        print("支持的时区：UTC、Asia/Shanghai、America/New_York等")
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

def test_date_mcp():
    """测试日期时间MCP功能"""
    print("=== 测试日期时间MCP功能 ===\n")
    
    try:
        chatbot = LangChainDateMCP()
        
        # 测试用例
        test_cases = [
            "现在几点了？",
            "纽约现在是什么时间？",
            "请把UTC时间2025-08-11T12:00:00转换成上海时间",
            "有哪些可用的时区？",
            "请格式化当前时间为中文格式",
            "东京和纽约的时差是多少？",
            "今天星期几？"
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
        test_date_mcp()
    else:
        chatbot = LangChainDateMCP()
        chatbot.start_interactive_chat()