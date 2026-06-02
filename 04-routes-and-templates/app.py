"""Flask routing and templates customized by Yazen Albu."""

from flask import Flask, redirect, render_template, url_for

app = Flask(__name__)


@app.route("/")
def home():
    """Home route: the default page for the application."""
    return render_template("home.html", developer="Yazen Albu")


@app.route("/about")
def about():
    """Static route for a simple about page."""
    return render_template("about.html", developer="Yazen Albu")


@app.route("/error")
def error():
    """Error page used by the admin redirect example."""
    return render_template("error.html", developer="Yazen Albu")


@app.route("/admin")
def admin():
    """Redirect the /admin path to /error for this learning demo."""
    return redirect(url_for("error"))


@app.route("/greet-admin")
def greet_admin():
    """Redirect to the dynamic greeting route with a custom name."""
    return redirect(url_for("greet", name="Yazen Albu - Admin Demo"))


@app.route("/<name>")
def greet(name):
    """Dynamic route: the name in the URL becomes a template variable."""
    return render_template("greet.html", name=name, developer="Yazen Albu")


@app.route("/list10")
def list10():
    """Render a template that creates a list from 1 to 10."""
    return render_template("list10.html", developer="Yazen Albu")


@app.route("/evens")
def evens():
    """Render a template that filters even numbers from 1 to 10."""
    return render_template("evens.html", developer="Yazen Albu")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8081)
