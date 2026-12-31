from flask import Flask, request, redirect, render_template
import random
import string
from models import (
    init_db,
    get_all_urls,
    get_url,
    insert_url,
    increment_visit_count,
    delete_url_by_code
)

app = Flask(__name__)

init_db()

def generate_short_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))


@app.route("/", methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        original_url = request.form['url'].strip()
        # Ensures the unique short_code
        short_code = generate_short_code()
        while get_url(short_code) is not None:
            short_code = generate_short_code()
        insert_url(original_url, short_code)
        return redirect("/")
    all_urls = get_all_urls()
    return render_template('index.html', all_urls=all_urls)


@app.route("/<short_code>")
def redirect_to_url(short_code):
    url = get_url(short_code)
    if url is None:
        return 'Short link not found', 404
    increment_visit_count(short_code)
    return redirect(url[1])


@app.route("/delete/<short_code>", methods=['POST'])
def delete_url(short_code):
    delete_url_by_code(short_code)
    return redirect("/")


@app.route("/about")
def about():
    return 'This is a about section'

import os

if __name__ == '__main__':
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(debug=debug_mode)

