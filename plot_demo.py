import matplotlib.pyplot as plt
import random

# 生成随机数据
data = [random.randint(1, 100) for _ in range(50)]

# 创建图表
plt.figure(figsize=(10, 6))
plt.plot(data, marker='o', linestyle='-', color='blue', alpha=0.7)
plt.title('我的第一个图表', fontsize=16)
plt.xlabel('数据点序号')
plt.ylabel('随机值')
plt.grid(True, alpha=0.3)
plt.show()