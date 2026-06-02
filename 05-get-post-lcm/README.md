# 05 - Flask GET / POST LCM Calculator

A small Flask form application customized by **Yazen Albu**.

## Topics practiced

- HTML forms
- `GET` versus `POST`
- Reading form data with `request.form`
- Rendering calculation results with Jinja
- Basic input validation

## Run

```bash
pip install -r requirements.txt
python3 app.py
```

## Routes

| Route | Method | Description |
|---|---|---|
| `/` | GET | Shows the LCM form |
| `/calc` | GET / POST | Calculates LCM when form is submitted |
