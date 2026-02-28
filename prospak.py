# print("Hello World")
# print("This is a sample Python script.")

# name = "Prospak Academy"
# age = 30
# weight = 70.5

# print(f'Name is: {name} Age is:  {age} while weight is: {weight}')

# # Using Operators
# a = 10
# b = 20
# c = a + b # calculating Aliyu`s Salary`
# print(f'The total = {c}')

# amount = 1000
# interest_rate = 0.05
# interest = amount * interest_rate
# print(f'The interest on {amount} at a rate of {interest_rate} is {interest}')

# x = 5
# y = "hello"
# print(f'The text is {y}, and the number is {x}')#this output the string and the number
# # sddfvnbmn,mcsbf gojb fidbv isdlbvj isldbjv isdfbjv isdfb osdflibndb
# # using input function

# print("How can I help you today?")
# anything = input("Please Type Here: ")
# print(f'You said: {anything}')

# print ("###### Age Verification ######")
# age = int (input("How Old are You? "))
# if age >= 18:
#     print("You are an Adult. and you can vote")    
# elif age >= 13:
#     print("You are a Teenager. You can not vote")
# else:
#     print("You are a child and can not vote")

##Using loops
# for i in range(50):
#     print(i)
#printing event numbers
# for i in range(2, 11, 2):
#     print(i)

#loop through string
# name = "Prospak Academy"
# for letter in name:
#     print(letter)
# Looping with user input
# times = int(input("How Many times do you want to print? "))
# for i in range(times):
#     print("Hello World! This is Prospak Academy.")

# Using While Loop
# counter = 1
# while counter <= 5:
#     print(counter)
#     counter += 1

#sample structure
# n = int(input('Enter a Number: '))
# for i in range(1, n+1):
#     if i == 3:
#         continue
#     print(f'Number: {i}')

# Using Functions

# from itertools import count


# def greet():
#     print("Hello World from Prospak Academy!")
#     print("Welcome to Python Programming.")

# def farewell():
#     print ("Good bye!! See you next time.")

# # Call the functions
# greet()
# farewell()


### Using Functions with Parameters
# def welcome(name):
#     print(f'Welcome to Prospak Academy, {name}!')

# welcome("Hi")

##Function that add two numbers
# def add_numbers(a, b):
#     return a + b

# sum = add_numbers(30, 100)
# print(f'The Total is:, {sum}')

# score =50
# score += 100
# print(f'score is: {score}')

#boolean
# age = 23
# print(age == 25)
#type cnoversion

# age_str = input("Enter your age: ")
# age_int = int(age_str)
# print(f'Your age is: {age_int + 5} in 5 years.')


# birth_year = int(input("Enter your birth year: "))
# current_year = 2025
# age = current_year - birth_year
# print(f'You are {age} years old.')


# Celsius to Fahrenheit:
# Fahrenheit to Celsius: C=(F−32)times5/9

# temperature_celsius = float(input("Enter temperature in Celsius: "))
# temperature_fahrenheit = (temperature_celsius * 9/5) + 32
# print(f'Temperature in Fahrenheit is: {temperature_fahrenheit}')
# nputs:


#calculate simple interest
# principal = float(input("Enter the principal amount: "))
# rate = float(input("Enter the annual interest rate: "))
# years = int(input("Enter the number of years: "))
# interest = principal * (rate / 100) * years
# total_amount = principal + interest
# print(f'The total amount after {years} years is: {total_amount}')

# age = 18

# if age < 18:
#  print("You cannot vote.")

# print("This condition will be printed regardless of age.")

# list

# colors = ["red", "green", "blue"]
# print(colors[1]) 
# numbers= [10,20,30,40,50,60]
# print(numbers[::-1])  

#appending to a list
# numbers = [10, 20, 10, 30]
# numbers.append(70)
# numbers.insert(1, 15)
# numbers.remove(10)
# numbers.pop(3)
# print(numbers.count(10))

#matrix calulation
# matrix = [ [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9] ]
# for row in matrix:
#     for element in row:
#         print(element, end=' ')
#     print() 

