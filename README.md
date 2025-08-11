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

**⚠️ 重要：在运行程序之前，您必须配置有效的API密钥！**

为了安全地管理您的 OpenAI API 密钥，我们推荐使用 `.env` 文件。请按照以下步骤操作：

1.  **编辑 .env 文件**：
    项目根目录下已有一个 `.env` 文件，请编辑它并替换为您的实际API密钥：

    ```bash
    # 编辑 .env 文件
    nano .env  # 或使用您喜欢的文本编辑器
    ```

2.  **修改API密钥**：
    将 `YOUR_API_KEY_HERE` 替换为您的实际 OpenAI API 密钥：

    ```
    OPENAI_API_KEY=sk-your-actual-api-key-here
    OPENAI_API_BASE=https://api.openai.com/v1
    OPENAI_CHAT_MODEL_NAME=gpt-3.5-turbo
    OPENAI_EMBEDDING_MODEL_NAME=text-embedding-ada-002
    ```

3.  **获取API密钥**：
    - 如果您使用OpenAI官方API，请访问 https://platform.openai.com/account/api-keys
    - 如果您使用其他兼容OpenAI API的服务，请使用对应服务提供的API密钥

    请将以下变量替换为您的实际值：
    - `OPENAI_API_KEY`: 您的实际 API 密钥。
    - `OPENAI_API_BASE`: 如果您使用 OpenAI 兼容的 API，请设置此变量为您的 API 基础 URL。例如：`https://api.openai.com/v1` 或 `http://localhost:8000`。
    - `OPENAI_CHAT_MODEL_NAME`: 您希望聊天机器人使用的模型名称。例如：`gpt-3.5-turbo`, `gpt-4`, `llama2`。
    - `OPENAI_EMBEDDING_MODEL_NAME`: 您希望知识库示例使用的嵌入模型名称。例如：`text-embedding-ada-002`。
    您可以参考 `.env.example` 文件。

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