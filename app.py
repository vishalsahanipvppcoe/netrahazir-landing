import os
from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def home():
    app_url = os.environ.get('APP_URL', 'http://localhost:8502/')
    return render_template('index.html', app_url=app_url)


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, port=port)
