import os
from langchain_community.document_loaders import TextLoader
from langchain_openai import OpenAIEmbeddings
try:
    from langchain_chroma import Chroma
except ImportError:
    from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import RetrievalQA
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

# 配置参数
class KnowledgeBaseConfig:
    """知识库配置类"""
    RESTRICT_TO_KNOWLEDGE_BASE = False  # 设置为True限制回答知识库内问题，False允许知识库外回答
    MAX_RETRIEVAL_DOCS = 4  # 检索文档数量

# 加载 .env 文件中的环境变量
load_dotenv()

# 定义知识库路径
KNOWLEDGE_BASE_DIR = "./data"
VECTOR_DB_DIR = "./vector_db"

def load_documents(directory: str):
    """
    从指定目录加载所有文本文件作为文档。
    Args:
        directory (str): 包含文本文件的目录路径。
    Returns:
        list: 加载的文档列表。
    """
    documents = []
    for filename in os.listdir(directory):
        if filename.endswith(".txt"):
            file_path = os.path.join(directory, filename)
            loader = TextLoader(file_path)
            documents.extend(loader.load())
    return documents

def split_documents(documents: list):
    """
    将文档分割成小块。
    Args:
        documents (list): 待分割的文档列表。
    Returns:
        list: 分割后的文档块列表。
    """
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
        add_start_index=True,
    )
    return text_splitter.split_documents(documents)

def create_embeddings_and_vector_store(texts: list):
    """
    创建文本嵌入并构建向量数据库。
    Args:
        texts (list): 待嵌入的文本块列表。
    Returns:
        Chroma: 构建好的 Chroma 向量数据库实例。
    """
    # 初始化嵌入模型
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("未找到 OPENAI_API_KEY 环境变量，请检查 .env 文件")
    
    base_url = os.getenv("OPENAI_API_BASE", "https://api.openai.com/v1")
    model_name = os.getenv("OPENAI_EMBEDDING_MODEL_NAME", "text-embedding-ada-002")
    
    print(f"使用嵌入模型: {model_name}")
    print(f"API基础URL: {base_url}")
    
    # 创建嵌入配置
    embeddings_config = {
        'model': model_name,
        'api_key': api_key
    }
    
    # 为豆包API特殊处理
    if 'volces.com' in base_url or 'doubao' in model_name.lower():
        print("检测到豆包API，使用特殊配置...")
        embeddings_config['base_url'] = base_url
        embeddings_config['check_embedding_ctx_length'] = False
        embeddings_config['model_kwargs'] = {'encoding_format': 'float'}
    else:
        embeddings_config['base_url'] = base_url
    
    embeddings = OpenAIEmbeddings(**embeddings_config)
    
    # 从文档创建向量存储
    # 如果向量数据库已存在，则加载；否则，从头创建
    if os.path.exists(VECTOR_DB_DIR):
        vector_store = Chroma(
            persist_directory=VECTOR_DB_DIR, 
            embedding_function=embeddings,
            collection_name="knowledge_base"
        )
        print("加载现有向量数据库...")
    else:
        print(f"texts的类型: {type(texts)}")
        if texts:
            # 提取 Document 对象的 page_content 属性，转换为字符串列表
            texts_content = [str(doc.page_content).strip() for doc in texts if doc.page_content and str(doc.page_content).strip()]
            
            if not texts_content:
                raise ValueError("没有有效的文本内容可以处理")
                
            print(f"处理后的文本块数量: {len(texts_content)}")
            print(f"第一个文本块的前200字符: {texts_content[0][:200]}...")
            
            try:
                # 确保所有文本都是有效的字符串
                valid_texts = []
                valid_metadatas = []
                
                for text, doc in zip(texts_content, texts):
                    if isinstance(text, str) and text.strip():
                        # 强制转换为字符串，避免编码问题
                        clean_text = str(text).encode('utf-8', 'ignore').decode('utf-8')
                        valid_texts.append(clean_text)
                        valid_metadatas.append(doc.metadata)
                
                if not valid_texts:
                    raise ValueError("没有有效的文本内容可以创建向量存储")
                
                # 分批处理，避免API限制
                batch_size = min(100, len(valid_texts))
                if len(valid_texts) <= batch_size:
                    vector_store = Chroma.from_texts(
                        texts=valid_texts, 
                        embedding=embeddings, 
                        collection_name="knowledge_base",
                        persist_directory=VECTOR_DB_DIR, 
                        metadatas=valid_metadatas
                    )
                else:
                    # 分批处理大量文本
                    vector_store = None
                    for i in range(0, len(valid_texts), batch_size):
                        batch_texts = valid_texts[i:i+batch_size]
                        batch_metadatas = valid_metadatas[i:i+batch_size]
                        
                        if vector_store is None:
                            vector_store = Chroma.from_texts(
                                texts=batch_texts,
                                embedding=embeddings,
                                collection_name="knowledge_base",
                                persist_directory=VECTOR_DB_DIR,
                                metadatas=batch_metadatas
                            )
                        else:
                            vector_store.add_texts(
                                texts=batch_texts,
                                metadatas=batch_metadatas
                            )
                
                # 新版本的Chroma自动持久化，不需要手动调用persist()
                print("创建并持久化向量数据库...")
            except Exception as e:
                print(f"创建向量存储时出错: {e}")
                # 打印更详细的错误信息
                import traceback
                traceback.print_exc()
                raise
        else:
            raise ValueError("No texts provided to create vector store.")
    return vector_store

