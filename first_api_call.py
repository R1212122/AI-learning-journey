import requests
import json

API_KEY = "sk-e4214d217c5e4abab99540df35ea29da"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

data = {
    "model": "deepseek-chat",
    "messages": [
        {"role": "system", "content": "你是一个机械行业AI训练师导师"},
        {"role": "user", "content": "请用通俗的语言解释：什么是大语言模型的训练？和机械加工有什么相似之处？"}
    ]
}

response = requests.post(
    "https://api.deepseek.com/chat/completions",
    headers=headers,
    json=data
)

result = response.json()
print("🤖 AI回复：")
print(result["choices"][0]["message"]["content"])