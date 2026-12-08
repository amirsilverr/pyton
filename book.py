
users = []
books = []
borrows = []

while True:

    print()
    print("===== LIBRARY =====")
    print("1. Users")
    print("2. Books")
    print("3. Borrows")
    print("4. Exit")

    choose = input("Choose: ")

    match choose:

        case "1":

            while True:

                print()
                print("===== USERS =====")
                print("1. Add User")
                print("2. Show Users")
                print("3. Remove User")
                print("4. Edit User")
                print("5. Back")

                choose = input("Choose: ")

                match choose:

                    case "1":

                        code = input("Enter user code: ")

                        found = False

                        for user in users:
                            if user["code"] == code:
                                found = True

                        if found:
                            print("Code already exists!")

                        else:

                            name = input("Enter name: ")
                            age = int(input("Enter age: "))

                            if age >= 18:

                                user = {
                                    "code": code,
                                    "name": name,
                                    "age": age
                                }

                                users.append(user)

                                print("User added!")

                            else:
                                print("Age must be 18 or older!")

                    case "2":

                        if len(users) == 0:
                            print("No users!")

                        else:

                            for user in users:
                                print("----------------")
                                print("Code:", user["code"])
                                print("Name:", user["name"])
                                print("Age:", user["age"])

                    case "3":

                        code = input("Enter user code: ")

                        found = False

                        for user in users:

                            if user["code"] == code:

                                borrowed = False

                                for borrow in borrows:
                                    if borrow["user_code"] == code:
                                        borrowed = True

                                if not borrowed:
                                    users.remove(user)
                                    print("User removed!")

                                else:
                                    print("User has borrowed a book!")

                                found = True
                                break

                        if not found:
                            print("User not found!")

                    case "4":

                        code = input("Enter user code: ")

                        found = False

                        for user in users:

                            if user["code"] == code:

                                name = input("Enter new name: ")
                                age = int(input("Enter new age: "))

                                if age >= 18:

                                    user["name"] = name
                                    user["age"] = age

                                    for borrow in borrows:
                                        if borrow["user_code"] == code:
                                            borrow["user_name"] = name

                                    print("User updated!")

                                else:
                                    print("Invalid age!")

                                found = True
                                break

                        if not found:
                            print("User not found!")

                    case "5":
                        break

                    case _:
                        print("Wrong choice!")


        case "2":

            while True:

                print()
                print("===== BOOKS =====")
                print("1. Add Book")
                print("2. Show Books")
                print("3. Remove Book")
                print("4. Edit Book")
                print("5. Back")

                choose = input("Choose: ")

                match choose:

                    case "1":

                        code = input("Enter book code: ")

                        found = False

                        for book in books:
                            if book["code"] == code:
                                found = True

                        if found:
                            print("Code already exists!")

                        else:

                            name = input("Enter book name: ")
                            author = input("Enter author: ")

                            book = {
                                "code": code,
                                "name": name,
                                "author": author
                            }

                            books.append(book)

                            print("Book added!")

                    case "2":

                        if len(books) == 0:
                            print("No books!")

                        else:

                            for book in books:
                                print("----------------")
                                print("Code:", book["code"])
                                print("Name:", book["name"])
                                print("Author:", book["author"])

                    case "3":

                        code = input("Enter book code: ")

                        found = False

                        for book in books:

                            if book["code"] == code:

                                borrowed = False

                                for borrow in borrows:
                                    if borrow["book_code"] == code:
                                        borrowed = True

                                if not borrowed:
                                    books.remove(book)
                                    print("Book removed!")

                                else:
                                    print("Book is borrowed!")

                                found = True
                                break

                        if not found:
                            print("Book not found!")

                    case "4":

                        code = input("Enter book code: ")

                        found = False

                        for book in books:

                            if book["code"] == code:

                                name = input("Enter new book name: ")
                                author = input("Enter new author: ")

                                book["name"] = name
                                book["author"] = author

                                for borrow in borrows:
                                    if borrow["book_code"] == code:
                                        borrow["book_name"] = name

                                print("Book updated!")

                                found = True
                                break

                        if not found:
                            print("Book not found!")

                    case "5":
                        break

                    case _:
                        print("Wrong choice!")


        case "3":

            while True:

                print()
                print("===== BORROWS =====")
                print("1. Borrow Book")
                print("2. Show Borrows")
                print("3. Return Book")
                print("4. Back")

                choose = input("Choose: ")

                match choose:

                    case "1":

                        user_code = input("Enter user code: ")

                        user_found = False

                        for user in users:

                            if user["code"] == user_code:

                                user_found = True

                                book_code = input("Enter book code: ")

                                book_found = False

                                for book in books:

                                    if book["code"] == book_code:

                                        book_found = True

                                        borrowed = False

                                        for borrow in borrows:
                                            if borrow["book_code"] == book_code:
                                                borrowed = True

                                        if not borrowed:

                                            borrow = {
                                                "user_code": user["code"],
                                                "user_name": user["name"],
                                                "book_code": book["code"],
                                                "book_name": book["name"]
                                            }

                                            borrows.append(borrow)

                                            print("Book borrowed!")

                                        else:
                                            print("Book already borrowed!")

                                if not book_found:
                                    print("Book not found!")

                        if not user_found:
                            print("User not found!")

                    case "2":

                        if len(borrows) == 0:
                            print("No borrows!")

                        else:

                            for borrow in borrows:
                                print("----------------")
                                print("User Code:", borrow["user_code"])
                                print("User Name:", borrow["user_name"])
                                print("Book Code:", borrow["book_code"])
                                print("Book Name:", borrow["book_name"])

                    case "3":

                        code = input("Enter book code: ")

                        found = False

                        for borrow in borrows:

                            if borrow["book_code"] == code:

                                borrows.remove(borrow)

                                print("Book returned!")

                                found = True
                                break

                        if not found:
                            print("Borrow not found!")

                    case "4":
                        break

                    case _:
                        print("Wrong choice!")


        case "4":

            print("Goodbye!")
            break

        case _:
            print("Wrong choice!")
