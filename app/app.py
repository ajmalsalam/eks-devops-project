from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    version = os.getenv('APP_VERSION', '1.0')
    return f'<h1>Flask App v{version}</h1><p>Running on EKS!</p>'

@app.route('/health')
def health():
    return {'status': 'healthy'}, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
