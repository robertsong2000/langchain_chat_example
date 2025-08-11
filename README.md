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