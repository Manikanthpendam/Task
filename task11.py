#Conditon and Flow control
'''Assignment 1: Simple if Statement
Write a program that asks the user to input a number and prints whether the number is positive.'''
a = int(input("Enter number:"))
if a > 0:
    print("Number is positive:",a)

'''Assignment 2: if-else Statement
Write a program that asks the user to input a number and prints whether the number is positive or negative.'''
a = int(input("Enter number:"))
if a > 0:
    print("Number is positive:",a)
else:
    print("Number is negative:",a)

'''Assignment 3: if-elif-else Statement
Write a program that asks the user to input a number and prints whether the number is positive, negative, or zero.'''
a = int(input("Enter number:"))
if a > 0:
    print("NUmber is positive:",a)
elif a < 0:
    print("Number is negative:",a)
else:
    print("Number is zero:",a)

'''Assignment 4: Nested if Statement
Write a program that asks the user to input a number and prints whether the number is positive and even, positive and odd, or negative.'''
a = int(input("Enter number:"))
if a > 0:
    if a % 2 == 0:
        print("Number is positive and Even:",a)
if a < 0:
    if a % 2 != 0:
        print("Number is negative and Odd:",a)

'''Lesson 2.2: Loops
Assignment 5: for Loop
Write a program that prints all the numbers from 1 to 10 using a for loop.'''
r = range(1,11)
for i in r:
    print(i) 

'''Assignment 6: while Loop
Write a program that prints all the numbers from 1 to 10 using a while loop.'''
a = 1
while a <= 10:
    print(a)
    a += 1

'''Assignment 7: Nested Loops
Write a program that prints a 5x5 grid of asterisks (*) using nested loops.'''
for i in range(5):
    for j in range(5):
        print("*", end="")
    print()

'''Assignment 8: break Statement
Write a program that asks the user to input numbers until they input 0. The program should print the sum of all the input numbers.'''
total = 0
while True:
    num = int(input("Enter a number (0 to stop): "))
    if num == 0:
        break
    total += num
print("Sum:", total)

'''Assignment 9: continue Statement
Write a program that prints all the numbers from 1 to 10 except 5 using a for loop and continue statement.'''
a = [1,2,3,4,5,6,7,8,9,10]
for i in a:
    if i == 5:
        continue
    print(i)

'''Assignment 10: pass Statement
Write a program that defines an empty function using the pass statement.'''
def my_function():
    pass

my_function()

'''Assignment 11: Combining Loops and Conditionals
Write a program that asks the user to input a number and prints all the even numbers from 1 to that number using a for loop.'''
a = int(input("Enter number:"))
for i in range(1, a+1):
    if i % 2 == 0:
        print(i)

'''Assignment 12: Factorial Calculation
Write a program that calculates the factorial of a number input by the user using a while loop.'''
num = int(input("Enter a number:"))
fact = 1
i = 1
while i <= num:
    fact = fact * i
    i += 1
print("Factorial:", fact)

'''Assignment 13: Sum of Digits
Write a program that calculates the sum of the digits of a number input by the user using a while loop.'''
num = int(input("Enter a number:"))
total = 0
while num > 0:
    digit = num % 10
    total = total + digit
    num = num // 10
print("Sum of digits:", total)

'''Assignment 14: Prime Number Check
Write a program that checks if a number input by the user is a prime number using a for loop.'''
num = int(input("Enter a number: "))

if num <= 1:
    print(num, "is not a prime number")
else:
    for value in range(2, num):
        if num % value == 0:
            print(num, "is not a prime number")
            break
    else:
        print(num, "is a prime number")

'''Assignment 15: Fibonacci Sequence
Write a program that prints the first n Fibonacci numbers, where n is input by the user.'''
n = int(input("Enter a number:"))

a = 0
b = 1
i = 0

while i < n:
    print(a)
    c = a + b
    a = b
    b = c
    i += 1

#Python basics
'''Question 1: Write a Python program to print "Hello, World!"'''
print("Hello, World!")

'''Question 2: Write a Python program that takes a user input and prints it.'''
a = input("Enter input:")
print(a)

'''Question 3: Write a Python program to check if a number is positive, negative, or zero'''
a = int(input("Enter number:"))
if a > 0:
    print("NUmber is positive:",a)
elif a < 0:
    print("Number is negative:",a)
else:
    print("Number is zero:",a)


'''Question 4: Write a Python program to find the largest of three numbers.'''
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a > b and a > c:
    print(a, "is the largest")
elif b > a and b > c:
    print(b, "is the largest")
else:
    print(c, "is the largest")

'''Question 5: Write a Python program to calculate the factorial of a number'''
n = int(input("Enter a number: "))

fact = 1

for i in range(1, n + 1):
    fact = fact * i

