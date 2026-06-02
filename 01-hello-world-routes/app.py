"""Basic Flask routes customized by Yazen Albu.

This mini project demonstrates:
- static routes such as /second and /third
- a dynamic route that accepts a value from the URL
- simple HTML returned directly from Flask functions
"""

from flask import Flask

app = Flask(__name__)


def page_layout(title: str, message: str, extra: str = "") -> str:
    """Return a small reusable HTML layout for this beginner project."""
    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{title}</title>
        <style>
            body {{
                margin: 0;
                font-family: Arial, Helvetica, sans-serif;
                background: linear-gradient(135deg, #dbeafe, #f8fafc);
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                color: #1f2937;
                padding: 32px;
            }}
            main {{
                max-width: 780px;
                background: white;
                border-radius: 22px;
                padding: 34px;
                box-shadow: 0 20px 55px rgba(15, 23, 42, 0.14);
            }}
            .tag {{ color: #2563eb; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; }}
            h1 {{ font-size: 2.6rem; margin: 10px 0; }}
            p {{ color: #64748b; line-height: 1.7; }}
            a {{ color: #2563eb; font-weight: 700; text-decoration: none; margin-right: 12px; }}
            a:hover {{ text-decoration: underline; }}
        </style>
    </head>
    <body>
        <main>
            <div class="tag">Flask Learning Project</div>
            <h1>{message}</h1>
            <p>{extra}</p>
            <p>
                <a href="/">Home</a>
                <a href="/second">Second</a>
                <a href="/third">Third</a>
                <a href="/forth/yazen-albu">Dynamic ID</a>
            </p>
            <p>Created by <strong>Yazen Albu</strong></p>
        </main>
    </body>
    </html>
    """


@app.route("/")
def home():
    return page_layout(
        "Yazen Albu - Flask Home",
        "Hello World from Flask",
        "This is my first customized Flask route. The goal is to understand how a URL path connects to a Python function.",
    )


@app.route("/second")
def second():
    return page_layout(
        "Second Page",
        "This is the second page",
        "A static route returns the same response every time the same URL is requested.",
    )


@app.route("/third")
def third():
    return page_layout(
        "Third Page",
        "This is the third page",
        "This page is another simple route used for route-handling practice.",
    )


@app.route("/forth/<string:page_id>")
def forth(page_id):
    return page_layout(
        "Dynamic Route",
        f"Dynamic page ID: {page_id}",
        "This route takes part of the URL and passes it as a variable into the Python function.",
    )


if __name__ == "__main__":
    # host='0.0.0.0' makes the app reachable from outside the EC2 instance.
    # Port 8081 must be open in the EC2 security group for browser access.
    app.run(host="0.0.0.0", port=8081)
