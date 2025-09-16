# PYTHON FLASK API

## ✨ Features

- **User Management:** Register, update, and manage users and their preferences.
- **Dictionary Management:** Add, update, and manage dictionary entries for language learning.
- **Article Management:** Create, edit, and manage articles for language practice.
- **Task Management:** Assign, update, and track language learning tasks for users.
- **Authentication:** Secure user login, registration, and token management.

## 📚 Resources

- [Python](https://www.python.org/)
- [Flask](https://flask.palletsprojects.com/en/stable/)
- [Postgres](https://www.postgresql.org/)

<br>

<img 
    align="left" 
    alt="Python" 
    title="Python"
    width="30px" 
    style="padding-right: 10px;" 
    src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/python/python-original.svg"
/>
<img 
    align="left" 
    alt="Flask" 
    title="Flask"
    width="30px" 
    style="padding-right: 10px;" 
    src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/flask/flask-original.svg"
/>
<img align="left" 
    alt="Postgres" 
    title="Postgres"
    width="30px" 
    style="padding-right: 10px;" 
    src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/postgresql/postgresql-original.svg" />

<br>

## 🧪 Test/Run Project

### Database

You have to create the database first within postgres, after this, you can run the migrations

### Migration utils

Initialize migrations (in the terminal):

```
flask db init
```

Generates the migrations:

```
flask db migrate -m "<migration name>"
```

Apply the changes:

```
flask db upgrade
```

API doc http://127.0.0.1:5000/apidocs/

---
