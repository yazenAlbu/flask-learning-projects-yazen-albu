"""Practice Jinja if conditions and for loops - customized by Yazen Albu."""

from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def head():
    """Render a message and let the template decide how to display it."""
    message = "This is Yazen Albu's first Flask condition practice."
    return render_template("index.html", message=message, developer="Yazen Albu")


@app.route("/list")
def header():
    """Send a Python list into the template and render it with a for loop."""
    names = [
        "Yazen Albu",
        "Linux",
        "Python",
        "Flask",
        "AWS",
        "DevOps",
        "GitHub",
        "Cloud Engineering",
    ]
    return render_template("body.html", items=names, developer="Yazen Albu")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8081)
