from flask import Flask, render_template_string

app = Flask(__name__)

# 首页
@app.route('/')
def home():
    return '''
    <h1>🏠 首页</h1>
    <nav>
        <a href="/about">关于</a> | 
        <a href="/user/小明">用户页面</a> |
        <a href="/api/data">API 示例</a>
    </nav>
    <p>欢迎来到我的网站！</p>
    '''

# 关于页面
@app.route('/about')
def about():
    return '''
    <h1>📖 关于我</h1>
    <p>这是一个用 Flask 创建的网站</p>
    <p><a href="/">← 返回首页</a></p>
    '''

# 动态路由（带参数）
@app.route('/user/<name>')
def user(name):
    return f'''
    <h1>👤 用户：{name}</h1>
    <p>欢迎回来，{name}！</p>
    <p><a href="/">← 返回首页</a></p>
    '''

# 返回 JSON 数据（API 接口）
@app.route('/api/data')
def api_data():
    import json
    data = {
        'name': 'Flask 教程',
        'version': '1.0',
        'features': ['轻量', '灵活', '易学']
    }
    return json.dumps(data, ensure_ascii=False)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)