print("Factorial:", fact)

'''2. Variables and Data Types
Question 6: Create variables of different data types: integer, float, string, and boolean. Print their values and types.'''
a = 4
b = 0.54
c = "Mani"
d = True
print(a,type(a))
print(b, type(b))
print(c,type(c))
print(d,type(d))

'''Question 7: Write a Python program to swap the values of two variables.'''
a = 10
b = 20

a, b = b, a

print("a =", a)
print("b =", b)

'''Question 8: Write a Python program to convert Celsius to Fahrenheit'''
celsius = float(input("Enter temperature in Celsius: "))

fahrenheit = (celsius * 9/5) + 32

print("Fahrenheit:", fahrenheit)

'''Question 9: Write a Python program to concatenate two strings'''
a = "Mani"
b = "kanth"
print(a+b)

'''Question 10: Write a Python program to check if a variable is of a specific data type'''
a = 10

if isinstance(a, int):
    print("Variable is an integer")
else:
    print("Variable is not an integer")

'''3. Basic Operators (Arithmetic, Comparison, Logical)
Question 11: Write a Python program to perform arithmetic operations: addition, subtraction, multiplication, and division.'''
a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
print("Addition:",a+b)
print("Subtraction:",a-b)
print("Multiplication:",a*b)
print("Division:",a/b)

'''Question 12: Write a Python program to demonstrate comparison operators: equal to, not equal to, greater than, less than.'''
a = int(input("Enter number:"))
b = int(input("Enter number:"))
print("Equal to:",a==b)
print("Not equal to:",a!=b)
print("Greater than:",a>b)
print("Less than:",a<b)

'''Question 13: Write a Python program to demonstrate logical operators: and, or, not'''
a = 15
b = 5
print("And:",a>b and a<b)
print("Or:",a>b or a<b)
print("Not:",not a)

'''Question 14: Write a Python program to calculate the square of a number'''
a = 4
print(a*a)

'''Question 15: Write a Python program to check if a number is even or odd.'''
a = int(input("Enter number:"))
if a % 2 == 0:
    print("Even number")
else:
    print("Odd number")

'''Question 16: Write a Python program to find the sum of the first n natural numbers'''
n = int(input("Enter a number:"))
total = 0
for i in range(1, n+1):
    total += i
print("Sum:", total)

'''Question 17: Write a Python program to check if a year is a leap year.'''
a = int(input("Enter year:"))
if a%4 == 0:
    print("Leap year")
else:
    print("Not a leap year")

'''Question 18: Write a Python program to reverse a string'''
a = "Good Morning"
print("Reversed string:",a [:: -1])

'''Question 19: Write a Python program to check if a string is a palindrome'''
a = input("Enter a string: ")

