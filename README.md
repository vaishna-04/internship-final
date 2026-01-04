# Django Expense Tracker

A web-based Expense Tracker application built using Django.  
It allows users to register, login, and manage their personal expenses securely.

---

## Features

- User Registration, Login, and Logout
- Add, View, Edit, and Delete Expenses
- Category-based expense filtering
- Monthly expense dashboard summary
- Date picker for expense entry
- Secure authentication (each user sees only their own data)
- Clean UI using Bootstrap

---

## Technologies Used

- Python 3
- Django
- SQLite (default database)
- HTML, CSS
- Bootstrap 5

---

## Project Structure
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

 How to Run the Server

Follow the steps below to run the project locally:

Activate the Virtual Environment
env\Scripts\activate

Apply Database Migrations

python manage.py makemigrations
python manage.py migrate

3Start the Development Server

python manage.py runserver
open the Application in Browser

http://127.0.0.1:8000/
The application should now be running successfully.

How to Create a Superuser
A superuser has administrative privileges and can access Django’s admin dashboard.

Create the Superuser

python manage.py createsuperuser
Enter the Required Details
Username

Email (optional)

Password

Access the Admin Panel

http://127.0.0.1:8000/admin/
Log in using the superuser credentials to manage users and application data.

Project Purpose
This project was developed to gain practical experience in:

Django MVC architecture

User authentication and authorization

CRUD operations

Database management

Django Admin Panel

GitHub version control

Author
Vaishna PP
Computer Science & Engineering
KTU

_Last updated by Vaishna PP_
