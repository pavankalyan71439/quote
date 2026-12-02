from flask import Flask, render_template

import database
from quote_service import fetch_random_quote, QuoteFetchError

app = Flask(__name__)
database.init_db()


@app.route("/")
def index():
    quote, error = None, None
    try:
        text, author = fetch_random_quote()
        database.save_quote(text, author)
        quote = {"text": text, "author": author}
    except QuoteFetchError as e:
        error = str(e)
    return render_template("index.html", quote=quote, error=error)


@app.route("/history")
def history():
    return render_template("history.html", quotes=database.get_history())


if __name__ == "__main__":
    app.run(debug=True)
