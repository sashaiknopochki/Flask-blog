from flask import Flask, render_template, request
import json


app = Flask(__name__)


@app.route('/')
def index():
    # add code here to fetch the job posts from a file
    with open('data.json', 'r') as f:
        blog_posts = json.load(f)
    return render_template('index.html', posts=blog_posts)


@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method() == ['POST']:
        pass
    return render_template('add.html')

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5001, debug=True)