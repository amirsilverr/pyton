
products = []
persons = []
cart = []

while True:

    print()
    print("===== ONLINE SHOP =====")
    print("1. Add product")
    print("2. Remove product")
    print("3. Edit product")
    print("4. Show all products")
    print("5. Add person")
    print("6. Remove person")
    print("7. Edit person")
    print("8. Show all persons")
    print("9. Shop")
    print("10. Exit")

    choose = input("Choose: ")

    match choose:

        # ADD PRODUCT
        case "1":

            code = int(input("Enter product code: "))

            found = False

            for product in products:
                if product[0] == code:
                    found = True

            if found:
                print("Product code already exists!")

            else:

                name = input("Enter product name: ")
                brand = input("Enter brand: ")
                price = float(input("Enter price: "))
                count = int(input("Enter count: "))

                if price < 0 or count < 0:
                    print("Price and count cannot be negative!")

                else:

                    product = [code, name, brand, price, count]
                    products.append(product)

                    print("Product added successfully!")


        # REMOVE PRODUCT
        case "2":

            code = int(input("Enter product code: "))

            found = False

            for product in products:

                if product[0] == code:

                    products.remove(product)
                    print("Product removed successfully!")

                    found = True
                    break

            if not found:
                print("Product not found!")


        # EDIT PRODUCT
        case "3":

            code = int(input("Enter product code: "))

            found = False

            for product in products:

                if product[0] == code:

                    name = input("Enter new name: ")
                    brand = input("Enter new brand: ")
                    price = float(input("Enter new price: "))
                    count = int(input("Enter new count: "))

                    if price < 0 or count < 0:
                        print("Price and count cannot be negative!")

                    else:

                        product[1] = name
                        product[2] = brand
                        product[3] = price
                        product[4] = count

                        print("Product updated successfully!")

                    found = True
                    break

            if not found:
                print("Product not found!")


        # SHOW ALL PRODUCTS
        case "4":

            if len(products) == 0:
                print("No products found!")

            else:

                for product in products:
                    print("--------------------")
                    print("Code:", product[0])
                    print("Name:", product[1])
                    print("Brand:", product[2])
                    print("Price:", product[3])
                    print("Count:", product[4])


        # ADD PERSON
        case "5":

            code = int(input("Enter person code: "))

            found = False

            for person in persons:
                if person[0] == code:
                    found = True

            if found:
                print("Person code already exists!")

            else:

                name = input("Enter person name: ")
                national_code = input("Enter national code: ")

                national_found = False

                for person in persons:
                    if person[2] == national_code:
                        national_found = True

                if national_found:
                    print("National code already exists!")

                else:

                    age = int(input("Enter age: "))

                    if age < 18:
                        print("Age must be 18 or older!")

                    else:

                        person = [code, name, national_code, age]
                        persons.append(person)

                        print("Person added successfully!")


        # REMOVE PERSON
        case "6":

            code = int(input("Enter person code: "))

            found = False

            for person in persons:

                if person[0] == code:

                    persons.remove(person)
                    print("Person removed successfully!")

                    found = True
                    break

            if not found:
                print("Person not found!")


        # EDIT PERSON
        case "7":

            code = int(input("Enter person code: "))

            found = False

            for person in persons:

                if person[0] == code:

                    name = input("Enter new name: ")
                    national_code = input("Enter new national code: ")

                    national_found = False

                    for other_person in persons:
                        if other_person[2] == national_code and other_person[0] != code:
                            national_found = True

                    if national_found:
                        print("National code already exists!")

                    else:

                        age = int(input("Enter new age: "))

                        if age < 18:
                            print("Age must be 18 or older!")

                        else:

                            person[1] = name
                            person[2] = national_code
                            person[3] = age

                            print("Person updated successfully!")

                    found = True
                    break

            if not found:
                print("Person not found!")


        # SHOW ALL PERSONS
        case "8":

            if len(persons) == 0:
                print("No persons found!")

            else:

                for person in persons:
                    print("--------------------")
                    print("Code:", person[0])
                    print("Name:", person[1])
                    print("National Code:", person[2])
                    print("Age:", person[3])


        # SHOP
        case "9":

            if len(persons) == 0:
                print("No persons found!")

            elif len(products) == 0:
                print("No products found!")

            else:

                print()
                print("===== PERSONS =====")

                for person in persons:
                    print("--------------------")
                    print("Code:", person[0])
                    print("Name:", person[1])
                    print("Age:", person[3])

                buyer_code = int(input("Enter buyer code: "))

                buyer_found = False

                for person in persons:
                    if person[0] == buyer_code:
                        buyer_found = True
                        buyer = person

                while not buyer_found:
                    print("Person not found!")
                    buyer_code = int(input("Enter buyer code: "))

                    for person in persons:
                        if person[0] == buyer_code:
                            buyer_found = True
                            buyer = person

                cart = []
                shopping = True

                while shopping:

                    print()
                    print("===== PRODUCTS =====")

                    for product in products:
                        print("--------------------")
                        print("Code:", product[0])
                        print("Name:", product[1])
                        print("Brand:", product[2])
                        print("Price:", product[3])
                        print("Count:", product[4])

                    product_code = int(input("Enter product code: "))

                    product_found = False

                    for product in products:
                        if product[0] == product_code:
                            product_found = True
                            selected_product = product

                    while not product_found:
                        print("Product not found!")
                        product_code = int(input("Enter product code: "))

                        for product in products:
                            if product[0] == product_code:
                                product_found = True
                                selected_product = product

                    count = int(input("How many products do you want? "))

                    while count <= 0 or count > selected_product[4]:

                        if count <= 0:
                            print("Count must be greater than zero!")

                        else:
                            print("This amount is not available!")

                        count = int(input("Enter count again: "))

                    total_price = count * selected_product[3]

                    selected_product[4] = selected_product[4] - count

                    cart.append([
                        buyer[0],
                        buyer[1],
                        selected_product[0],
                        selected_product[1],
                        count,
                        total_price
                    ])

                    print("Product added to cart!")

                    answer = input("Do you want to buy another product? (yes/no): ")

                    if answer.lower() != "yes":
                        shopping = False

                # FINAL CART
                print()
                print("===== SHOPPING CART =====")

                final_price = 0

                for item in cart:

                    print("--------------------")
                    print("Buyer:", item[1])
                    print("Product:", item[3])
                    print("Count:", item[4])
                    print("Total Price:", item[5])

                    final_price = final_price + item[5]

                print("--------------------")
                print("Final Price:", final_price)

                # NATIONAL CODE CONFIRMATION
                confirmed = False

                for i in range(3):

                    national_code = input("Enter your national code to confirm: ")

                    if national_code == buyer[2]:

                        confirmed = True
                        break

                    else:
                        print("Wrong national code!")

                if confirmed:
                    print("Purchase completed successfully!")

                else:
                    print("Purchase cancelled!")

                cart = []


        # EXIT
        case "10":

            print("Goodbye!")
            break

        case _:
            print("Wrong choice!")