def setup_qa_chain(vector_store):
    """
    设置问答链。
    Args:
        vector_store (Chroma): 向量数据库实例。
    Returns:
        RetrievalQA: 配置好的问答链实例。
    """
    # 检查API密钥
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("未找到 OPENAI_API_KEY 环境变量，请检查 .env 文件")
    
    # 获取基础URL
    base_url = os.getenv("OPENAI_API_BASE", "https://api.openai.com/v1")
    if base_url and not (base_url.startswith("http://") or base_url.startswith("https://")):
        base_url = f"https://{base_url}"
    
    # 初始化 ChatOpenAI 模型
    chat_model = ChatOpenAI(
        temperature=0,
        model_name=os.getenv("OPENAI_CHAT_MODEL_NAME", "gpt-3.5-turbo"),
        base_url=base_url,
        api_key=api_key
    )
    
    # 设置检索器
    retriever = vector_store.as_retriever(search_kwargs={"k": KnowledgeBaseConfig.MAX_RETRIEVAL_DOCS})
    
    from langchain.chains import ConversationalRetrievalChain
    from langchain_core.prompts import PromptTemplate
    
    # 根据限制模式选择不同的问答链配置
    if KnowledgeBaseConfig.RESTRICT_TO_KNOWLEDGE_BASE:
        # 限制模式：只回答知识库内问题
        qa_chain = RetrievalQA.from_chain_type(
            llm=chat_model,
            chain_type="stuff",
            retriever=retriever,
            return_source_documents=True
        )
        
        class RestrictedQAChain:
            def __init__(self, original_chain):
                self.original_chain = original_chain
            
            def invoke(self, inputs):
                query = inputs.get('query', '')
                relevant_docs = self.original_chain.retriever.invoke(query)
                
                if not relevant_docs:
                    return {
                        'result': '对不起，我只能回答基于知识库的问题。',
                        'source_documents': []
                    }
                
                # 检查相关性
                query_lower = query.lower()
                relevant_scores = []
                for doc in relevant_docs:
                    content = doc.page_content.lower()
                    query_words = [word for word in query_lower.split() if len(word) > 2]
                    if query_words:
                        matches = sum(1 for word in query_words if word in content)
                        relevance_score = matches / len(query_words) if query_words else 0
                        relevant_scores.append(relevance_score)
                    else:
                        relevance_score = 0.5 if any(word in content for word in query_lower.split()) else 0
                        relevant_scores.append(relevance_score)
                
                max_relevance = max(relevant_scores) if relevant_scores else 0
                if max_relevance < 0.1:
                    return {
                        'result': '对不起，我只能回答基于知识库的问题。',
                        'source_documents': []
                    }
                
                result = self.original_chain.invoke(inputs)
                return result
        
        return RestrictedQAChain(qa_chain)
    else:
        # 非限制模式：允许知识库外回答
        # 创建一个更灵活的提示模板
        template = """基于以下上下文回答问题。如果上下文中没有相关信息，请使用你的通用知识来回答。

上下文：
{context}

问题：{question}

回答："""
        
        PROMPT = PromptTemplate(
            template=template,
            input_variables=["context", "question"]
        )
        
        qa_chain = RetrievalQA.from_chain_type(
            llm=chat_model,
            chain_type="stuff",
            retriever=retriever,
            return_source_documents=False,
            chain_type_kwargs={"prompt": PROMPT}
        )
        
        return qa_chain

if __name__ == "__main__":
    print("开始构建知识库...")
    try:
        # 1. 加载文档
        documents = load_documents(KNOWLEDGE_BASE_DIR)
        if not documents:
            print(f"未找到任何文档在 {KNOWLEDGE_BASE_DIR} 目录。请确保您已创建 'data' 目录并放入 .txt 文件。")
        else:
            print(f"加载了 {len(documents)} 份文档。")
            # 2. 分割文档
            texts = split_documents(documents)
            print(f"分割成 {len(texts)} 个文本块。")
            # 3. 创建嵌入并构建向量数据库
            vector_store = create_embeddings_and_vector_store(texts)
            # 4. 设置问答链
            qa_chain = setup_qa_chain(vector_store)

            print("知识库构建完成。您可以开始提问了！")
            print("输入 'exit' 退出。")
            while True:
                query = input("你: ")
                if query.lower() == 'exit':
                    break
                
                try:
                    result = qa_chain.invoke({"query": query})
                    print(f"AI: {result['result']}")
                    if 'source_documents' in result and result['source_documents']:
                        print("来源文档:")
                        for doc in result['source_documents']:
                            print(f"  - {doc.metadata.get('source', '未知来源')}")
                except Exception as e:
                    print(f"查询时出现错误: {e}")
                    print("请检查您的网络连接和API配置")
    except ValueError as e:
        print(f"配置错误: {e}")
        print("请检查您的 .env 文件配置是否正确")
    except Exception as e:
        print(f"程序运行错误: {e}")
        print("请检查您的网络连接和API配置")