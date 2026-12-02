# 🎬 CINEVERSE – Movie Review Platform

CINEVERSE is a Django-based movie review web application where users can explore movies, view movie details, and share their opinions through ratings and reviews.

## ✨ Features

- Browse and search movies
- View movie details and average ratings
- Add movie reviews and ratings
- Edit and delete your own reviews
- User registration, login, and logout
- Review ownership and access protection
- Search, sorting, and pagination
- Responsive design for mobile and desktop

## 🛠️ Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML, CSS
- **Database:** SQLite
- **Tools:** VS Code, Git, GitHub

## 📂 Project Structure

```text
CINEVERSE/
├── movie_project/
├── reviews/
│   ├── migrations/
│   ├── static/
│   └── templates/
├── media/
│   └── movie_posters/
├── manage.py
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Saisandeepreddy1430/cineverse.git
cd cineverse
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install django python-dotenv
```

### 4. Create a `.env` file

Create `.env` in the project root and add:

```text
SECRET_KEY=your-generated-secret-key
```

Use your own new Django secret key. Never upload `.env` to GitHub.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## 🎯 Project Goal

The goal of CINEVERSE is to build a practical movie review platform while applying Django concepts such as models, views, templates, authentication, database operations, and CRUD functionality.

## 👨‍💻 Author

**Sai Sandeep**

GitHub: [Saisandeepreddy1430](https://github.com/Saisandeepreddy1430)