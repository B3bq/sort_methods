import tkinter as TK
import random

def generate_random_numbers():
    # Generate a list of 10 random numbers between 1 and 100
    random_numbers = [random.randint(1, 100) for _ in range(10)]
    return random_numbers

number = generate_random_numbers()
print(number)