if a == a[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")

'''Question 20: Write a Python program to sort a list of numbers in ascending order.'''
a = [5, 2, 8, 1, 3]

a.sort()

print("Ascending order:", a)



#Exception handling



'''Assignment 1: Handling ZeroDivisionError
Write a program that takes two numbers from the user and divides the first by the second. Use a try-except block to handle division by zero gracefully.'''
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print("Result:", a / b)

except ZeroDivisionError:
    print("Cannot divide by zero")

'''Assignment 2: Handling ValueError
Write a program that prompts the user to enter an integer. Use a try-except block to catch ValueError if the user enters non-numeric text.'''
try:
    a = int(input("Enter an integer: "))
    print("Number:", a)

except ValueError:
    print("Please enter a valid integer")


'''Assignment 3: Handling Multiple Exceptions
Write a program that asks the user for two numbers and performs division, handling both ValueError and ZeroDivisionError in separate except blocks.'''
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print("Result:", a / b)

except ValueError:
    print("Please enter numbers only")

except ZeroDivisionError:
    print("Cannot divide by zero")

'''Assignment 4: Using else with try-except
Write a program that converts a string to an integer inside a try block, handles ValueError, and uses an else block to print the square of the number if conversion succeeds.'''
try:
    a = int(input("Enter a number: "))

except ValueError:
    print("Invalid input")

else:
    print("Square:", a ** 2)

'''Assignment 5: Using finally for Cleanup
Write a program that opens a file, attempts to read an integer from it, handles potential exceptions, and uses a finally block to ensure a cleanup message is printed and the file is closed.'''
try:
    f = open("sample.txt", "r")
    a = int(f.read())
    print("Number:", a)

except FileNotFoundError:
    print("File not found")

except ValueError:
    print("File does not contain a valid integer")

finally:
    try:
        f.close()
    except NameError:
        pass

    print("Cleanup completed")


'''Assignment 6: Handling FileNotFoundError
Write a function that attempts to open and read a file specified by the user. Catch FileNotFoundError and print a user-friendly error message.'''
def read_file(filename):
    try:
        f = open(filename, "r")
        print(f.read())
        f.close()

    except FileNotFoundError:
        print("File not found")

name = input("Enter filename: ")
read_file(name)

'''Assignment 7: Handling IndexError and KeyError
Write a function that safely retrieves an item from a list by index and a value from a dictionary by key, catching IndexError and KeyError respectively.'''
def retrieve():
    a = [10, 20, 30]
    d = {"name": "John", "age": 20}

    try:
        print(a[5])
    except IndexError:
        print("Invalid list index")

    try:
        print(d["city"])
    except KeyError:
        print("Key not found")

retrieve()

'''Assignment 8: Raising Built-in Exceptions
Write a function set_age(age) that raises a ValueError if the given age is negative or greater than 150. Test the function with valid and invalid inputs.'''
def set_age(age):
    if age < 0 or age > 150:
        raise ValueError("Invalid age")
    else:
        print("Age:", age)

try:
    set_age(25)
    set_age(200)

except ValueError as e:
    print(e)

'''Assignment 9: Creating a Custom Exception
Define a custom exception class named InsufficientFundsError. Create a BankAccount class with a withdraw method that raises InsufficientFundsError when the withdrawal amount exceeds the balance.'''
class InsufficientFundsError(Exception):
    pass

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError("Insufficient balance")
        else:
            self.balance -= amount
            print("Remaining balance:", self.balance)

account = BankAccount(5000)

try:
    account.withdraw(6000)

except InsufficientFundsError as e:
    print(e)

'''Assignment 10: Exception Chaining (raise ... from ...)
Write a function that reads a configuration value from a dictionary and converts it to an integer, catching KeyError or ValueError and raising a custom ConfigError using raise ... from e.'''
class ConfigError(Exception):
    pass

def get_config(data):
    try:
        value = int(data["age"])
        return value

    except (KeyError, ValueError) as e:
        raise ConfigError("Invalid configuration") from e

try:
    print(get_config({"age": "abc"}))

except ConfigError as e:
    print(e)

'''Assignment 11: Input Validation Loop
Write a program that continuously prompts the user to enter a valid positive float until valid input is provided, using exception handling to reject invalid entries.'''
while True:
    try:
        a = float(input("Enter a positive number: "))

        if a > 0:
            print("Valid number:", a)
            break
        else:
            print("Enter a positive number")

    except ValueError:
        print("Invalid input")

'''Assignment 12: Nested try-except Blocks
Write a program that reads a list of numbers from a file and divides 100 by each number, using nested try-except blocks to handle file errors separately from line-level conversion or division errors.'''
try:
    f = open("numbers.txt", "r")

    for line in f:
        try:
            num = int(line)
            print(100 / num)

        except ValueError:
            print("Invalid number")

        except ZeroDivisionError:
            print("Cannot divide by zero")

    f.close()

except FileNotFoundError:
    print("File not found")

'''Assignment 13: Using assert Statements
Write a function calculate_average(numbers) that uses an assert statement to ensure the input list is not empty, and catch AssertionError when testing with an empty list.'''
def calculate_average(numbers):
    assert len(numbers) > 0, "List cannot be empty"

    return sum(numbers) / len(numbers)

try:
    print(calculate_average([]))

except AssertionError as e:
    print(e)

'''Assignment 14: Logging Exceptions
Using the logging module, write a program that catches an exception during a mathematical operation and logs the full stack trace using logging.exception().'''
import logging

logging.basicConfig(level=logging.ERROR)

try:
    a = 10
    b = 0

    print(a / b)

except ZeroDivisionError:
    logging.exception("Error occurred during division")

'''Assignment 15: Safe Type Conversion Utility
Write a function safe_cast(val, to_type, default=None) that attempts to cast val to to_type and returns default if (ValueError, TypeError) occurs. Test with various types.'''
def safe_cast(val, to_type, default=None):
    try:
        return to_type(val)

    except (ValueError, TypeError):
        return default

print(safe_cast("123", int))
print(safe_cast("12.5", float))
print(safe_cast("abc", int, 0))
print(safe_cast(123, str))


'''File handling
Assignment 1: Reading a Text File
Write a program that reads the contents of a text file named sample.txt and prints the entire content to the console. (Create sample.txt first with a few lines of text).'''
file = open("sample.txt", "w")
file.write("""Hello good morning
Learn python""")
file.close()

file = open("sample.txt", "r")
content = file.read()
print(content)
file.close()

'''Assignment 2: Writing to a Text File
Write a program that creates a new text file named output.txt and writes a list of strings (each on a new line) into the file.'''
file = open("output.txt","w")
file.write("Hi")
file.write("\nMy name is Manikanth")
file.close()
file = open("output.txt","r")
content = file.read()
print(content)
file.close()

'''Assignment 3: Appending to a File
Write a program that appends new lines of text to the existing output.txt file without overwriting its previous contents.'''
file = open("output.txt","a")
file.write("\nGood Evening")
file.close()
file = open("output.txt","r")
content = file.read()
print(content)
file.close()

'''Assignment 4: Reading Line by Line
Write a program that reads sample.txt line by line using a loop and prints each line along with its line number.'''
file = open("sample.txt", "w")
file.write("Python is a programming language")
file.write("\nIt is released in 1991")
file.close()

file = open("sample.txt", "r")

line_number = 1

for line in file:
    print(line_number, line)
    line_number += 1

file.close()

'''Assignment 5: Counting Words and Lines
Write a function that takes a filename as input and returns the total number of lines, words, and characters in the file.'''
def count_file(filename):
    file = open(filename, "r")

    content = file.read()

    lines = content.splitlines()
    words = content.split()
    characters = len(content)

    file.close()

    return len(lines), len(words), characters

file = open("sample.txt", "w")
file.write("""Hello good morning
Learn Python
Python is easy""")
file.close()

a = count_file("sample.txt")

print("Lines:", a[0])
print("Words:", a[1])
print("Characters:", a[2])

'''Assignment 6: Copying File Contents
Write a program that copies the contents of sample.txt into a new file named copy.txt.'''
file = open("sample.txt","r")
content = file.read()
file.close()

file = open("coppy.txt","w")
file.write(content)
file.close()
print("File copied successfully")

'''Assignment 7: Searching for a Word in a File
Write a function that searches for a specific word in sample.txt and prints the line numbers where the word appears.'''
def search_word(word):
    file = open("sample.txt","r")
    for line_number, line in enumerate(file, start = 1):
        if word in line:
            print("word found in line:", line_number)
    file.close()
search_word("Python")

'''Assignment 8: Reading and Writing CSV Files
Using the csv module, write a list of dictionaries representing students (name, age, grade) to a file named students.csv, then read it back and print each row.'''
import csv

students = [
    {"name": "Mani", "age": 21, "grade": "A"},
    {"name": "Rahul", "age": 20, "grade": "B"},
    {"name": "Ravi", "age": 19, "grade": "A"}
]

file = open("students.csv", "w", newline="")

writer = csv.DictWriter(file, fieldnames=["name", "age", "grade"])
writer.writeheader()
writer.writerows(students)

file.close()

file = open("students.csv", "r")

reader = csv.DictReader(file)

for row in reader:
    print(row)
file.close()

'''Assignment 9: Reading and Writing JSON Files
Using the json module, serialize a Python dictionary containing configuration settings into config.json, then load it back and print the values.'''
import json

config = {
    "name": "Python Project",
    "version": 1.0,
    "debug": True,
    "language": "English"
}

file = open("config.json", "w")
json.dump(config, file)
file.close()

file = open("config.json", "r")
data = json.load(file)
file.close()

print(data)

'''Assignment 10: Binary File Operations
Write a program that reads an image or binary file in binary read mode ('rb') and writes a duplicate in binary write mode ('wb').'''
file = open("image.jpg", "rb")
content = file.read()
file.close()

file = open("copy.jpg", "wb")
file.write(content)
file.close()

print("File copied successfully")

'''Assignment 11: File Pointer Manipulation (seek and tell)
Write a program that opens sample.txt, reads the first 10 characters, prints the current file pointer position using tell(), resets the pointer to the beginning using seek(0), and reads the first line.'''
file = open("sample.txt", "r")

content = file.read(10)
print("First 10 characters:", content)

print("File pointer position:", file.tell())

file.seek(0)

content = file.readline()
print("First line:", content)

file.close()

'''Assignment 12: Filtering Lines into a New File
Write a program that reads sample.txt and writes only the lines that contain more than 5 words into a new file named filtered.txt.'''
file = open("sample.txt", "r")
new_file = open("filtered.txt", "w")

for line in file:
    words = line.split()
    if len(words) > 5:
        new_file.write(line)

file.close()
new_file.close()

print("Filtered lines saved successfully")


'''Assignment 13: Merging Multiple Files
Write a program that reads the contents of two text files (file1.txt and file2.txt) and merges them into a third file (merged.txt).'''
file1 = open("file1.txt", "w")
file1.write("Hello Python")
file1.close()

file2 = open("file2.txt", "w")
file2.write("Learn File Handling")
file2.close()

file1 = open("file1.txt", "r")
content1 = file1.read()
file1.close()

file2 = open("file2.txt", "r")
content2 = file2.read()
file2.close()

file3 = open("merged.txt", "w")
file3.write(content1)
file3.write("\n")
file3.write(content2)
file3.close()

print("Files merged successfully")

'''Assignment 14: Log File Analyzer
Write a program that reads a log file (app.log) and counts how many times 'INFO', 'WARNING', and 'ERROR' appear.'''
file = open("app.log", "w")
file.write("""INFO: Application started
WARNING: Low memory
ERROR: File not found
INFO: User logged in
ERROR: Connection failed
WARNING: Disk space low""")
file.close()

file = open("app.log", "r")
content = file.read()

info = content.count("INFO")
warning = content.count("WARNING")
error = content.count("ERROR")

print("INFO:", info)
print("WARNING:", warning)
print("ERROR:", error)

file.close()

'''Assignment 15: Context Managers (with statement)
Write a custom context manager class or generator function that opens a file, logs when the file is opened and closed, and ensures the file is properly closed even if an error occurs.'''
class MyFile:
    def __enter__(self):
        print("File opened")
        self.file = open("sample.txt", "r")
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        self.file.close()
        print("File closed")

with MyFile() as file:
    content = file.read()
    print(content)


'''Functions


Assignment 1: Simple Function
Define a function that takes a single integer as input and returns its square. Test the function with different inputs.'''
def number(num):
    a = print(num * num)
number(3)

'''Assignment 2: Multiple Arguments
Define a function that takes two integers as input and returns their sum. Test the function with different inputs.'''
def add(a,b):
    return (a+b)
a = int(input("Enter number:"))
b = int(input("Enter number:"))
x = add(a,b)
print(x)

'''Assignment 3: Default Arguments
Define a function that takes two integers as input and returns their sum. The second integer should have a default value of 5. Test the function with different inputs.'''
def add(a, b = 5):
    return (a+b)
a = int(input("Enter number:"))
x = add(a, b = 5)
print(x)

'''Assignment 4: Keyword Arguments
Define a function that takes three named arguments: first_name, last_name, and age, and returns a formatted string. Test the function with different inputs.'''
def name(first_name, last_name, age):
    return f"First name:{first_name}, Last name:{last_name}, Age:{age}"
x = name(first_name = "Manikanth", last_name = "Pendam", age = 21)
print(x)

'''Assignment 5: Variable-length Arguments
Define a function that takes a variable number of integer arguments and returns their product. Test the function with different inputs.'''
def mul(*num):
    result = 1
    for i in num:
        result = result * i
    return result

x = mul(5, 6)
print(x)

y = mul(2, 3, 4)
print(y)

'''Assignment 6: Nested Functions
Define a function that contains another function inside it. The outer function should take two integers as input and return the result of the inner function, which multiplies the two integers. Test the function with different inputs.'''
def mul(a, b):
    def multiply(a, b):
        return a * b

    return multiply(a, b)

x = mul(5, 3)
print(x)

y = mul(2, 6)
print(y)

'''Assignment 7: Returning Multiple Values
Define a function that takes a single integer as input and returns the integer squared, cubed, and raised to the power of four. Test the function with different inputs.'''
def operation(a):
    return a**2, a**3, a**4

x = operation(2)
print(x)

y = operation(3)
print(y)

z = operation(4)
print(z)

'''Assignment 8: Recursive Function
Define a recursive function that calculates the factorial of a given number. Test the function with different inputs.'''
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)

