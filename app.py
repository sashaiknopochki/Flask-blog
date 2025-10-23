from flask import Flask, render_template, request, redirect, url_for
import json


app = Flask(__name__)


@app.route('/')
def index():
    """Creates the index page."""
    with open('data.json', 'r') as f:
        blog_posts = json.load(f)
    return render_template('index.html', posts=blog_posts)


@app.route('/add', methods=['GET', 'POST'])
def add():
    """Writes a new post into the JSON file."""
    if request.method == 'POST':
        with open('data.json', 'r+') as f:
            blog_posts = json.load(f)
            new_id = max(post['id'] for post in blog_posts) + 1
            # Create a new post
            new_post = {
                "id": new_id,
                "author": request.form['author'],
                "title": request.form['title'],
                "content": request.form['content']
            }
            blog_posts.append(new_post)
            f.seek(0)
            json.dump(blog_posts, f, indent=2)
            f.truncate()
    return render_template('add.html')


@app.route('/delete/<int:post_id>')
def delete(post_id: int):
    """Deletes a post from the JSON file."""
    with open('data.json', 'r+') as f:
        blog_posts = json.load(f)
        new_posts = []
        for post in blog_posts:
            if post['id'] != post_id:
                new_posts.append(post)
        f.seek(0)
        json.dump(new_posts, f, indent=2)
        f.truncate()
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5001, debug=True)