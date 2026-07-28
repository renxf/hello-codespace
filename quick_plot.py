import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# 1. 设置 Matplotlib 使用支持中文的字体（Linux / Codespaces 通用）
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Noto Sans CJK SC', 'WenQuanYi Micro Hei', 'SimHei']
# 2. 解决负号 '-' 显示为方块的问题
plt.rcParams['axes.unicode_minus'] = False

# 最简单的图表
plt.plot([1, 2, 3, 4], [1, 4, 9, 16], 'ro-')
plt.title('Fast testing')
plt.savefig('test.png')
print("✅ 图片已保存为 test.png，请点击左侧文件查看")