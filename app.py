from flask import Flask
from models import (
    init_db,
    get_all_urls,
    get_url,
    insert_url,
    increment_visit_count,
    delete_url_by_code
)

app = Flask(__name__)

@app.route("/")
def hello_world():
    return 'Hello world'

@app.route("/about")
def about():
    return 'this is a about section'

if __name__ == '__main__':
    app.run(debug=True)

