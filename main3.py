from fastapi import fastapi
app=fastapi()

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
        "year": 2024,
        "is_available": False
    }
]

@app.get(" /books/statistics")
def get_statistics():
    available_books=[]
    borrowed_books=[]

    for i in books:
        if i["is_available"] == True:
            available_books +=1
        else:
            borrowed_books+=1

    return {"borrowed_books":borrowed_books,"available_books":available_books,"total_books":len(books)}

@app.get(" /books/categories")
def get_categories():
    ds=[]
    for i in books:
        if i["category"] not in ds:
            ds.append(i)
    return ds

@app.get(" /books/latest")
def get_latest():
    if len(books) == 0:
        return {
            "message": "No books available"
        }
    
    max=books[0]
    for i in books:
        if i["year"] > max["year"]:
            max=books
    return max