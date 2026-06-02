# 01 - Flask Hello World Routes

A first Flask application customized by **Yazen Albu**.

## Topics practiced

- Creating a Flask app object
- Static routes
- Dynamic routes
- Returning simple HTML from Python
- Running Flask on an EC2-friendly host and port

## Run

```bash
pip install -r requirements.txt
python3 app.py
```

Open:

```text
http://localhost:8081
```

## Routes

| Route | Description |
|---|---|
| `/` | Home page |
| `/second` | Second page |
| `/third` | Third page |
| `/forth/<id>` | Dynamic route showing the ID value |