x = factorial(5)
print(x)

y = factorial(4)
print(y)

'''Assignment 9: Lambda Function
Define a lambda function that takes two integers as input and returns their sum. Test the lambda function with different inputs.'''
add = lambda x, y: x + y

a = add(10, 20)
b = add(5, 15)
c = add(100, 200)

print(a)
print(b)
print(c)

'''Assignment 10: Map Function
Use the map function to apply a lambda function that squares each number in a list of integers. Test with different lists.'''
number1 = [2,3,4,5,6]
number2 = [7,8,9,10]
result1 = list(map(lambda x : x ** 2,number1))
result2 = list(map(lambda x : x** 2,number2))
print(result1)
print(result2)

'''Assignment 11: Filter Function
Use the filter function to filter out all odd numbers from a list of integers. Test with different lists.'''
number1 = [1,2,3,4,5,6]
number2 = [10,11,12,13,14,15]
result1 = list(filter(lambda x : x%2 != 0,number1))
result2 = list(filter(lambda x : x%2 != 0,number2))
print(result1)
print(result2)

'''Assignment 12: Function Decorator
Define a decorator function that prints 'Executing function...' before executing a function and 'Function executed.' after executing it. Apply this decorator to a function that takes a list of integers and returns their sum. Test the decorated function with different lists.'''
def decorator(func):
    def wrapper(numbers):
        print("Executing function...")
        result = func(numbers)
        print("Function executed.")
        return result
    return wrapper

