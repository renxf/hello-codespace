import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# 最简单的图表
plt.plot([1, 2, 3, 4], [1, 4, 9, 16], 'ro-')
plt.title('快速测试')
plt.savefig('test.png')
print("✅ 图片已保存为 test.png，请点击左侧文件查看")