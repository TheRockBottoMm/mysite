from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


# TODO: add a /contact route with a contact form
# TODO: add 404 and 500 error handlers


if __name__ == "__main__":
    app.run(debug=True)
