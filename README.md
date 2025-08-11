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

## 配置 OpenAI API 密钥

为了安全地管理您的 OpenAI API 密钥，我们推荐使用 `.env` 文件。请按照以下步骤操作：

1.  在项目根目录下创建一个名为 `.env` 的文件。
2.  将您的 OpenAI API 密钥添加到 `.env` 文件中，格式如下：

    ```
    OPENAI_API_KEY="您的OpenAI API密钥"
    OPENAI_API_BASE="您的OpenAI兼容API基础URL"
    OPENAI_MODEL_NAME="gpt-3.5-turbo" # 例如：gpt-3.5-turbo, gpt-4, llama2
    ```

    请将以下变量替换为您的实际值：
    - `OPENAI_API_KEY`: 您的实际 API 密钥。
    - `OPENAI_API_BASE`: 如果您使用 OpenAI 兼容的 API，请设置此变量为您的 API 基础 URL。例如：`https://api.openai.com/v1` 或 `http://localhost:8000`。
    - `OPENAI_MODEL_NAME`: 您希望使用的模型名称。例如：`gpt-3.5-turbo`, `gpt-4`, `llama2`。

    您可以参考 `.env.example` 文件。

**重要提示**：请勿将 `.env` 文件提交到版本控制系统（如 Git），因为它包含敏感信息。项目已包含 `.gitignore` 文件来忽略 `.env` 文件。


## 使用

运行 `main.py` 文件：

```bash
python main.py
```

然后，您可以在命令行中与聊天机器人进行交互。输入 `exit` 退出。