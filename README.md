# Django Expense Tracker

A web-based Expense Tracker application built using Django.  
It allows users to register, login, and manage their personal expenses securely.

---

## 🚀 Features

- User Registration, Login, and Logout
- Add, View, Edit, and Delete Expenses
- Category-based expense filtering
- Monthly expense dashboard summary
- Date picker for expense entry
- Secure authentication (each user sees only their own data)
- Clean UI using Bootstrap

---

## 🛠️ Technologies Used

- Python 3
- Django
- SQLite (default database)
- HTML, CSS
- Bootstrap 5

---

## 📁 Project Structure
```
ExpenseLearning/
│
├── manage.py
├── README.md
├── db.sqlite3
│
├── ExpenseLearning/
│ ├── settings.py
│ ├── urls.py
│ ├── asgi.py
│ └── wsgi.py
│
├── expenses/
│ ├── migrations/
│ ├── models.py
│ ├── views.py
│ ├── forms.py
│ └── urls.py
│
├── members/
│ ├── views.py
│ └── urls.py
│
├── templates/
│ ├── base.html
│ ├── expenses/
│ └── members/
│
└── env/
```