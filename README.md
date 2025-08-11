# LangChain 聊天机器人示例

这是一个使用 LangChain 和 OpenAI 构建的简单聊天机器人示例。

## 安装

1. 克隆此仓库：
   ```bash
   git clone <仓库地址>
   cd langchain_chat_example
   ```

2. 创建并激活虚拟环境（推荐）：
   ```bash
   python -m venv venv
   source venv/bin/activate  # macOS/Linux
   # venv\Scripts\activate  # Windows
   ```

3. 安装所需的依赖：
   ```bash
   pip install -r requirements.txt
   ```

## 配置 API 密钥

**⚠️ 重要：在运行程序之前，您必须配置有效的API密钥！**

### 支持多种API服务
本示例支持多种OpenAI兼容API服务，包括：
- OpenAI官方API
- 豆包API（字节跳动）
- 其他OpenAI兼容API服务

### 配置步骤

1.  **创建配置文件**：
    ```bash
    cp .env.example .env
    ```

2.  **编辑 .env 文件**：
    ```bash
    nano .env  # 或使用您喜欢的文本编辑器
    ```

### 📋 不同服务的配置示例

#### 🔵 OpenAI 官方API
```
OPENAI_API_KEY=sk-your-openai-api-key-here
OPENAI_API_BASE=https://api.openai.com/v1
OPENAI_CHAT_MODEL_NAME=gpt-3.5-turbo
OPENAI_EMBEDDING_MODEL_NAME=text-embedding-ada-002
```

#### 🟢 豆包API（字节跳动）
```
OPENAI_API_KEY=your-doubao-api-key-here
OPENAI_API_BASE=https://ark.cn-beijing.volces.com/api/v3
OPENAI_CHAT_MODEL_NAME=doubao-pro-4k
OPENAI_EMBEDDING_MODEL_NAME=doubao-embedding-text-240715
```

#### 🔴 其他兼容API服务
```
OPENAI_API_KEY=your-api-key-here
OPENAI_API_BASE=https://your-api-endpoint.com/v1
OPENAI_CHAT_MODEL_NAME=gpt-3.5-turbo
OPENAI_EMBEDDING_MODEL_NAME=text-embedding-ada-002
```

### 🔑 获取API密钥

| 服务商 | 获取地址 | 说明 |
|--------|----------|------|
| OpenAI | https://platform.openai.com/account/api-keys | 需海外信用卡 |
| 豆包API | https://console.volcengine.com/ark | 字节跳动官方 |
| 其他 | 各服务商官网 | 根据文档配置 |

### ⚙️ 豆包API特殊配置

系统已内置豆包API的自动识别和配置：
- **自动检测**：当检测到 `volces.com` 域名时自动应用特殊配置
- **参数优化**：自动设置 `check_embedding_ctx_length=False` 和 `encoding_format='float'`
- **错误处理**：提供详细的错误提示和调试信息

### 📋 配置参数说明

| 变量名 | 说明 | 示例 |
|--------|------|------|
| `OPENAI_API_KEY` | API密钥 | `71b6611d-0220-4f50-a8f4-91836ff0afa6` |
| `OPENAI_API_BASE` | API基础URL | `https://ark.cn-beijing.volces.com/api/v3` |
| `OPENAI_CHAT_MODEL_NAME` | 聊天模型 | `doubao-pro-4k` 或 `gpt-3.5-turbo` |
| `OPENAI_EMBEDDING_MODEL_NAME` | 嵌入模型 | `doubao-embedding-text-240715` |

### 🔍 故障排除

#### 豆包API常见问题
1. **400错误**：检查模型名称是否正确
2. **401错误**：验证API密钥是否有效
3. **网络错误**：确认网络连接和代理设置

#### 验证配置
```bash
# 测试API连接
python -c "
import os
from dotenv import load_dotenv
load_dotenv()
print('API配置检查:')
print('API_KEY:', '已配置' if os.getenv('OPENAI_API_KEY') else '未配置')
print('API_BASE:', os.getenv('OPENAI_API_BASE', '使用默认值'))
print('CHAT_MODEL:', os.getenv('OPENAI_CHAT_MODEL_NAME', 'gpt-3.5-turbo'))
"
```

**重要提示**：请勿将 `.env` 文件提交到版本控制系统（如 Git），因为它包含敏感信息。项目已包含 `.gitignore` 文件来忽略 `.env` 文件。


