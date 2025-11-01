from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app=FastAPI()

class Book(BaseModel):
    id:int
    title:str
    author:str

Books=[
    Book(id=1,title="1984",author="George Orwell"),
    Book(id=2,title="To Kill a Mockingbird",author="Harper Lee"),
    Book(id=3,title="The Great Gatsby",author="F. Scott Fitzgerald"),
    Book(id=4,title="Moby",author="Herman Melville")
]

#Get all Books
@app.get("/books")
def get_all_books():
    return Books

#Get Book by ID
@app.get("/book/{id}")
def get_bookBy_id(id:int):
    for book in Books:
        if book.id==id:
            return book
        raise HTTPException(status_code=404,detail="Book not found")
    return 'message:"Book has been found successfully"'

#add a new Book
@app.post("/book")
def add_book(book:Book):
    Books.append(book)
    return "message:Book has been added successfully,book details:{book}"

#delete a book
@app.delete("/book/{id}")
def delete_book(id:int):
    for index,book in enumerate(Books):
        if book.id==id:
            del Books[index]
            return "message:Book has been deleted successfully"
        raise HTTPException(status_code=404,detail="Book not found")  

#update a book
@app.put("/book/{id}")
def update_by_id(id:int,updated_book:Book):
    for index,books in enumerate(Books):
        if books.id==id:
            Books[index]=updated_book
            return 'MESSAGE:Book has been updated successfully'     
        raise HTTPException(status_code=404,detail="Book already exists") 
    
