# def greet():
#     print("Hello Python Learners!")
# greet()
# def add(a,b):
#     return a + b
# result = add(5, 3)
# print(f"The result is {result}")

# def greet(name="prospak Academy"):
#     print(f"Hello {name}!")
# greet()

#Simple Calculator

# def add(a, b):
#     return a + b
# def subtract(a, b):
#     return a - b
# def multiply (a, b):
#     return a * b
# def divide(a, b):
#     if b == 0:
#         return "Error: Division by zero is not allowed."
#     return a / b
# while True:
#     print("##########Simple Calculator Menu:##########")
#     print("1. Add")
#     print("2. Subtract")
#     print("3. Multiply")
#     print("4. Divide")
#     print("5. Exit")
#     print("###########################################")
#     choice = int(input("Enter your choice (1-5): "))
#     if choice == 1:
#         num1 = float(input("Enter first number: "))
#         num2 = float(input("Enter second number: "))
#         print(f"Result: {add(num1, num2)}")
#     elif choice == 2:
#         num1 = float(input("Enter first number: "))
#         num2 = float(input("Enter second number: "))
#         print(f"Result: {subtract(num1, num2)}")
#     elif choice == 3:
#         num1 = float(input("Enter first number: "))
#         num2 = float(input("Enter second number: "))
#         print(f"Result: {multiply(num1, num2)}")
#     elif choice == 4:
#         num1 = float(input("Enter first number: "))
#         num2 = float(input("Enter second number: "))
#         print(f"Result: {divide(num1, num2)}")
#     elif choice == 5:
#         print("Exiting the calculator. Goodbye!")
#         break

contact = {}


def MainMenu():
    print("***********Contact Management System***********")
    print("1. Add Contact")
    print("2. View Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. List All Contacts")
    print("6. Exit")
    print("################################################")

def add_contact():
    return "not done."

def update_contact():
    return "Update contact functionality is not implemented yet."

def delete_contact():
    return "Delete contact functionality is not implemented yet."

def list_contacts():
    return "List all contacts functionality is not implemented yet."

def exit_program():
    return "Exiting the program. Goodbye!"

while True:
    MainMenu()
    break