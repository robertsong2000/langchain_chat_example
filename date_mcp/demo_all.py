#!/usr/bin/env python3
"""
完整演示脚本 - 展示所有日期时间MCP功能
"""

import os
import sys
from datetime import datetime

# 添加项目根目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def demo_date_mcp_server():
    """演示日期时间MCP服务器"""
    print("=== 日期时间MCP服务器演示 ===\n")
    
    from date_mcp_server import DateMCPServer
    
    server = DateMCPServer()
    
    # 1. 获取当前时间
    print("📅 当前时间:")
    result = server.get_current_time("Asia/Shanghai")
    if result["status"] == "success":
        data = result["data"]
        print(f"北京时间: {data['datetime']}")
        print(f"星期: {data['weekday_cn']}")
    
    # 2. 时区转换
    print("\n🌍 时区转换:")
    utc_time = "2025-08-11T12:00:00"
    result = server.convert_timezone(utc_time, "UTC", "Asia/Shanghai")
    if result["status"] == "success":
        print(f"UTC时间: {utc_time}")
        print(f"上海时间: {result['data']['converted_time']}")
    
    print("\n" + "="*50)

def demo_langchain_integration():
    """演示LangChain集成"""
    print("=== LangChain日期时间MCP集成演示 ===\n")
    
    try:
        from langchain_date_mcp import LangChainDateMCP
        
        chatbot = LangChainDateMCP()
        
        # 演示几个典型场景
        test_queries = [
            "现在几点了？",
            "纽约现在是什么时间？",
            "请把UTC时间2025-08-11T12:00:00转换成上海时间"
        ]
        
        for query in test_queries:
            print(f"用户: {query}")
            response = chatbot.chat(query)
            print(f"AI: {response}")
            print("-" * 40)
            
    except Exception as e:
        print(f"LangChain集成演示失败: {str(e)}")
        print("请确保已正确配置API密钥")

def demo_all_features():
    """演示所有功能"""
    print("🎉 日期时间MCP完整功能演示\n")
    
    # 演示基础功能
    demo_date_mcp_server()
    
    # 演示LangChain集成
    demo_langchain_integration()
    
    print("\n✅ 演示完成！")
    print("\n使用说明:")
    print("1. 运行 python date_mcp_server.py - 测试基础功能")
    print("2. 运行 python langchain_date_mcp.py test - 测试集成")
    print("3. 运行 python langchain_date_mcp.py - 交互式聊天")

if __name__ == "__main__":
    demo_all_features()