@decorator
def sum_list(numbers):
    return sum(numbers)

print(sum_list([1, 2, 3, 4, 5]))
print(sum_list([10, 20, 30]))
print(sum_list([5, 10, 15, 20]))

'''Assignment 13: Function with *args and **kwargs
Define a function that takes variable-length arguments and keyword arguments and prints them. Test the function with different inputs.'''
def display(*args, **kwargs):
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)

display(10, 20, 30, name="Manikanth", age=21)

display(1, 2, 3, 4, city="Hyderabad", course="Python")

display("Python", "Data Science",topic = "Nlp")

'''Assignment 14: Higher-Order Function
Define a higher-order function that takes a function and a list of integers as arguments, and applies the function to each integer in the list. Test with different functions and lists.'''
def higher_order(func, numbers):
    result = []
    for i in numbers:
        result.append(func(i))
    return result

def square(x):
    return x ** 2

def cube(x):
    return x ** 3

print(higher_order(square, [1, 2, 3, 4, 5]))
print(higher_order(cube, [2, 3, 4]))
print(higher_order(lambda x: x + 10, [1, 2, 3]))

'''Assignment 15: Function Documentation
Define a function with a docstring that explains what the function does, its parameters, and its return value. Print the function's docstring.'''
def add(a, b):
    """
    This function adds two numbers.

    Parameters:
        a: First number
        b: Second number

    Returns:
        Sum of two numbers
    """
    return a + b

