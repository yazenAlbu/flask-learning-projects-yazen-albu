# Flask Learning Projects - Yazen Albu

Beginner-friendly Flask practice projects created and customized by **Yazen Albu** during AWS / DevOps training.

This repository is intentionally simple. It shows the core building blocks of small Flask web applications before moving to more advanced deployment topics such as EC2, security groups, load balancers, and auto scaling.

## Projects

| Folder | Topic | What it demonstrates |
|---|---|---|
| `01-hello-world-routes` | Basic Flask routes | Static routes and dynamic URL parameters |
| `02-jinja-template-basics` | Jinja templates | Passing Python variables into HTML templates |
| `03-if-for-structure` | Jinja if/for | Conditions and loops inside templates |
| `04-routes-and-templates` | Routing + templates | Redirects, dynamic routes, templates, and lists |
| `05-get-post-lcm` | GET / POST form | HTML form handling and LCM calculation |
| `06-form-login-demo` | Login form demo | Basic GET/POST login flow for learning only |

## How to run any project

```bash
cd PROJECT_FOLDER
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 app.py
```

Then open:

```text
http://localhost:8081
```

On an AWS EC2 instance, make sure your security group allows inbound TCP traffic on port `8081` if you use the default port in these apps.

## Notes

- These projects are for learning and portfolio practice.
- The login example is not production-ready and uses a demo password only.
- Do not store real secrets, passwords, AWS keys, or tokens in public repositories.

## Author

**Yazen Albu**  
Aspiring DevOps Engineer | AWS & Cloud Engineering Student  
Berlin, Germany