### 运行聊天机器人

1.  **安装依赖**：

    ```bash
pip install -r requirements.txt
    ```

2.  **配置环境变量**：

    复制 `.env.example` 文件并重命名为 `.env`，然后根据您的实际情况修改其中的变量：

    ```bash
cp .env.example .env
    ```

    在 `.env` 文件中，您需要配置以下变量：

    *   `OPENAI_API_KEY`：您的 OpenAI API 密钥。
    *   `OPENAI_API_BASE`：如果您使用 OpenAI 兼容的 API 接口，请设置此变量。例如：`https://api.openai.com/v1` 或 `http://localhost:8000`。如果留空，将使用 OpenAI 默认的 API 地址。
    *   `OPENAI_CHAT_MODEL_NAME`：指定您希望聊天机器人使用的模型名称，例如 `gpt-3.5-turbo`。如果留空，将使用 `gpt-3.5-turbo` 作为默认模型。


3.  **运行主程序**：

    ```bash
python main.py
    ```

    现在，您可以在命令行中与聊天机器人进行交互了。

### 运行知识库示例

1.  **准备知识库数据**：

    在项目根目录下创建一个名为 `data` 的文件夹，并将您的文本文件（例如 `.txt` 文件）放入其中。这些文件将作为知识库的来源。

2.  **运行知识库程序**：

    ```bash
python knowledge_base.py
    ```

    程序将加载 `data` 目录中的文档，创建或加载向量数据库，并启动一个问答界面。您可以输入问题，程序将从知识库中检索相关信息并生成回答。

## 📅 日期时间MCP服务器

本项目还包含一个完整的日期时间MCP服务器，提供丰富的日期时间功能。

### 📁 项目结构

```
langchain_chat_example/
├── date_mcp/                    # 日期时间MCP相关文件
│   ├── date_mcp_server.py     # 核心服务器
│   ├── langchain_date_mcp.py  # LangChain集成
│   ├── date_example.py        # 使用示例
│   ├── demo_all.py           # 完整演示
│   └── QUICK_START.md        # 快速开始指南
└── ...
```

### 功能特性

- ✅ **获取当前时间**：支持任意时区
- ✅ **时区转换**：UTC与本地时区互转
- ✅ **时间格式化**：支持多种时间格式
- ✅ **常用时区**：内置8个常用时区
- ✅ **实用工具**：工作时间判断等

### 使用方法

#### 1. 快速开始（推荐）
```bash
cd date_mcp
python QUICK_START.md  # 查看快速指南
```

#### 2. 基础功能测试
```bash
cd date_mcp
python date_mcp_server.py
```

#### 3. 使用示例程序
```bash
cd date_mcp
python date_example.py
```

#### 4. 智能聊天
```bash
cd date_mcp
python langchain_date_mcp.py
```

#### 5. 完整演示
```bash
cd date_mcp
python demo_all.py
```

#### 6. 集成到其他项目
```python
# 从子目录导入
import sys
sys.path.append('date_mcp')
from date_mcp_server import DateMCPServer

# 创建服务器实例
server = DateMCPServer()

# 获取当前时间
current = server.get_current_time("Asia/Shanghai")
print(f"上海时间: {current['data']['datetime']}")

# 时区转换
result = server.convert_timezone("2025-08-11T12:00:00", "UTC", "America/New_York")
print(f"纽约时间: {result['data']['converted_time']}")

# 格式化时间
formatted = server.format_datetime("2025-08-11T12:00:00", "%Y年%m月%d日 %H:%M")
print(f"格式化结果: {formatted['data']['formatted']}")
```

### 支持的时区

| 时区 | 说明 |
|------|------|
| UTC | 协调世界时 |
| Asia/Shanghai | 中国标准时间 |
| Asia/Tokyo | 日本标准时间 |
| America/New_York | 美国东部时间 |
| America/Los_Angeles | 美国太平洋时间 |
| Europe/London | 英国时间 |
| Europe/Paris | 欧洲中部时间 |
| Australia/Sydney | 澳大利亚东部时间 |

### API接口

#### 获取当前时间
```python
get_current_time(timezone: str = "UTC") -> Dict[str, Any]
```

#### 时区转换
```python
convert_timezone(source_time: str, source_tz: str, target_tz: str) -> Dict[str, Any]
```

#### 获取时区列表
```python
get_timezones() -> Dict[str, Any]
```