print(add.__doc__)


#LIST


'''Assignment 1: Creating and Accessing Lists
Create a list of the first 20 positive integers. Print the list.'''
positive_integers = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
print(positive_integers)

'''Assignment 2: Accessing List Elements
Print the first, middle, and last elements of the list created in Assignment 1.'''
positive_integers = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
print("First:",positive_integers[0])
print("Middle:",positive_integers[9:11])
print("Last:",positive_integers[-1])

'''Assignment 3: List Slicing
Print the first five elements, the last five elements, and the elements from index 5 to 15 of the list created in Assignment 1.'''
positive_integers = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
print("First five:",positive_integers[0:5])
print("Last five:",positive_integers[-5:])
print("From 5 to 15:",positive_integers[5:15])

'''Assignment 4: List Comprehensions
Create a new list containing the squares of the first 10 positive integers using a list comprehension. Print the new list.'''
numbers = [1,2,3,4,5,6,7,8,9,10]
result = [
    number ** 2
    for number in numbers
]
print("Squares:",result)

'''Assignment 5: Filtering Lists
Create a new list containing only the even numbers from the list created in Assignment 1 using a list comprehension. Print the new list.'''
positive_numbers = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
even_numbers = [
    number 
    for number in positive_numbers
    if number %2 == 0
]
print("Even numbers:",even_numbers)

'''Assignment 6: List Methods
Create a list of random numbers and sort it in ascending and descending order. Remove the duplicates from the list and print the modified list.'''
numbers = [2,4,52,10,50,19,27,3,4,11,29,52,19]
numbers.sort()
print("Ascending order:",numbers)
numbers.sort(reverse = True)
print("Descending order:",numbers)
numbers = list(set(numbers))
print("No Duplicates:",numbers)

'''Assignment 7: Nested Lists
Create a nested list representing a 3x3 matrix and print the matrix. Access and print the element at the second row and third column.'''
matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
for row in matrix:
    print(row)
print("Element at second row third column:",matrix[1][2])

'''Assignment 8: List of Dictionaries
Create a list of dictionaries where each dictionary represents a student with keys 'name' and 'score'. Sort the list of dictionaries by the 'score' in descending order and print the sorted list.'''
students = [
    {"name" : "Sai", "score" : 84},
    {"name" : "Mani", "score" : 95},
    {"name" : "Yash", "score" : 78}
]
students.sort(key = lambda x:x ["score"], reverse = True)
print("Sorted students:",students)

'''Assignment 9: Matrix Transposition
Write a function that takes a 3x3 matrix (nested list) as input and returns its transpose. Print the original and transposed matrices.'''
def transpose(matrix):
    result = []
    for i in range(3):
        row = []
        for j in range(3):
            row.append(matrix[j][i])
        result.append(row)
    return result

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

transposed = transpose(matrix)

print("Original Matrix:")
for row in matrix:
    print(row)

print("Transposed Matrix:")
for row in transposed:
    print(row)

'''Assignment 10: Flattening a Nested List
Write a function that takes a nested list and flattens it into a single list. Print the original and flattened lists.'''
def flatten(nested_list):
    result = []
    for row in nested_list:
        for num in row:
            result.append(num)
    return result

nested_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

print("Original List:", nested_list)
print("Flattened List:", flatten(nested_list))

