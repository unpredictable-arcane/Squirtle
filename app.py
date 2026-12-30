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
        # Ensure unique short_code
        short_code = generate_short_code()
        while get_url(short_code) is not None:
            short_code = generate_short_code()
        insert_url(original_url, short_code)
        return redirect("/")
        insert_url(original_url, short_code)
        return redirect("/")
    return 'This is an about section.'
    return render_template('index.html', all_urls=all_urls)

@app.route("/about")
def about():
    return 'This is a about section'

import os

if __name__ == '__main__':
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(debug=debug_mode)

