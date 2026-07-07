books=[]
while True:
    c=input("1 Add 2 View 3 Exit:")
    if c=="1":books.append(input("Book:"))
    elif c=="2": print(books)
    else: break
