AccessFlow – Role-Based Access Management (RBAC) API

AccessFlow is a Django REST Framework based API implementing Role-Based Access Control (RBAC) with JWT authentication.
It enables secure user registration, login, token refresh, and permission-based access control using a structured role-permission architecture.

🚀 Features

JWT Authentication (Access & Refresh Tokens)

Role-Based Access Control (RBAC)

Fine-grained Permission-Level Control

Secure User Registration & Login

MySQL / SQLite Compatible

Postman-tested APIs

Custom Django User Model

Production-ready architecture structure

🏗 Tech Stack

Python 3.x

Django

Django REST Framework

Simple JWT

MySQL / SQLite

Postman

🧠 Architecture

User → Role → Permission

A user can have multiple roles.

A role can have multiple permissions.

Access to endpoints is enforced using permission codes.

Example:

Role	Permissions
Admin	user_create, user_delete
Manager	user_view
Employee	profile_view
🔐 Authentication Flow

Register user

Login to receive:

Access Token (30 min)

Refresh Token (1 day)

Send token in Authorization header:

Authorization: Bearer <access_token>

🛠 Installation

Clone repository:

git clone https://github.com/jainkritika-hub/AccessFlow.git
cd AccessFlow


Create virtual environment:

python -m venv venv
venv\Scripts\activate


Install dependencies:

pip install -r requirements.txt


Run migrations:

python manage.py migrate


Start server:

python manage.py runserver

📌 API Endpoints
Method	Endpoint	Description
POST	/api/register/	Register user
POST	/api/login/	Obtain JWT token
POST	/api/token/refresh/	Refresh token
GET	/api/admin-only/	Protected endpoint
🎯 Future Enhancements

Swagger API Documentation

Docker Support

Redis Caching

CI/CD Integration

Deployment to AWS

👩‍💻 Author

Kritika Jain
GitHub: https://github.com/jainkritika-hub