# Simple Calculator Using Functions
# Define functions using def.
# Pass arguments to functions.
# Use the return statement to send results back.
# Create a simple menu-driven program.
# Handle basic error conditions (e.g., division by zero).

# def add(a,b):
#     return a + b

# def sub(a,b):
#     return a - b

# def multiply(a,b):
#     return a * b
# def division(a,b):
#     if b == 0:
#         return "Error! Division by zero."
#     return a / b

# while True:
#     print("\nSelect operation:")
#     print("1. Add")
#     print("2. Subtract")
#     print("3. Multiply")
#     print("4. Divide")
#     print("5. Exit")

#     choice = input("Enter choice(1/2/3/4/5): ")

#     if choice == '5':
#         print("Exiting Calculator. Goodbye!")
#         break

#     if choice in ('1', '2', '3', '4'):
#         try:
#             num1 = float(input("Enter first number: "))
#             num2 = float(input("Enter second number: "))
#         except ValueError:
#             print("Invalid input. Please enter numeric values.")
#             continue

#         if choice == '1':
#             print(f'Result: {add(num1, num2)}')
#         elif choice == '2':
#             print(f'Result: {sub(num1, num2)}')
#         elif choice == '3':
#             print(f'Result: {multiply(num1, num2)}')
#         elif choice == '4':
#             print(f'Result: {division(num1, num2)}')
#     else:
#         print("Invalid choice. Please select a valid option.")

# GLobal Variable and local access


# global_variable = "I am Global Variable!!"

# def access_global() -> str:
#     print(f"global_variable(); {global_variable}")

# global_variable = "Hii I just change you"
# access_global()

# def define_and_create_local_variable ():
#     print(f"This is the output of {local_variable}")
#     local_variable = "Hey I am local Variable !!"

# # print(f"this is{local_variable}")
# define_and_create_local_variable()

# point_2d = (5, 10)
# rgb_color = (255, 0, 128)
# single_item_tuple = ("Python",) # The comma is essential!

