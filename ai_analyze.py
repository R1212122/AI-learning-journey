import pandas as pd
import requests
import json

# 1. 读取清洗后的数据
df = pd.read_excel("mock_data_cleaned.xlsx")

# 2. 把数据压缩成摘要
summary = f"""
机械加工工艺数据统计报告：
- 总件数：{len(df)}
- 不合格数：{(df['是否合格']=='不合格').sum()}（不合格率 {(df['是否合格']=='不合格').sum()/len(df)*100:.1f}%）
- 涉及材料：{', '.join(df['材料'].unique())}
- 涉及工序：{', '.join(df['工序名称'].unique())}
- 操作工：{', '.join(df['操作工'].unique())}
- 日期范围：{df['检测日期'].min().date()} ~ {df['检测日期'].max().date()}

不合格详情：
{df[df['是否合格']=='不合格'][['零件名称','工序名称','实测尺寸(mm)','操作工']].to_string(index=False)}
"""

# 3. 喂给AI分析
API_KEY = "sk-e4214d217c5e4abab99540df35ea29da"  # ← 换成你的DeepSeek API Key

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

data = {
    "model": "deepseek-chat",
    "messages": [
        {"role": "system", "content": "你是一个经验丰富的机械制造质量工程师，精通工艺分析和质量控制。"},
        {"role": "user", "content": f"""以下是一批机械加工件的质量数据，请你分析：

{summary}

请回答：
1. 这个批次整体质量怎么样？
2. 不合格品可能是什么原因造成的？
3. 给质检团队提3条改进建议"""}
    ]
}

response = requests.post("https://api.deepseek.com/chat/completions", headers=headers, json=data)
result = response.json()
print("🤖 AI质量分析报告：")
print("=" * 40)
print(result["choices"][0]["message"]["content"])