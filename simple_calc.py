# Simple Calculator with try except for error handling
# def safe_divide():
#     print("--- Safe Division Calculator ---")
#     try:
#        num1_str = input("Enter the Numerator: ")
#        num1 = float(num1_str)
#        num2_str = input("Enter the Denominator: ")
#        num2 = float(num2_str)
#        result = num1 / num2
#        print(f"Result: {result}")
#     except Exception as e:
#         print(f"an error occurred: {e}")

# safe_divide()

#Guessign game using random module
import random
random_number = random.randint(1, 100)
max_attempts = 7
guess_taken = 0
print("Welcome to the Guessing Game!")
while guess_taken < max_attempts:
    try:
       guess = int (input("Enter your guess (1-100): "))
       guess_taken += 1
       if guess < random_number:
           print("Too low, Guess Again!")
       elif guess > random_number:
           print("Too High, guess Again!")
       else:
           print(f"Congratulations! You guessed the number in {guess_taken} attempts.")
           break
    except ValueError:
            print("Invalid input. Please enter a number between 1 and 100.")
       
           