'''Assignment 11: List Manipulation
Create a list of the first 10 positive integers. Remove the elements at indices 2, 4, and 6, and insert the element '99' at index 5. Print the modified list.'''
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

numbers.pop(2)
numbers.pop(3)
numbers.pop(4)

numbers.insert(5, 99)

print(numbers)

'''Assignment 12: List Zipping
Create two lists of the same length. Use the zip function to combine these lists into a list of tuples and print the result.'''
names = ["Mani", "Sai", "Yash"]
scores = [95, 85, 78]

result = list(zip(names, scores))

print(result)

'''Assignment 13: List Reversal
Write a function that takes a list and returns a new list with the elements in reverse order. Print the original and reversed lists.'''
def reverse_list(numbers):
    return numbers[::-1]

numbers = [1, 2, 3, 4, 5]

print("Original List:", numbers)
print("Reversed List:", reverse_list(numbers))

'''Assignment 14: List Rotation
Write a function that rotates a list by n positions. Print the original and rotated lists.'''
def rotate_list(numbers, n):
    return numbers[-n:] + numbers[:-n]

numbers = [1, 2, 3, 4, 5]
n = 2

print("Original List:", numbers)
print("Rotated List:", rotate_list(numbers, n))

'''Assignment 15: List Intersection
Write a function that takes two lists and returns a new list containing only the elements that are present in both lists. Print the intersected list.'''
def intersection(list1, list2):
    result = []
    for num in list1:
        if num in list2 and num not in result:
            result.append(num)
    return result

list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

print(intersection(list1, list2))



#SETS


'''Assignment 1: Creating and Accessing Sets
Create a set with the first 10 positive integers. Print the set.'''
positive_integers = {1,2,3,4,5,6,7,8,9,10}
print(positive_integers)

'''Assignment 2: Adding and Removing Elements
Add the number 11 to the set created in Assignment 1. Then remove the number 1 from the set. Print the modified set.'''
positive_integers = {1,2,3,4,5,6,7,8,9,10,11}
positive_integers.remove(1)
print(positive_integers)

'''Assignment 3: Set Operations
Create two sets: one with the first 5 positive integers and another with the first 5 even integers. Perform and print the results of union, intersection, difference, and symmetric difference operations on these sets.'''
positive_integers = {1,2,3,4,5}
even_numbers = {2,4,6,8,10}
print("Union:",positive_integers | even_numbers)
print("Differnce:",positive_integers - even_numbers)
print("Intersection:",positive_integers & even_numbers)
print("Symmetric diiference:",positive_integers ^ even_numbers)

'''Assignment 4: Set Comprehensions
Create a new set containing the squares of the first 10 positive integers using a set comprehension. Print the new set.'''
positive_integers = {1,2,3,4,5,6,7,8,9,10}
new_set = {
    x*x
    for x in positive_integers
}
print(new_set)

'''Assignment 5: Filtering Sets
Create a new set containing only the even numbers from the set created in Assignment 1 using a set comprehension. Print the new set.'''
positive_integers = {1,2,3,4,5,6,7,8,9,10}
new_set = {
    x
    for x in positive_integers
    if x%2 == 0
}
print(new_set)

'''Assignment 6: Set Methods
Create a set with duplicate elements and remove the duplicates using set methods. Print the modified set.'''
numbers = [1, 2, 2, 3, 3, 4, 5, 5]
modified_set = set(numbers)
print(modified_set)

'''Assignment 7: Subsets and Supersets
Create two sets: one with the first 5 positive integers and another with the first 3 positive integers. Check if the second set is a subset of the first set and if the first set is a superset of the second set. Print the results.'''
set1 = {1,2,3,4,5,6}
set2 = {1,3,5}
print("Is set2 a subset of set1:",set2.issubset(set1))
print("Is set1 a superset of set2:",set1.issuperset(set2))

'''Assignment 8: Frozenset
Create a frozenset with the first 5 positive integers. Print the frozenset.'''
num = frozenset({1,2,3,4,5})
print(num)

'''Assignment 9: Set and List Conversion
Create a set with the first 5 positive integers. Convert it to a list, append the number 6, and convert it back to a set. Print the resulting set.'''
positive_integers = {1,2,3,4,5}
a = list(positive_integers)
a.append(6)
b = set(a)
print(b)

'''Assignment 10: Set and Dictionary
Create a dictionary with set keys and integer values. Print the dictionary.'''
a = {
    frozenset({1,2}): 10,
    frozenset({3,4}): 20,
    frozenset({5,6}): 30,
}
print(a)

'''Assignment 11: Iterating Over Sets
Create a set and iterate over the elements, printing each element.'''
numbers = {1,2,3,4,5}
for number in numbers:
    print(number)

