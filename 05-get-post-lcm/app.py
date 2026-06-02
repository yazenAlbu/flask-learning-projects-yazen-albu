"""GET and POST form handling with a simple LCM calculator.
Customized by Yazen Albu.
"""

from math import gcd
from flask import Flask, render_template, request

app = Flask(__name__)


def lcm(num1: int, num2: int) -> int:
    """Calculate the least common multiple of two positive integers."""
    if num1 <= 0 or num2 <= 0:
        raise ValueError("Both numbers must be positive integers.")
    return abs(num1 * num2) // gcd(num1, num2)


@app.route("/")
def index():
    """Show the HTML form. This is a GET request."""
    return render_template("index.html", developer="Yazen Albu")


@app.route("/calc", methods=["GET", "POST"])
def calculate():
    """Handle both GET and POST requests for the calculator page."""
    if request.method == "POST":
        try:
            num1 = int(request.form.get("number1", "0"))
            num2 = int(request.form.get("number2", "0"))
            result = lcm(num1, num2)
            return render_template(
                "result.html",
                result1=num1,
                result2=num2,
                lcm=result,
                developer_name="Yazen Albu",
                error=None,
            )
        except ValueError as exc:
            return render_template(
                "result.html",
                developer_name="Yazen Albu",
                error=str(exc),
            )

    return render_template("result.html", developer_name="Yazen Albu")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8081)
