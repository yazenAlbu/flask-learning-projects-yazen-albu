# 04 - Flask Routes and Templates

A Flask project customized by **Yazen Albu** to practice routing, redirects, dynamic routes, and Jinja templates.

## Topics practiced

- Static routes
- Dynamic routes
- `redirect`
- `url_for`
- `render_template`
- Jinja loops and conditions

## Run

```bash
pip install -r requirements.txt
python3 app.py
```

## Routes

| Route | Description |
|---|---|
| `/` | Home page |
| `/about` | About page |
| `/error` | Error page |
| `/admin` | Redirects to `/error` |
| `/greet-admin` | Redirects to dynamic greeting |
| `/<name>` | Dynamic greeting page |
| `/list10` | Renders numbers 1 to 10 |
| `/evens` | Renders even numbers from 1 to 10 |
