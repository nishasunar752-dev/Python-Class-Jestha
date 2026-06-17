"""
# Store a secret number in a variable
secret_number = 7

# Variable to keep track of the total number of attempts
attempts = 0

# Start an infinite loop
while True:
    # Ask the user for their guess
    guess = int(input("Guess the secret number: "))
    
    # Increment the attempt count by 1
    attempts += 1
    
    # Check the user's guess using if-elif-else
    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        # If the guess is correct
        print("Congratulations! You guessed the correct number.")
        print(f"Total number of attempts: {attempts}")
   
break  # Exit the loop
"""

