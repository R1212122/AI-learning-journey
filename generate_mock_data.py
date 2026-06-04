import random
from datetime import datetime, timedelta
import openpyxl
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter

# 设置随机种子确保可重复性
random.seed(42)

# 零件名称列表
part_names = [
    "法兰盘A", "传动轴B", "轴承座C", "齿轮D", "壳体E", 
    "连接件F", "支架G", "底座H", "法兰盘I", "传动轴J",
    "轴承座K", "齿轮L", "壳体M", "连接件N", "支架O"
]

# 工序名称列表
process_names = [
    "粗车", "精车", "铣面", "钻孔", "攻丝", "磨削", 
    "热处理", "检验", "焊接", "抛光", "去毛刺", "镀锌"
]

# 材料列表
materials = [
    "45#钢", "Q235", "40Cr", "HT250", "铝合金6061", 
    "不锈钢304", "铜合金", "铸铁", "合金钢", "钛合金"
]

# 公差范围列表
tolerances = [
    "±0.02", "±0.05", "±0.1", "±0.2", "H7", "g6", 
    "k6", "js7", "h8", "f7", "m6", "H8", "G7"
]

# 操作工列表
operators = ["张三", "李四", "王五", "赵六", "陈七"]

# 生成数据
data = []
for i in range(1, 51):
    # 序号
    serial_no = i
    
    # 零件名称
    part_name = random.choice(part_names)
    
    # 工序名称
    process_name = random.choice(process_names)
    
    # 材料
    material = random.choice(materials)
    
    # 图纸尺寸 - 根据零件和工序生成合理的尺寸
    if "轴" in part_name or "杆" in part_name:
        if "车" in process_name:
            drawing_size = f"Φ{random.randint(20, 100)}"
        else:
            drawing_size = f"Φ{random.randint(20, 100)}×{random.randint(100, 500)}"
    elif "盘" in part_name or "法兰" in part_name:
        drawing_size = f"Φ{random.randint(50, 300)}×{random.randint(10, 50)}"
    elif "齿轮" in part_name:
        drawing_size = f"M{random.randint(8, 30)}×{random.randint(20, 100)}"
    elif "座" in part_name or "壳" in part_name:
        drawing_size = f"{random.randint(80, 200)}×{random.randint(60, 150)}"
    else:
        drawing_size = f"{random.randint(30, 150)}×{random.randint(30, 150)}"
    
    # 实测尺寸 - 在图纸尺寸附近随机波动
    if drawing_size.startswith("Φ"):
        base_size = float(drawing_size[1:].split("×")[0])
        measured_size = round(base_size + random.uniform(-0.3, 0.3), 3)
        measured_size_str = f"Φ{measured_size}"
    elif drawing_size.startswith("M"):
        base_size = float(drawing_size[1:].split("×")[0])
        measured_size = round(base_size + random.uniform(-0.1, 0.1), 3)
        measured_size_str = f"M{measured_size}"
    else:
        parts = drawing_size.split("×")
        if len(parts) == 2:
            base_size1 = float(parts[0])
            base_size2 = float(parts[1])
            measured_size1 = round(base_size1 + random.uniform(-0.2, 0.2), 3)
            measured_size2 = round(base_size2 + random.uniform(-0.2, 0.2), 3)
            measured_size_str = f"{measured_size1}×{measured_size2}"
        else:
            base_size = float(parts[0])
            measured_size = round(base_size + random.uniform(-0.2, 0.2), 3)
            measured_size_str = f"{measured_size_size}"
    
    # 公差范围
    tolerance = random.choice(tolerances)
    
    # 是否合格 - 约5%不合格率
    is_pass = "合格" if random.random() > 0.05 else "不合格"
    
    # 操作工
    operator = random.choice(operators)
    
    # 检测日期 - 2026年1月到5月随机
    start_date = datetime(2026, 1, 1)
    end_date = datetime(2026, 5, 31)
    random_days = random.randint(0, (end_date - start_date).days)
    inspection_date = (start_date + timedelta(days=random_days)).strftime("%Y-%m-%d")
    
    # 备注 - 部分行留空，部分填"返工"或"首件"
    if random.random() < 0.7:  # 70%留空
        remark = ""
    elif random.random() < 0.8:  # 10%填"返工"
        remark = "返工"
    else:  # 20%填"首件"
        remark = "首件"
    
    data.append([
        serial_no, part_name, process_name, material, drawing_size, 
        measured_size_str, tolerance, is_pass, operator, inspection_date, remark
    ])

# 创建工作簿
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "机械工艺数据"

# 添加表头
headers = [
    "序号", "零件名称", "工序名称", "材料", "图纸尺寸(mm)", 
    "实测尺寸(mm)", "公差范围(mm)", "是否合格", "操作工", "检测日期", "备注"
]
ws.append(headers)

# 设置表头加粗
for cell in ws[1]:
    cell.font = Font(bold=True)

# 添加数据
for row in data:
    ws.append(row)

# 自动调整列宽
for col in range(1, len(headers) + 1):
    column_letter = get_column_letter(col)
    # 获取列中所有单元格
    column = ws[column_letter]
    # 找到最长的内容
    max_length = 0
    for cell in column:
        try:
            if len(str(cell.value)) > max_length:
                max_length = len(str(cell.value))
        except:
            pass
    # 设置列宽（加上一些余量）
    adjusted_width = min(max_length + 2, 20)  # 限制最大宽度为20
    ws.column_dimensions[column_letter].width = adjusted_width

# 保存文件
output_path = r"C:\Users\R\Desktop\ai-learning-journey\mock_process_data.xlsx"
wb.save(output_path)

print("mock_process_data.xlsx 已生成到桌面/ai-learning-journey/")