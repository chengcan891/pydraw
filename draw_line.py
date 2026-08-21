import matplotlib.pyplot as plt
import numpy as np

# 用新文件
with open('line_data', 'r', encoding='utf-8') as f:
    s = f.read()

# 按逗号分割
items = s.strip().split(',')
# 过滤掉空字符串（如果有）
items = [item for item in items if item != '']
arr = np.array(items, dtype=float)

if len(arr) % 2 == 1:
    arr = arr[:-1]

points = arr.reshape(-1, 2)
x, y = points[:, 0], points[:, 1]

# 设置中文字体（可选）
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False

plt.figure(figsize=(10, 6))
plt.gca().set_aspect('equal')
plt.plot(x, y, 'b-', linewidth=1)
plt.xlabel('X')
plt.ylabel('Y')
plt.title('数据折线图')
plt.grid(True)
plt.show()