# 📅 日期时间MCP服务器目录

这个目录包含完整的日期时间MCP（Model Context Protocol）服务器实现。

## 📋 文件说明

| 文件名 | 功能描述 |
|--------|----------|
| `date_mcp_server.py` | 核心日期时间服务器，提供API接口 |
| `langchain_date_mcp.py` | LangChain集成，支持智能对话 |
| `date_example.py` | 使用示例和演示代码 |
| `demo_all.py` | 完整功能演示脚本 |
| `QUICK_START.md` | 快速开始指南 |

## 🚀 快速开始

### 基础测试
```bash
# 测试核心功能
python date_mcp_server.py

# 测试使用示例
python date_example.py
```

### 智能对话
```bash
# 快速测试
python langchain_date_mcp.py test

# 交互式聊天
python langchain_date_mcp.py
```

### 完整演示
```bash
# 运行完整演示
python demo_all.py
```

## 📞 集成到其他项目

### 直接导入
```python
# 从子目录导入
import sys
sys.path.append('..')
from date_mcp.date_mcp_server import DateMCPServer

# 使用核心功能
server = DateMCPServer()
current_time = server.get_current_time("Asia/Shanghai")
```

### LangChain集成
```python
# 智能对话集成
import sys
sys.path.append('..')
from date_mcp.langchain_date_mcp import LangChainDateMCP

chatbot = LangChainDateMCP()
response = chatbot.chat("现在纽约几点了？")
```

## 🔗 返回主目录

如需查看完整项目文档，请返回上一级目录查看 `../README.md`