# 🚀 日期时间MCP快速开始指南

## 📋 项目概览

这是一个完整的日期时间MCP（Model Context Protocol）服务器实现，包含：
- 基础日期时间功能
- LangChain智能代理集成
- 交互式聊天界面
- 丰富的API接口

## ⚡ 快速开始

### 1️⃣ 安装依赖
```bash
# 安装所有依赖
pip install -r requirements.txt

# 如果pip不可用，使用pip3
pip3 install -r requirements.txt
```

### 2️⃣ 配置API密钥
```bash
# 复制配置文件
cp .env.example .env

# 编辑.env文件，设置您的API密钥
# 支持OpenAI、豆包API等多种服务
```

### 3️⃣ 立即体验

#### 📅 基础功能测试
```bash
# 测试日期时间MCP服务器
python date_mcp_server.py
```

#### 🤖 智能聊天
```bash
# 启动LangChain集成聊天
python langchain_date_mcp.py
```

#### 🎯 完整演示
```bash
# 运行完整演示
python demo_all.py
```

## 💬 使用示例

### 基础查询
```bash
# 获取当前时间
python -c "
from date_mcp_server import DateMCPServer
server = DateMCPServer()
print(server.get_current_time('Asia/Shanghai'))
"
```

### 智能对话
```bash
# 交互式聊天
python langchain_date_mcp.py

# 然后输入：
# 现在几点了？
# 纽约现在几点？
# 今天星期几？
# exit 退出
```

## 🎮 支持的查询类型

| 查询类型 | 示例问题 |
|----------|----------|
| **当前时间** | "现在几点了？"、"上海现在几点？" |
| **时区时间** | "纽约现在是什么时间？"、"伦敦几点了？" |
| **时区转换** | "UTC时间12:00转上海时间"、"北京时间转纽约时间" |
| **时差计算** | "东京和纽约差几小时？"、"中美时差是多少？" |
| **日期格式化** | "格式化成中文格式"、"显示年月日时分秒" |
| **星期查询** | "今天星期几？"、"2025-08-11是星期几？" |

## 🌍 支持的时区

| 时区代码 | 时区名称 | 城市 |
|----------|----------|------|
| `UTC` | 协调世界时 | 全球 |
| `Asia/Shanghai` | 中国标准时间 | 北京 |
| `Asia/Tokyo` | 日本标准时间 | 东京 |
| `America/New_York` | 美国东部时间 | 纽约 |
| `America/Los_Angeles` | 美国太平洋时间 | 洛杉矶 |
| `Europe/London` | 英国时间 | 伦敦 |
| `Europe/Paris` | 欧洲中部时间 | 巴黎 |
| `Australia/Sydney` | 澳大利亚东部时间 | 悉尼 |

## 🔧 API接口

### 快速API调用

```python
# 导入模块
from date_mcp_server import DateMCPServer

# 创建实例
server = DateMCPServer()

# 获取当前时间
current = server.get_current_time("Asia/Shanghai")

# 时区转换
converted = server.convert_timezone(
    "2025-08-11T12:00:00", 
    "UTC", 
    "Asia/Shanghai"
)

# 格式化时间
formatted = server.format_datetime(
    "2025-08-11T12:00:00", 
    "%Y年%m月%d日 %H:%M"
)
```

### LangChain集成

```python
# 智能聊天
from langchain_date_mcp import LangChainDateMCP

chatbot = LangChainDateMCP()
response = chatbot.chat("现在纽约几点了？")
print(response)
```

## ⚠️ 注意事项

1. **API配置**：确保正确设置 `.env` 文件中的API密钥
2. **网络连接**：需要稳定的网络连接访问API服务
3. **时区准确**：时区转换基于实时数据，考虑夏令时变化
4. **错误处理**：所有API都有完整的错误处理和返回信息

## 🐛 故障排除

### 常见问题

| 问题 | 解决方案 |
|------|----------|
| `ModuleNotFoundError` | 运行 `pip install -r requirements.txt` |
| `API key not found` | 检查 `.env` 文件配置 |
| `Network error` | 检查网络连接和代理设置 |
| `Invalid timezone` | 使用支持的时区代码 |

### 调试命令

```bash
# 检查依赖
python -c "import date_mcp_server; print('✅ 依赖正常')"

# 检查API配置
python -c "
import os
from dotenv import load_dotenv
load_dotenv()
print('API_KEY:', '已配置' if os.getenv('OPENAI_API_KEY') else '❌ 未配置')
"

# 测试基础功能
python date_mcp_server.py
```

## 📞 联系与支持

如有问题，请检查：
- 项目README.md完整文档
- 查看错误日志信息
- 确保所有依赖正确安装

---

**🎉 开始体验智能日期时间处理吧！**