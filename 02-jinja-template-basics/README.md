# 02 - Jinja Template Basics

A simple Flask + Jinja project customized by **Yazen Albu**.

## Topics practiced

- `render_template`
- Sending Python values to HTML
- Displaying variables with `{{ variable }}`
- Keeping Python logic separate from HTML presentation

## Run

```bash
pip install -r requirements.txt
python3 app.py
```

## Routes

| Route | Description |
|---|---|
| `/` | Shows two numbers passed from Flask to Jinja |
| `/sum` | Shows the sum of two values calculated in Python |
