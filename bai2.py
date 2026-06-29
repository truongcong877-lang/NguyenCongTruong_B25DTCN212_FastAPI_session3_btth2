from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Tran Van B",
        "category": "web",
        "year": 2021,
        "is_available": False
    },
    {
        "id": 3,
        "title": "FastAPI Essentials",
        "author": "Le Van C",
        "category": "programming",
        "year": 2023,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Data Structures and Algorithms",
        "author": "Pham Minh D",
        "category": "computer science",
        "year": 2020,
        "is_available": False
    },
    {
        "id": 5,
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "category": "software engineering",
        "year": 2008,
        "is_available": True
    }
]

@app.get('/books/available')
def get_books_available():
    available_list = [book for book in books if book['is_available'] == True]

    return available_list

@app.get('/books/borrowed')
def get_books_borrowed():
    borrowed_list = [book for book in books if book['is_available'] == False]

    return borrowed_list