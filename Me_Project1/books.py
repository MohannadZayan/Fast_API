from fastapi import Body, FastAPI #?? Allows us to use the dependencies of FASTAPI in our code

app = FastAPI() #?? Creates an instance of the FastAPI class, which is used to define the API endpoints and handle requests.

BOOKS = [
    {'title': 'Title One', 'author': 'Author One', 'category': 'science'},
    {'title': 'Title Two', 'author': 'Author Two', 'category': 'science'},
    {'title': 'Title Three', 'author': 'Author Three', 'category': 'history'},
    {'title': 'Title Four', 'author': 'Author Four', 'category': 'math'},
    {'title': 'Title Five', 'author': 'Author Five', 'category': 'math'},
    {'title': 'Title Six', 'author': 'Author Two', 'category': 'math'}
]
# ?? async is used for asynchronous programming, allowing the function to run without blocking other operations.
@app.get ("/books") #?? Specifies the API endpoint that will call this function when accessed via a GET request.
async def read_all_books():
    return BOOKS #?? Returns a JSON response with the list of books when the endpoint is accessed.






## * ================== PATH PARAMETERS ================== * ##
# *Path parameters are used to capture values from the URL path and pass them as arguments to the function, think of them like a computer file system.

# * Let's take a look at @app.get("/books") for example, "/books" is a static path. Meaning it can't be changed. Which takes us to dynamic path parameters.


## ! Order matters when usign path parameters. If you have a static path and a dynamic path parameter with the same name, the static path will take precedence over the dynamic path parameter.

@app.get ("/books/mybook") # ! Static variable
async def read_book():
    return {'book_title': 'My favorite book!'} #?? Returns a JSON response with the value of the static path parameter when the endpoint is accessed.



@app.get("/books/{book_title}") #?? Specifies the API endpoint that will call this function when accessed via a GET request, with a dynamic parameter in the URL path.
async def read_book(book_title : str):
    for book in BOOKS :  # ?? Iterates through the list of books to find a book with a title that matches the value of the dynamic path parameter.
        if book.get('title').casefold() == book_title.casefold(): #?? Compares the title of each book in the list with the value of the dynamic path parameter, ignoring case sensitivity.
            return book #?? Returns a JSON response with the matching book when found.





## * ================== QUERY PARAMETERS ================== * ##
# * Qery parameters are request parameters that have been attached after a question mark in the URL.
# * They have a key-value pair format.
# * Example URL: 127.0.0.1:8000/books/?category=science
# * Tey are used when filtering or modifying a request. For example in the URL above, we are filtering the books by category.

# ! Query parameters CAN be used WITH path parameters. URL: 127.0.0.1:8000/books/author%20four/?category=science
# ? In the above example. We're first filtering the books by author using a path parameter, and then filtering the results further using a query parameter.


@app.get ("/books/") #?? Specifies the API endpoint that will call this function when accessed via a GET request, with a query parameter in the URL.
async def read_category_by_query(category : str):
    books_to_return = []
    for book in BOOKS :
        if book.get('category').casefold() == category.casefold(): 
            books_to_return.append(book)
    return books_to_return

# * Now let's use both path and query parameters together.


# ! Query parameter solution:
# ! This was placed here because order matters.
# ! The smaller API endpoint should be placed in the front of the file.

@app.get("/books/byauthor/")
async def read_books_by_autor_query(author : str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == author.casefold():
            books_to_return.append(book)
    return books_to_return


@app.get("/books/{book_author}/")
async def read_author_category_by_query(book_author : str, category : str):
    books_to_return =[]
    for book in BOOKS :
        if book.get('author').casefold() == book_author.casefold() and \
                book.get('category').casefold() == category.casefold():
                books_to_return.append(book)

    return books_to_return



# * ================== POST REQUESTS ================== * ##
# * POST requests are used to send data to the server to create a new resource. In

@app.post("/books/create_book")
async def create_book(new_book = Body()):
    BOOKS.append(new_book)



# * ================== PUT REQUESTS ================== * ##
# * PUT requests are used to update an existing resource on the server.

@app.put("/books/update_book")
async def update_book(book_title : str, updated_book = Body()):
    for i, book in enumerate(BOOKS):
        if book.get('title').casefold() == book_title.casefold():
            BOOKS[i] = updated_book
            return BOOKS[i]



# * ================== DELETE REQUESTS ================== * ##
# * DELETE requests are used to delete an existing resource on the server.

@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title : str):
    for i in range (len(BOOKS)):
        if BOOKS[i].get('title').casefold() == book_title.casefold():
            BOOKS.pop(i)
            return {'message': 'Book deleted successfully'}




# * ================== ASSIGNMENT ================== * #
# * Create an API Endpoint that can fetch all books from a specific autor using either path or query parameters. #

# ! Path parameter solution:

@app.get("/books/byauthor/{book_author}")
async def read_books_by_autor_path(author : str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == author.casefold():
            books_to_return.append(book)
    return books_to_return


