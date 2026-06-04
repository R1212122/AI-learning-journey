import pandas as pd

df = pd.read_excel("mock_process_data.xlsx")

# ========== 1. 日期清洗 ==========
df['检测日期'] = pd.to_datetime(df['检测日期'])
print("✅ 日期已转换:", df['检测日期'].dtype)
print()

# ========== 2. 空值填补 ==========
df['备注'] = df['备注'].fillna("正常")
print("✅ 空值已填补，备注取值:", df['备注'].unique())
print()

# ========== 3. 统计不合格品 ==========
bad = df[df['是否合格'] == '不合格']
print(f"🔴 不合格品详情：")
print(bad[['序号','零件名称','工序名称','实测尺寸(mm)','操作工']])
print()

# ========== 4. 操作工工作量排名 ==========
print("📊 操作工工作量排名：")
print(df['操作工'].value_counts().head())
print()

# ========== 5. 输出一份"干净"的数据 ==========
df.to_excel("mock_data_cleaned.xlsx", index=False)
print("✅ 清洗后数据已保存: mock_data_cleaned.xlsx")

# 最终看一眼
print("\n=== 清洗完成，数据概况 ===")
print(f"总行数: {len(df)}")
print(f"不合格率: {len(bad)/len(df)*100:.1f}%")
print(f"日期范围: {df['检测日期'].min().date()} ~ {df['检测日期'].max().date()}")