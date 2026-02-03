"""
The program's name: Hangman with numbers
Name: Riddhi Agarwal
Purpose of the program: A guess the number game that is played in Hangman style
Starter code: None
Date: Februrary 3, 2026
"""

import random
the_number = random.randint(1,15)
print("Welcome to Guess the Number – Hangman Style!")
hangman = [
    """
     + ----+
     |
     |
     |
     |
    ===
    """, 
    """
     + ----+
     |     O
     |
     |
     |
    ===
    """,
    """
     + ----+
     |     O
     |     |
     |
     |
    ===
    """,
    """
     + ----+
     |     O
     |     |
     |     |
     |
    ===
    """,
    """
     + ----+
     |     O
     |     |
     |     |
     |    /
    ===
    """,
     """
     + ----+
     |     O
     |     |
     |     |
     |    / \\
    ===
    """,
     """
     + ----+
     |     O
     |    /|
     |     |
     |    / \\
    ===
    """,
    """
     + ----+
     |     O
     |    /|\\
     |     |
     |    / \\
    ===
    """,    
    ]
print(hangman[0])
allowed_guesses = len(hangman)-1
count = 0

while count < allowed_guesses:
    user_guess = int(input("Guess a number between 1 and 15! "))
    if user_guess<1 or user_guess>15:
        print("Please enter a number between 1-15") 
    if user_guess == the_number:
        print("Congratulations! You have guessed the number correctly!")
        break
    if user_guess >0 and user_guess < the_number:
        print("Too Low!")
        count+=1
        print(hangman[count])
    elif user_guess <16 and user_guess > the_number:
        print("Too High!")
        count+=1
        print(hangman[count])
    

if count==allowed_guesses and user_guess != the_number:
    print(f'Unfortunately you have run out of guesses :( The number was {the_number}. Better luck next time!)')