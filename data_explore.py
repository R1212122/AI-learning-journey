import pandas as pd

# 1. 读取数据
df = pd.read_excel("mock_process_data.xlsx")
print("=== 原始数据概览 ===")
print(f"行数: {df.shape[0]}, 列数: {df.shape[1]}")
print()

# 2. 查看数据头尾
print("=== 前5行 ===")
print(df.head())
print()
print("=== 后3行 ===")
print(df.tail(3))
print()

# 3. 基本信息
print("=== 列信息 ===")
print(df.info())
print()

# 4. 统计描述
print("=== 数值统计 ===")
print(df.describe())
print()

# 5. 检查空值
print("=== 空值检查 ===")
print(df.isnull().sum())
print(f"总空值数: {df.isnull().sum().sum()}")
print()

# 6. 分类统计
print("=== 各工序数量 ===")
print(df['工序名称'].value_counts())
print()
print("=== 各材料数量 ===")
print(df['材料'].value_counts())
print()
print("=== 合格/不合格分布 ===")
print(df['是否合格'].value_counts())
print()

# 7. 按操作工统计
print("=== 每人检测数量 ===")
print(df['操作工'].value_counts())