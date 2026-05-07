class Library:
    book_list=[]
    @classmethod
    def entry_book(self,book):
        Library.book_list.append(book)

class Book:
    def __init__(self,book_id,title,author):
        self.__book_id=book_id
        self.__book=title
        self.__author=author
        self.__availability= True
        Library.entry_book(self)

    def get_book_id(self):
        return self.__book_id 
    
    def borrow_book(self):
        if self.__availability:
            self.__availability=False
            print(f"{self.__book} borrowed successfully")
        else :
            print(f"{self.__book} is already borrowed")

    def return_book(self):
        if not self.__availability:
            self.__availability=True
            print(f"{self.__book} returned successfully")
        else :
            print(f'"{self.__book}" was not borrowed.')

    def view_book_info(self):
        status="Available"
        if not self.__availability:
            status= "Not Available"
        print("\n BOOk Id = ",self.__book_id)
        print(" BOOk Title = ",self.__book)
        print(" Author = ",self.__author)
        print(" Status = ",status)

b1 = Book(101, "Python Basics", "Karim")
b2 = Book(102, "Data Structures", "Rahim")
b3 = Book(103, "Algorithms", "Sakib")

while True:
    print("\n===== Library Management System =====")
    print("1. View All Books")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Exit")

    choice = input(" Enter your choice : ")
    if choice=="1":
        if len(Library.book_list)==0:
            print("No book available")
        else :
            for book in Library.book_list:
                book.view_book_info()
    elif choice=="2":
        try:
            book_id= int(input("Enter book id : "))
            flag = True
            for id in Library.book_list:
                if id.get_book_id()==book_id:
                    id.borrow_book()
                    flag=False
                    break
            if flag:
                print("Invalid book id")
                
        except ValueError:
            print("Invalid Book id")
    elif choice=='3':
        try:
            book_id= int(input("Enter book id : "))
            flag = True
            for id in Library.book_list:
                if id.get_book_id()==book_id:
                    id.return_book()
                    flag=False
                    break
            if flag:
                print("Invalid book id")
                
        except ValueError:
            print("Invalid Book id")
    elif choice == "4":
        print("Exiting Library System...")
        break

    else:
        print("Invalid choice. Please try again.")
                

 