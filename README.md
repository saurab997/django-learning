# Django Learning — Workshop Days 4 & 5

Hands-on Django learning built during a 9-day Python Django Workshop conducted by **Nischal Lamichhane**, covering Frontend, Backend, and FullStack development.

This repository documents the foundational Django concepts learned in the first two Django sessions — project setup, models, ORM, and admin panel configuration.

> The main project (Student Management System) built using these concepts is continued in a separate repository:
> 👉 [sms-django](https://github.com/saurab997/sms-django)

---

## What This Repo Contains

### Workshop Notes (`django.txt`)
Day-by-day notes covering everything learned in class — written during sessions and cleaned up after.

### Django Project (`guesserproject/`)
A practice Django project used to apply concepts learned in class including views, URLs, templates, models, and the admin panel.

---

## Concepts Covered

### Day 4 — Django Foundations
- Virtual environment setup and Django installation
- Starting a Django project and creating apps
- Registering apps in `settings.py`
- Running the development server
- Creating a superuser and accessing the admin panel
- Customizing the admin panel header and title
- Writing view functions in `views.py`
- Connecting views to URLs in `urls.py`
- Rendering HTML templates
- Understanding the MVT (Model-View-Template) pattern

### Day 5 — Models, ORM & Databases
- Defining models in `models.py`
- Common Django field types (CharField, IntegerField, EmailField, DateField, BooleanField)
- Using `choices` to restrict field values
- ForeignKey relationships and `on_delete=CASCADE`
- The `__str__` method for readable object representation
- Using `@property` for computed fields (e.g. calculating age from date of birth)
- Running migrations (`makemigrations` and `migrate`)
- Registering models in `admin.py`
- Customizing the admin list view with `list_display`, `list_filter`, and `search_fields`
- Django ORM basics via the shell:
  - `Model.objects.all()`
  - `Model.objects.first()`
  - `Model.objects.create(...)`

---

## How to Run Locally

```bash
# 1. Clone the repository
git clone https://github.com/saurab997/django-learning.git
cd django-learning/guesserproject

# 2. Create and activate virtual environment
py -m venv .venv
.venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt

# 4. Apply migrations
py manage.py migrate

# 5. Create a superuser
py manage.py createsuperuser

# 6. Run the development server
py manage.py runserver
```

Then open your browser at `http://127.0.0.1:8000/`

---

## Tech Stack

- Python 3
- Django
- SQLite (default Django database)

---

## Workshop Info
  
| Detail             | Info                           |
| Instructor         | Nischal Lamichhane             |
| Duration           | 9 Days                         |
| Topics             | Frontend · Backend · FullStack |
| Focus of this repo | Days 4 & 5 — Django Foundations + Models |

---

## Project Continuation

The Student Management System project initialized during Day 5 is fully developed in a separate repository:

👉 **[github.com/saurab997/sms-django](https://github.com/saurab997/sms-django)**