# print(f"2D Point: {point_2d}")
# print(f"RGB Color: {rgb_color}")
# print(f"Single Item Tuple: {single_item_tuple}")
# print(f"Type of single_item_tuple: {type(single_item_tuple)}") 
# print("-" * 30)



        # age = 30
        # weight = 70.5

        # print(f'Name is: {name} Age is:  {age} while weight is: {weight}')

        # # Using Operators
        # a = 10
        # b = 20
        # c = a + b # calculating Aliyu`s Salary`
        # print(f'The total = {c}')

        # amount = 1000
        # interest_rate = 0.05
        # interest = amount * interest_rate
        # print(f'The interest on {amount} at a rate of {interest_rate} is {interest}')

        # x = 5
        # y = "hello"
        # print(f'The text is {y}, and the number is {x}')#this output the string and the number
        # # sddfvnbmn,mcsbf gojb fidbv isdlbvj isldbjv isdfbjv isdfb osdflibndb
        # # using input function

        # print("How can I help you today?")
        # anything = input("Please Type Here: ")
        # print(f'You said: {anything}')

        # print ("###### Age Verification ######")
        # age = int (input("How Old are You? "))
        # if age >= 18:
        #     print("You are an Adult. and you can vote")    
        # elif age >= 13:
        #     print("You are a Teenager. You can not vote")
        # else:
        #     print("You are a child and can not vote")

        ##Using loops
        # for i in range(50):
        #     print(i)
        #printing event numbers
        # for i in range(2, 11, 2):
        #     print(i)

        #loop through string
        # name = "Prospak Academy"
        # for letter in name:
        #     print(letter)
        # Looping with user input
        # times = int(input("How Many times do you want to print? "))
        # for i in range(times):
        #     print("Hello World! This is Prospak Academy.")

        # Using While Loop
        # counter = 1
        # while counter <= 5:
        #     print(counter)
        #     counter += 1

        #sample structure
        # n = int(input('Enter a Number: '))
        # for i in range(1, n+1):
        #     if i == 3:
        #         continue
        #     print(f'Number: {i}')

        # Using Functions

        # # Call the functions
        # greet()
        # farewell()


        ### Using Functions with Parameters
        # def welcome(name):
        #     print(f'Welcome to Prospak Academy, {name}!')

        # welcome("Hi")

        ##Function that add two numbers
        # def add_numbers(a, b):
        #     return a + b

        # sum = add_numbers(30, 100)
        # print(f'The Total is:, {sum}')

        # score =50
        # score += 100
        # print(f'score is: {score}')

        #boolean
        # age = 23
        # print(age == 25)
        #type cnoversion

        # age_str = input("Enter your age: ")
        # age_int = int(age_str)
        # print(f'Your age is: {age_int + 5} in 5 years.')


        # birth_year = int(input("Enter your birth year: "))
        # current_year = 2025
        # age = current_year - birth_year
        # print(f'You are {age} years old.')


        # Celsius to Fahrenheit:
        # Fahrenheit to Celsius: C=(F−32)times5/9

        # temperature_celsius = float(input("Enter temperature in Celsius: "))
        # temperature_fahrenheit = (temperature_celsius * 9/5) + 32
        # print(f'Temperature in Fahrenheit is: {temperature_fahrenheit}')
        # nputs:


        #calculate simple interest
        # principal = float(input("Enter the principal amount: "))
        # rate = float(input("Enter the annual interest rate: "))
        # years = int(input("Enter the number of years: "))
        # interest = principal * (rate / 100) * years
        # total_amount = principal + interest
        # print(f'The total amount after {years} years is: {total_amount}')

        # age = 18

        # if age < 18:
        #  print("You cannot vote.")

        # print("This condition will be printed regardless of age.")

        # list

        # colors = ["red", "green", "blue"]
        # print(colors[1]) 
        # numbers= [10,20,30,40,50,60]
        # print(numbers[::-1])  

        #appending to a list
        # numbers = [10, 20, 10, 30]
        # numbers.append(70)
        # numbers.insert(1, 15)
        # numbers.remove(10)
        # numbers.pop(3)
        # print(numbers.count(10))

        #matrix calulation
        # matrix = [ [1, 2, 3],
        #     [4, 5, 6],
        #     [7, 8, 9] ]
        # for row in matrix:
        #     for element in row:
        #         print(element, end=' ')
        #     print() 

        # Simple Calculator Using Functions
        # Define functions using def.
        # Pass arguments to functions.
        # Use the return statement to send results back.
        # Create a simple menu-driven program.
        # Handle basic error conditions (e.g., division by zero).

        # def add(a,b):
        #     return a + b

        # def sub(a,b):
        #     return a - b

        # def multiply(a,b):
        #     return a * b
        # def division(a,b):
        #     if b == 0:
        #         return "Error! Division by zero."
        #     return a / b

        # while True:
        #     print("\nSelect operation:")
        #     print("1. Add")
        #     print("2. Subtract")
        #     print("3. Multiply")
        #     print("4. Divide")
        #     print("5. Exit")

        #     choice = input("Enter choice(1/2/3/4/5): ")

        #     if choice == '5':
        #         print("Exiting Calculator. Goodbye!")
        #         break

        #     if choice in ('1', '2', '3', '4'):
        #         try:
        #             num1 = float(input("Enter first number: "))
        #             num2 = float(input("Enter second number: "))
        #         except ValueError:
        #             print("Invalid input. Please enter numeric values.")
        #             continue

        #         if choice == '1':
        #             print(f'Result: {add(num1, num2)}')
        #         elif choice == '2':
        #             print(f'Result: {sub(num1, num2)}')
        #         elif choice == '3':
        #             print(f'Result: {multiply(num1, num2)}')
        #         elif choice == '4':
        #             print(f'Result: {division(num1, num2)}')
        #     else:
        #         print("Invalid choice. Please select a valid option.")

        # GLobal Variable and local access


        # global_variable = "I am Global Variable!!"

        # def access_global() -> str:
        #     print(f"global_variable(); {global_variable}")

        # global_variable = "Hii I just change you"
        # access_global()

        # def define_and_create_local_variable ():
        #     print(f"This is the output of {local_variable}")
        #     local_variable = "Hey I am local Variable !!"

        # # print(f"this is{local_variable}")
        # define_and_create_local_variable()

        # point_2d = (5, 10)
        # rgb_color = (255, 0, 128)
        # single_item_tuple = ("Python",) # The comma is essential!

        # print(f"2D Point: {point_2d}")
        # print(f"RGB Color: {rgb_color}")
        # print(f"Single Item Tuple: {single_item_tuple}")
        # print(f"Type of single_item_tuple: {type(single_item_tuple)}") 
        # print("-" * 30)


        # SSimple Contact Management System