#### 格式化时间
```python
format_datetime(datetime_str: str, format_str: str) -> Dict[str, Any]
```

## LangChain日期时间MCP集成

这是一个将日期时间MCP服务器与LangChain集成的完整示例，支持智能代理和工具调用。

### 🎯 功能特性

- ✅ **智能工具调用** - 自动识别日期时间相关问题并调用相应工具
- ✅ **多轮对话** - 支持上下文记忆和连续对话
- ✅ **自然语言理解** - 理解各种日期时间相关的问题表达方式
- ✅ **实时响应** - 实时获取和计算日期时间信息
- ✅ **多语言支持** - 支持中文对话和响应

### 📁 文件结构

- `langchain_date_mcp.py` - 主要的集成程序
- `date_mcp_server.py` - 日期时间MCP服务器
- `date_example.py` - 使用示例

### 🚀 使用方法

#### 1. 快速测试
```bash
cd date_mcp
# 运行测试用例
python langchain_date_mcp.py test
```

#### 2. 交互式聊天
```bash
cd date_mcp
# 启动交互式聊天
python langchain_date_mcp.py
```

#### 3. 集成使用
```python
import sys
sys.path.append('date_mcp')
from date_mcp.langchain_date_mcp import LangChainDateMCP

# 创建聊天机器人实例
chatbot = LangChainDateMCP()

# 直接对话
response = chatbot.chat("现在纽约几点了？")
print(response)
```

### 💬 使用示例

#### 获取当前时间
```
用户：现在几点了？
AI：当前北京时间是2025年8月11日 20:55:20，星期一。

用户：纽约现在是什么时间？
AI：纽约现在是2025年8月11日 08:55:20，星期一（UTC-4，夏令时）。
```

#### 时区转换
```
用户：请把UTC时间2025-08-11T12:00:00转换成上海时间
AI：转换结果：2025年8月11日 20:00:00（上海时间，UTC+8）
```

#### 时差计算
```
用户：东京和纽约的时差是多少？
AI：东京和纽约的时差为13小时（东京时间比纽约快13小时）。
当前实时时间对比：
- 东京：2025-08-11 22:01:53
- 纽约：2025-08-11 09:01:53
```

#### 格式化时间
```
用户：请格式化当前时间为中文格式
AI：当前时间的中文格式为：2025年08月11日 20时55分20秒，星期一
```

### 🔧 技术架构

#### 核心组件
1. **DateMCPServer** - 日期时间功能核心
2. **LangChainDateMCP** - LangChain集成类
3. **工具函数** - 四个日期时间工具
4. **智能代理** - 自动工具调用和响应

#### 工具列表
- `get_current_time` - 获取当前时间
- `convert_timezone` - 时区转换
- `get_timezones` - 获取时区列表
- `format_datetime` - 格式化时间

#### 支持的查询类型
- ✅ 当前时间查询（"现在几点了？"）
- ✅ 时区时间查询（"纽约现在几点？"）
- ✅ 时区转换（"UTC转上海时间"）
- ✅ 时差计算（"东京和纽约差几小时？"）
- ✅ 日期格式化（"格式化成中文格式"）
- ✅ 星期查询（"今天星期几？"）
- ✅ 时间戳转换（"现在的时间戳是多少？"）

### 🌏 支持的时区

| 时区代码 | 时区名称 | UTC偏移 |
|----------|----------|---------|
| UTC | 协调世界时 | +00:00 |
| Asia/Shanghai | 中国标准时间 | +08:00 |
| Asia/Tokyo | 日本标准时间 | +09:00 |
| America/New_York | 美国东部时间 | -05:00/-04:00 |
| America/Los_Angeles | 美国太平洋时间 | -08:00/-07:00 |
| Europe/London | 英国时间 | +00:00/+01:00 |
| Europe/Paris | 欧洲中部时间 | +01:00/+02:00 |
| Australia/Sydney | 澳大利亚东部时间 | +10:00/+11:00 |

### 🎮 快速开始

```bash
# 1. 确保依赖已安装
pip install -r requirements.txt

# 2. 配置API密钥
cp .env.example .env
# 编辑 .env 文件，设置您的API密钥

# 3. 启动聊天
python langchain_date_mcp.py

# 4. 开始对话！
# 输入：现在几点了？
# 输入：纽约现在几点？
# 输入：exit 退出
```