'''Assignment 12: Removing Elements from Sets
Create a set and remove elements from it until it is empty. Print the set after each removal.'''
num = {1,2,3,4,5}
num.remove(1)
print(num)
num.remove(2)
print(num)
num.remove(3)
print(num)
num.remove(4)
print(num)
num.remove(5)
print(num)

'''Assignment 13: Set Symmetric Difference Update
Create two sets and update the first set with the symmetric difference of the two sets. Print the modified first set.'''
set1 = {1,2,3,4,5}
set2 = {6,7,8,9,10}
set1.symmetric_difference_update(set2)
print(set1)

'''Assignment 14: Set Membership Testing
Create a set and test if certain elements are present in the set. Print the results.'''
num = {1,2,3,4,5,6,7,8,9,10}
print(1 in num)
print(5 in num)
print(11 in num)

'''Assignment 15: Set of Tuples
Create a set containing tuples, where each tuple contains two elements. Print the set.'''
a = {(1,2,), (3,4,), (5,6)}
print(a)


#TUPLE



'''Assignment 1: Creating and Accessing Tuples
Create a tuple with the first 10 positive integers. Print the tuple.'''
positive_integers = (1,2,3,4,5,6,7,8,9,10)
print(positive_integers)

'''Assignment 2: Accessing Tuple Elements
Print the first, middle, and last elements of the tuple created in Assignment 1.'''
positive_integers = (1,2,3,4,5,6,7,8,9,10)
print(positive_integers[0])
print(positive_integers[4:6])
print(positive_integers[-1])

'''Assignment 3: Tuple Slicing
Print the first three elements, the last three elements, and the elements from index 2 to 5 of the tuple created in Assignment 1.'''
positive_integers = (1,2,3,4,5,6,7,8,9,10)
print(positive_integers[0:3])
print(positive_integers[-3:])
print(positive_integers[2:5])

'''Assignment 4: Nested Tuples
Create a nested tuple representing a 3x3 matrix and print the matrix. Access and print the element at the second row and third column.'''
matrix = (
    (1,2,3),
    (4,5,6),
    (7,8,9)
)
print(matrix[1][2])

'''Assignment 5: Tuple Concatenation
Concatenate two tuples: (1, 2, 3) and (4, 5, 6). Print the resulting tuple.'''
a = (1,2,3)
b = (4,5,6)
print(a + b)

'''Assignment 6: Tuple Methods
Create a tuple with duplicate elements and count the occurrences of an element. Find the index of the first occurrence of an element in the tuple.'''
num = (1,2,3,2,4,5,2,6)
print("Count of 2:",num.count(2))
print("Index of first occurance of 2:",num.index(2))

'''Assignment 7: Unpacking Tuples
Create a tuple with 5 elements and unpack it into 5 variables. Print the variables.'''
num = (10,20,30,40,50)
a,b,c,d,e = num
print(a)
print(b)
print(c)
print(d)
print(e)

'''Assignment 8: Tuple Conversion
Convert a list of the first 5 positive integers to a tuple. Print the tuple.'''
a = [1,2,3,4,5]
b = tuple(a)
print(b)

'''Assignment 9: Tuple of Tuples
Create a tuple containing 3 tuples, each with 3 elements. Print the tuple of tuples.'''
a = ((1,2,3), (4,5,6), (7,8,9))
print(a)

'''Assignment 10: Tuple and List
Create a tuple with the first 5 positive integers. Convert it to a list, append the number 6, and convert it back to a tuple. Print the resulting tuple.'''
num = (1,2,3,4,5)
a = list(num)
a.append(6)
b = tuple(a)
print(b)

'''Assignment 11: Tuple and String
Create a tuple with the characters of a string. Join the tuple elements into a single string. Print the string.'''
a = "Python"
b = tuple(a)
print(b)
c = "".join(b)
print(c)

'''Assignment 12: Tuple and Dictionary
Create a dictionary with tuple keys and integer values. Print the dictionary.'''
a = {
    (1,2): 10,
    (3,4): 20,
    (5,6): 30
}
print(a)

'''Assignment 13: Nested Tuple Iteration
Create a nested tuple and iterate over the elements, printing each element.'''
numbers = ((10,20), (30,40), (50,60))
for number in numbers:
    for n in number:
        print(n)

'''Assignment 14: Tuple and Set
Create a tuple with duplicate elements. Convert it to a set to remove duplicates and print the resulting set.'''
num = (1,2,2,3,4,5,4,6,6)
a = set(num)
print(a)

'''Assignment 15: Tuple Functions
Write functions that take a tuple and return the minimum, maximum, and sum of the elements. Print the results for a sample tuple.'''
def operations(num):
    return min(num), max(num), sum(num) 
a, b, c = operations((1,2,3,4,5))
print(a)
print(b)
print(c)