# contacts = {}  # Global dictionary to store contacts

# def display_menu():
#     print("\n--- Contact Book Menu ---")
#     print("1. Add Contact")
#     print("2. View Contact")
#     print("3. List All Contacts")
#     print("4. Delete Contact")
#     print("5. Exit")
#     print("-------------------------")

# def add_contact():
#     name = input("Enter contact name: ")
#     phone = input("Enter contact phone: ")
#     email = input("Enter contact email: ")

#     contacts[name] = {"phone": phone, "email": email}
#     print(f"Contact '{name}' added successfully!")

# def view_contact():
#     name = input("Enter contact name to view: ")
#     contact = contacts.get(name)

#     if contact:
#         print(f"Name: {name}")
#         print(f"Phone: {contact['phone']}")
#         print(f"Email: {contact['email']}")
#     else:
#         print(f"Contact '{name}' not found.")

# def list_contacts():
#     if not contacts:
#         print("No contacts found.")
#         return

#     print("\n--- List of Contacts ---")
#     for name, details in contacts.items():
#         print(f"Name: {name}")
#         print(f"Phone: {details['phone']}")
#         print(f"Email: {details['email']}")
#         print("-------------------------")

# def delete_contact():
#     name = input("Enter contact name to delete: ")
#     if name in contacts:
#         del contacts[name]
#         print(f"Contact '{name}' deleted successfully!")
#     else:
#         print(f"Contact '{name}' not found.")

# def main():
#     while True:
#         display_menu()
#         choice = input("Enter your choice (1-5): ")
#         if choice == '1':
#             add_contact()
#         elif choice == '2':
#             view_contact()
#         elif choice == '3':
#             list_contacts()
#         elif choice == '4':
#             delete_contact()
#         elif choice == '5':
#             break
#             print("Exiting Contact Book. Goodbye!")
#         else:
#             print("Invalid choice. Please select a valid option.")

# if __name__ == "__main__":
#     main()

#Lab string analyzer

# phrase = input("Enter a phrase: ")

# def reverse_string(phrase):
#     return phrase[::-1]
# reverse_string = reverse_string(phrase)
# print(f'Reversed String: {reverse_string}')

# string to lower case

# def to_lower_case(phrase):
#     return phrase.lower()
# phrase = to_lower_case(phrase)
# print(f'Lowercase String: {phrase}')

# NUmber guessing Game from 1 to 100

# import random

# def number_guessing():
#     number_to_guess = random.randint(1, 100)
#     attempts = 0

#     print("Welcome to the Number Guessing Game!") 
#     while True:
#         user_guess = int(input("Enter your guess between 1-100: "))
#         attempts += 1

#         if user_guess < number_to_guess:
#             print("Too low! Try again.")
#         elif user_guess > number_to_guess:
#             print("Too high! Try again.")
#         else:
#             print(f"Congratulations! You guessed the number in {attempts} attempts.")
#             break
# number_guessing()

# Note taking app using file to store and timestampp
# import time
# import datetime

# def get_current_timestamp():
#     return datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

# def save_note_to_file(note):
#     with open("notes.txt", "a") as file:
#         file.write(f"{get_current_timestamp()} - {note}\n")

# def menu():
#     print("\n--- Note Taking App Menu ---")
#     print("1. Add Note")
#     print("2. View Notes")
#     print("3. Exit")
#     print("-----------------------------")

