#Enter your mysql password and create a database with a different name if you want and change its name in the code.
#Create table named "Book_Details" in MySQL which will have column's Book_no as int and Book_name as varchar(30).

import mysql.connector as mys
mycon = mys.connect(host = "localhost", user = "root",password = "yourpassword", database = "LibraryManagementSystem")
mycur = mycon.cursor()

class Library:
    Books = []
    

    
    def Add_Books(nbooks):
        nbooks = int(input("Enter the number of books you want to add:"))
        for i in range(nbooks):

            book_no = i+1
            newbook = input(f"Enter name of the book {book_no}:")
            
            addquery = "insert into book_details (book_no,book_name) values({},'{}') ".format(book_no,newbook)
            mycur.execute(addquery)

        mycon.commit()

            

    def Delete_Book(delbook):
        delbook = input("Enter name of the book to delete:")
        delquery = "delete from book_details where book_name = '{}' ".format(delbook)
        mycur.execute(delquery)
        mycon.commit()
        

    def Book_Details(self):
        query = "select * from book_details"
        mycur.execute(query)
        rows = mycur.fetchall()
        for row in rows:
            print(row)

    

print(" \n\n\n                          Library Management System              \n\n\n")




ans = "y"
while ans.lower() == "y":
    Lib = Library()
    print("1.Add_Book" )
    print("2.Delete_Book")
    print("3.Book_Details")
    choice = int(input("Enter your choice:"))

    if choice == 1:
        Lib.Add_Books()
        ans = input("Do you want to keep working?(y/n)")

    elif choice == 2:
        Lib.Delete_Book()
        ans = input("Do you want to keep working?(y/n)")

    elif choice == 3:
        Lib.Book_Details()
        ans = input("Do you want to keep working?(y/n)")


mycon.commit()
mycon.close()

