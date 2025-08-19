import requests

# 设置 Ollama API 地址和模型名称
OLLAMA_URL = "http://127.0.0.1:11434/api/embeddings"
MODEL = "bge-large:latest"

def embed_text(text):
    """极简文本向量化函数"""
    response = requests.post(
        OLLAMA_URL,
        json={"model": MODEL, "prompt": text}
    )
    return response.json()["embedding"]


sentences = [
    "SQL injection vulnerability",
    "SQLi attack on database",
    "Cross site scripting (XSS)"
]

for s in sentences:
    r = embed_text(s)
    print(r[:10])

# print("向量维度:", embeddings.shape)
# print("第一条向量前10个值:", embeddings[0][:10])
