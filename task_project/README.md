Task Management API

Overview

A Django REST Framework based Task Management API that allows users to manage personal tasks securely using JWT Authentication.

Features

JWT Authentication
 Create Task
 Update Task
 Delete Task
 List Tasks
 Complete Task
 User Ownership Security

Tech Stack

 Python
 Django
 DRF
 SQLite/PostgreSQL
 JWT

Installation

pip install django

pip install djangorestframework

pip install djangorestframework-simplejwt

python manage.py makemigrations

python manage.py migrate

python manage.py createsuperuser

python manage.py runserver

Endpoints

POST /api/token/

GET /api/tasks/

POST /api/tasks/

PUT /api/tasks/{id}/

DELETE /api/tasks/{id}/

POST /api/tasks/{id}/complete/