# def main():
#     while True:
#         menu()
#         choice = input("Enter your choice (1-3): ")
#         if choice == '1':
#             user_input = input("Enter a note: ")
#             save_note_to_file(user_input)
#             print("Note saved!")
#         elif choice == '2':
#             print("Viewing all notes:")
#             with open("notes.txt", "r") as file:
#                 notes = file.readlines()
#                 for note in notes:
#                     print(note.strip())
#         elif choice == '3':
#             print("Exiting Note Taking App. Goodbye!")
#             break
# if __name__ == "__main__":
#     main()

#Todo App using dictionary with menu 

# Todo App using file to store todos
# TODO_FILE = "todo.txt"

# # Function to display main menu
# def mainmenu():
#     print("\n--- Todo App Menu ---")
#     print("1. Add Todo")
#     print("2. View Todos")
#     print("3. Delete Todo")
#     print("4. Mark Todo as Done")
#     print("5. Exit")
#     print("----------------------")

# # Function to add a new todo
# def add_todo():
#     todo = input("Enter a new todo: ")
#     # Try catch error
#     try:
#         with open(TODO_FILE, "a") as file:
#             file.write(f"{todo}\n")
#         print("Todo added successfully!")
#     except Exception as e:
#         print(f"Error adding todo: {e}")

# # Function to View Todos
# def view_todos():
#     print("Viewing all todos:")
#     with open(TODO_FILE, "r") as file:
#         todos = file.readlines()
#         for todo in todos:
#             # Styling list of Todos with check mark
#             print(f" {todo.strip()}")

# # Function to mark todo as done
# def mark_todo_as_done():
#     print("Marking a todo as done:")
#     with open(TODO_FILE, "r") as file:
#         todos = file.readlines()
#         for i, todo in enumerate(todos):
#             print(f"{i + 1}. {todo.strip()}")
#     choice = int(input("Enter the number of the todo to mark as done: "))
#     if 1 <= choice <= len(todos):
#         todos[choice - 1] = f"[ ☑️ ] {todos[choice - 1].strip()}\n"
#         with open(TODO_FILE, "w") as file:
#             file.writelines(todos)
#         print("Todo marked as done successfully!")
#     else:
#         print("Invalid choice.")

# # Function to delete Todo
# def delete_todo():
#     print("Deleting a todo:")
#     with open(TODO_FILE, "r") as file:
#         todos = file.readlines()
#     for i, todo in enumerate(todos):
#         print(f"{i + 1}. {todo.strip()}")
#     choice = int(input("Enter the number of the todo to delete: "))
#     if 1 <= choice <= len(todos):
#         todos.pop(choice - 1)
#         with open(TODO_FILE, "w") as file:
#             file.writelines(todos)
#         print("Todo deleted successfully!")
#     else:
#         print("Invalid choice.")
# # Program Main Loop
# while True:
#     mainmenu()
#     choice = input("Enter your choice (1-4): ")
#     if choice == '1':
#         add_todo()
#     elif choice == '2':
#         view_todos()
#     elif choice == '3':
#         delete_todo()
#     elif choice == '4':
#         mark_todo_as_done()
#     elif choice == '5':
#         print("Exiting Todo App. Goodbye!")
#         break
#     else:
#         print("Invalid choice. Please select a valid option.")

#####Batch B Python Programming

#Module 3 Lab 2

#Number guessgin Game

# import random

# def number_guessing_game():
#     number_to_guess = random.randint(1, 100)
#     print("Welcome to the Number Guessing Game!")
#     attempts = 0
#     max_attempts = 20
#     while True:
#         user_guess = int(input("Enter Your Guessing Number from 5 - 100 : "))
#         attempts += 1
#         if user_guess < number_to_guess:
#             print("Too low! Try Again.")
#         elif user_guess > number_to_guess:
#             print("Too High! Try Again.")
#         else:
#           print(f"Congratulations! You guessed the number in {attempts} Attempts")

#         if attempts >= max_attempts:
#             print("You exhausted your attempts. Game Over!")
#             break

# number_guessing_game()  
#Module 3 Lab 1
#function
# def great(name ="Prospak"):
#     print(f"Hello Python Learners at {name}")
# great("Academy")

# def add(a,b):
#     return a + b
# result = add(a=5,b=3)

# print(f'The result is: {result}')

