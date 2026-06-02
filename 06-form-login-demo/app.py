"""Basic form handling and login flow demo.
Customized by Yazen Albu.

Important: this is a learning project only. It is not a secure authentication system.
"""

from flask import Flask, render_template, request

app = Flask(__name__)

# Demo password for learning only. Never hard-code real passwords in production.
DEMO_PASSWORD = "flaskdemo"


@app.route("/")
def home():
    """Render the main landing page."""
    return render_template("main.html", name="Yazen Albu")


@app.route("/greet", methods=["GET"])
def greet():
    """Read a user value from the query string, for example /greet?user=Yazen."""
    user = request.args.get("user")
    if user:
        return render_template("greet.html", user=user, developer="Yazen Albu")

    warning = 'Send your name using the query string, for example: /greet?user=Yazen'
    return render_template("greet.html", user=warning, developer="Yazen Albu")


@app.route("/login", methods=["GET", "POST"])
def login():
    """Show the login form with GET and process the form with POST."""
    if request.method == "POST":
        user_name = request.form.get("username", "Guest")
        password = request.form.get("password", "")

        if password == DEMO_PASSWORD:
            return render_template("secure.html", user=user_name.title(), developer="Yazen Albu")

        return render_template(
            "login.html",
            user=user_name.title(),
            control=True,
            developer="Yazen Albu",
            demo_password=DEMO_PASSWORD,
        )

    return render_template(
        "login.html",
        control=False,
        developer="Yazen Albu",
        demo_password=DEMO_PASSWORD,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8081)
