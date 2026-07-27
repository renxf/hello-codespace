import matplotlib.pyplot as plt
import random
import mpld3

# 生成数据
data = [random.randint(1, 100) for _ in range(50)]

# 创建图表
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(data, marker='o', linestyle='-', color='blue', alpha=0.7)
ax.set_title('我的第一个图表', fontsize=16)
ax.set_xlabel('数据点序号')
ax.set_ylabel('随机值')
ax.grid(True, alpha=0.3)

# 转为 HTML
html = mpld3.fig_to_html(fig)

# 保存为 HTML 文件
with open('plot.html', 'w') as f:
    f.write(html)

print("✅ 图表已保存为 plot.html")
print("💡 在文件资源管理器中点击 plot.html 查看")