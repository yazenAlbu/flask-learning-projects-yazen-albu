"""Flask + Jinja template basics customized by Yazen Albu."""

from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def head():
    """Send two values from Python into an HTML template."""
    return render_template(
        "index.html",
        number1=3,
        number2=8,
        developer="Yazen Albu",
    )


@app.route("/sum")
def number():
    """Calculate a sum in Python, then display the result in HTML."""
    x = 5
    y = 9
    return render_template(
        "body.html",
        value1=x,
        value2=y,
        total=x + y,
        developer="Yazen Albu",
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8081)