# Returning Multiiple values
# def calculate_area_parameter(length, width):
#     area = length * width
#     parameter = 2 * (length + width)
#     return area, parameter # Returning multiple values as a tuple
# a, p = calculate_area_parameter(5, 3)
# print(f'Area: {a}, Parameter: {p}') #using unpacking

#safe division calculator

# def safe_divide():
#     print ("###----Safe Division Calculator-------###")
#     try:
#         num1_str = input("Enter Numerator: ")
#         num1 = float(num1_str)
#         num2_str = input("Enter Denominator: ")
#         num2 = float(num2_str)
#         result = num1 / num2
#         print(f'The result of {num1} divided by {num2} is: {result}')
#     except Exception as e:
#         print(f"An Error occurred: {e}")
# safe_divide()

## REverse String

# input = input("Enter a string: ")
# def reverse_string(input):
#     return input[::-1]
# reverse_string = reverse_string(input)
# print(f'Reversed String is: {reverse_string}')

#Simple Diary App

# import datetime
# NOTE_FILE = "mynotes.txt"

# def menu():
#     print("----Simple Diary App----")
#     print("1. Add Note")
#     print("2. View Notes")
#     print("3. Exit")
#     print("------------------------")
# def add_note():
#     timestamp = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
#     note = input("Enter your note: ")
#     with open(NOTE_FILE, "a") as file:
#         file.write(f"{timestamp} - {note}\n")
#     print("Note added successfully!")
# def view_note():
#     print("Viewing all notes:")
#     with open(NOTE_FILE, "r") as file:
#         notes = file.readlines()
#         for note in notes:
#             print(note.strip())
# def main():
#     while True:
#         menu()
#         choice = input("Enter Your Choice: ")
#         if choice == '1':
#             add_note()
#         elif choice == '2':
#             view_note()
#         elif choice == '3':
#             print("Exiting Diary App. Goodbye!")
#             break
#         else:
#             print("Coming Soon")
# main()


# # Function to calculate a complex value based on input parameters
# def calculate_complex_value(num1, num2, is_addition_mode):
#     # Process the input numbers
#     processed_num1 = num1 * 2 + 5
#     processed_num2 = num2 / 3 - 2
#     if is_addition_mode == True:
#         calculated_result = processed_num1 + processed_num2
#     else:
#         calculated_result = processed_num1 - processed_num2

#     if calculated_result > 100:
#         print("Big result!") # check for big results
#     elif calculated_result < 0:
#         print("Negative result!")
#     else:
#         pass 

#     return calculated_result # final value

# # Main part
# first_num = 25
# second_num = 15
# activate_feature = True

# final_outcome = calculate_complex_value(first_num, second_num, activate_feature)
# print("The outcome is:", final_outcome)

# # End of "Bad Code"

##Student Record System using Dictionary
students_record = {}
def add_student(student_id, name, major, gpa):
    student_details = {"name": name, "major": major, "gpa": gpa}
    students_record[student_id] = student_details
    print(f"Student {name} was addedd successfully! with ID: {student_id}")

def view_student(student_id):
    if student_id in students_record:
        student = students_record[student_id]
        print(f"--- Student Details for ID: {student_id} ---")
        print(f"Name: {student['name']}")
        print(f"Major: {student['major']}")
        print(f"GPA: {student['gpa']:.2f}") # Format GPA to 2 decimal places
    else:
        print(f"Student ID '{student_id}' not found.")

def update_gpa(student_id, new_gpa):
    if student_id in students_record:
        students_record[student_id]["gpa"] = new_gpa
        print(f"Student with id {student_id} GPA updated to {new_gpa:.2f} successfully!")

def list_all_student():
    if not students_record:
        print("No students found.")
        return
    print("--- List of All Students ---")
    for student_id, details in students_record.items():
        print(f"ID: {student_id}, Name: {details['name']}, Major: {details['major']}, GPA: {details['gpa']:.2f}")
        print("-----------------------------")


add_student(1, "Aliyu", "Computer Science", 3.5)
add_student(2, "Aisha", "Mathematics", 3.8)
update_gpa(1, 5.0)
list_all_student()




# print(students_record)
