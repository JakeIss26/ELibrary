# 📚 Electronic Library (Backend)

Backend application for an **Electronic Library** with a focus on **Data Structures and Algorithms**.

The project demonstrates practical usage of classical algorithms and data structures in a real backend application.  
All functionality is exposed via REST API and tested using **Postman**.

---

## 🚀 Features

- Book catalog (CRUD)
- Linear search
- Indexed search using Hash Table
- Sorting algorithms:
  - Bubble Sort
  - Merge Sort
  - Quick Sort
- Filtering by year and genre

---

## 🛠 Tech Stack

- Python 3.12+
- Django 5+
- SQLite
- Postman (API testing)



To run the project locally, follow these steps exactly.

1) Clone the repository and navigate into the project directory:
git clone https://github.com/YOUR_USERNAME/ELibrary.git
cd ELibrary

2) Create and activate a virtual environment:
Windows:
python -m venv .venv
.venv\Scripts\activate
macOS / Linux:
python3 -m venv .venv
source .venv/bin/activate

3) Install project dependencies:
pip install -r requirements.txt

4) Apply database migrations (this will create db.sqlite3 locally):
python manage.py migrate

5) Seed the database with sample book data:
python manage.py seed_books

6) Run the development server:
python manage.py runserver

7) Open the application in your browser or test via Postman:
http://127.0.0.1:8000/
Example API requests:
GET http://127.0.0.1:8000/api/books/
GET http://127.0.0.1:8000/api/books/filter/?genre=Programming

The project is now fully running on your local machine.