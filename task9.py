#Part 1: File Handling

#1. Create a file named college.txt and write your college name, department and year of study into it.
file = open("college.txt","w")
file.write("College name: St.Mary's engineering college")
file.write("\nDepartment: CSE")
file.write("\nYear: 2022")
file.close()
file = open("college.txt","r")
content = file.read()
print(content)
file.close()

#2. Write a program to read a file and display its content in lowercase.
file = open("text.txt","w")
file.write("I LOVE HYDERABAD")
file = open("text.txt","r")
content = file.read().lower()
print(content)
file.close()

#3. Create a file containing 10 city names and display the names one by one.
file = open("text","w")
file.write("Hyderabad \nNew Delhi \nMumbai \nKolkata \nPune \nBangalore \nChennai \nLucknow \nKochi \nJaipur ")
file = open("text","r")
content = file.read()
print(content)
file.close()

#4. Write a program to count the number of lines in a given text file.
file = open("text", "w")
file.write("""Python is easy.
Python is powerful.
Python is interesting.""")
file = open("text","r")
count = 0
for line in file:
    count += 1
print("Number of lines:", count)
file.close()

#5. Create a file containing five numbers and calculate their sum by reading the file.
file = open("numbers.txt", "w")
file.write("10\n20\n30\n40\n50")
file.close()
file = open("numbers.txt", "r")
total = 0
for line in file:
    num = int(line)
    total += num
print("Sum of five numbers:", total)
file.close()

#6. Write a program to read a file and display only the words that start with the letter 'A'.
file = open("text","w")
file.write("Apple Banana Mango Ant Lion Aeroplane")
file.close()
file = open("text","r")
for line in file:
    words = line.split()
    for word in words:
        if word.startswith("A"):
            print(word)
file.close()

#7. Create a file named shopping.txt and store five shopping items. Add three more items without deleting the existing content.
file = open("shopping.txt","w")
file.write("Mobile \nLaptop \nShirt \nJeans \nEarbuds ")
file.close()
file = open("shopping.txt","a")
file.write("\nRice \nEggs \nFruits")
file = open("shopping.txt","r")
content = file.read()
print(content)
file.close()

#8. Write a program to find the smallest number from numbers stored in a text file.
file = open("text.txt", "w")
file.write("2\n4\n6\n8\n10")
file.close()
file = open("text.txt", "r")
numbers = []
for line in file:
    num = int(line)
    numbers.append(num)
smallest = min(numbers)
print("Smallest number:", smallest)
file.close()

#9. Read a text file and count the number of uppercase and lowercase letters.
file = open("text","w")
file.write("Hello Good Morning")
file.close()
file = open("text","r")
upper = 0
lower = 0
for line in file:
    for char in line:
        if char.isupper():
            upper += 1
        elif char.islower():
            lower += 1
print(upper)
print(lower)
file.close()

#10. Write a program to search for a student's name in a file and display its line number.
file = open("students.txt", "w")
file.write("Mani\nRahul\nArun")
file.close()
file = open("students.txt", "r")
search = input("Enter student name: ")
found = False
line_no = 0
for line in file:
    line_no += 1
    if line.strip() == search:
        print(search, "found at line number:", line_no)
        found = True
if found == False:
    print("Student not found")
file.close()
#11. Create two files containing different names. Combine their contents into a third file.
file1 = open("names1.txt", "w")
file1.write("Raju\nAnita\n")
file1.close()
file2 = open("names2.txt", "w")
file2.write("Meena\nArun\n")
file2.close()
file3 = open("combined.txt", "w")
for filename in ["names1.txt", "names2.txt"]:
    file = open(filename, "r")
    file3.write(file.read())
    file.close()
file3.close()
print("Files combined successfully")
#12. Write a program to copy only even numbers from one file into another file.
file = open("numbers.txt", "w")
file.write("10\n15\n20\n25\n30\n35")
file.close()
source = open("numbers.txt", "r")
destination = open("even.txt", "w")
for line in source:
    number = int(line.strip())
    if number % 2 == 0:
        destination.write(str(number) + "\n")
source.close()
destination.close()
print("Even numbers copied successfully")
#13. Read a file containing student names and marks. Display the names of students who scored more than 60.
file = open("results.txt", "w")
file.write("Raju 75\n")
file.write("Anita 55\n")
file.write("Meena 85\n")
file.write("Arun 45\n")
file.close()
file = open("results.txt", "r")
for line in file:
    name, marks = line.split()
    if int(marks) > 60:
        print(name)
file.close()

#14. Write a program to replace a specific word in a file with a new word and save the updated content.
file = open("text.txt", "w")
file.write("Python is easy. Python is powerful.")
file.close()
file = open("text.txt", "r")
content = file.read()
file.close()
content = content.replace("Python", "Java")
file = open("text.txt", "w")
file.write(content)
file.close()
print("Word replaced successfully")
print(content)

#15. Read a text file and display the words in alphabetical order.
file = open("words.txt", "w")
file.write("mango apple banana orange")
file.close()
file = open("words.txt", "r")
words = file.read().split()
words.sort()
for word in words:
    print(word)
file.close()

#Part 2: Exception Handling 

#16. Write a program to accept two numbers and handle division by zero.
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    result = num1 / num2
    print("Result:", result)
except ZeroDivisionError:
    print("Cannot divide by zero")

#17. Accept a user's age and handle invalid input using ValueError.
try:
    age = int(input("Enter your age: "))
    print("Your age is:", age)
except ValueError:
    print("Please enter a valid number")

#18. Write a program to access the 10th element of a list containing only five elements. Handle the exception.
numbers = [10, 20, 30, 40, 50]
try:
    print(numbers[9])
except IndexError:
    print("Index is out of range")

#19. Create a program that accepts a number and calculates its square. Handle invalid input.
try:
    num = int(input("Enter a number: "))
    square = num ** 2
    print("Square:", square)
except ValueError:
    print("Invalid input. Enter an integer.")

#20. Write a program to access a dictionary key that does not exist and handle KeyError.
student = {
    "name": "Raju",
    "age": 24,
    "marks": 85
}
try:
    print(student["section"])
except KeyError:
    print("Key does not exist")

#21. Create a calculator that handles invalid numeric input and division by zero.
try:
    num1 = float(input("Enter first number: "))
    operator = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))
    if operator == "+":
        print("Result:", num1 + num2)
    elif operator == "-":
        print("Result:", num1 - num2)
    elif operator == "*":
        print("Result:", num1 * num2)
    elif operator == "/":
        print("Result:", num1 / num2)
    else:
        print("Invalid operator")
except ValueError:
    print("Please enter valid numbers")
except ZeroDivisionError:
    print("Cannot divide by zero")

#22. Write a program to convert five user-entered values into integers. Handle invalid values without stopping the remaining conversions.
for i in range(5):
    try:
        value = input("Enter a value: ")
        number = int(value)
        print("Converted value:", number)
    except ValueError:
        print("Invalid value. Moving to next input.")

#23. Create a program that accepts a username and raises a ValueError if it contains numbers.
try:
    username = input("Enter username: ")
    if any(char.isdigit() for char in username):
        raise ValueError("Username should not contain numbers")
    print("Valid username")
except ValueError as e:
    print(e)

#24. Write a program using try, except, else, and finally to perform an arithmetic operation.
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    result = num1 + num2
except ValueError:
    print("Invalid input")
else:
    print("Addition:", result)
finally:
    print("Program completed")

#25. Create a custom exception called InvalidAgeError. Raise it when the entered age is less than 18.
class InvalidAgeError(Exception):
    pass
try:
    age = int(input("Enter your age: "))
    if age < 18:
        raise InvalidAgeError("Age must be 18 or above")
    print("Eligible")
except ValueError:
    print("Enter a valid age")
except InvalidAgeError as e:
    print(e)

#26. Write a program that accepts a list of numbers and handles TypeError when an invalid data type is encountered.
numbers = [10, 20, "Hello", 40]
try:
    total = sum(numbers)
    print("Sum:", total)
except TypeError:
    print("Invalid data type found in the list")

#27. Create a custom exception called InsufficientBalanceError and use it in a simple money withdrawal program.
class InsufficientBalanceError(Exception):
    pass

balance = 5000

try:
    amount = int(input("Enter withdrawal amount: "))

    if amount <= 0:
        raise ValueError("Enter a positive amount")

    if amount > balance:
        raise InsufficientBalanceError("Insufficient balance")

    balance = balance - amount

    print("Withdrawal successful")
    print("Remaining balance:", balance)

except ValueError as e:
    print(e)

except InsufficientBalanceError as e:
    print(e)

#Part 3: Combined Practical Tasks 


#28. Student Attendance Recorder
with open("attendance.txt", "a") as file:
    n = int(input("Enter number of students: "))
    for i in range(n):
        name = input("Enter student name: ")
        status = input("Enter Present or Absent: ").strip().title()
        if status not in ["Present", "Absent"]:
            print("Invalid attendance status")
            continue
        file.write(name + " - " + status + "\n")
print("\nAttendance Records:")
with open("attendance.txt", "r") as file:
    print(file.read())

#Accept student names and attendance status (Present/Absent). Store the details in a file and display all attendance records.

#29. Daily Task Manager
#Allow users to enter their daily tasks and save them in a file. Provide an option to view all previously saved tasks.
while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        task = input("Enter your task: ")
        with open("tasks.txt", "a") as file:
            file.write(task + "\n")
        print("Task saved successfully")
    elif choice == "2":
        try:
            with open("tasks.txt", "r") as file:
                print("\nYour Tasks:")
                print(file.read())
        except FileNotFoundError:
            print("No tasks found")
    elif choice == "3":
        print("Exiting Task Manager")
        break
    else:
        print("Invalid choice")

#30. Number Analyzer
#Accept numbers from a user and save them in a file. Read the file and display the largest, smallest and average values. Handle invalid inputs.
numbers = []

n = int(input("How many numbers? "))

for i in range(n):

    try:
        num = float(input("Enter number: "))
        numbers.append(num)

    except ValueError:
        print("Invalid number. Skipping input.")

if len(numbers) > 0:

    with open("numbers.txt", "w") as file:
        for num in numbers:
            file.write(str(num) + "\n")

    with open("numbers.txt", "r") as file:
        saved_numbers = [float(line.strip()) for line in file]

    print("Largest:", max(saved_numbers))
    print("Smallest:", min(saved_numbers))
    print("Average:", sum(saved_numbers) / len(saved_numbers))

else:
    print("No valid numbers entered")

#31. Simple Banking Application

#Store account holder details and balance in a file. Allow users to deposit and withdraw money. Handle invalid amounts and insufficient balance.
import os

filename = "bank.txt"

if not os.path.exists(filename):

    name = input("Enter account holder name: ")

    with open(filename, "w") as file:
        file.write(name + "\n")
        file.write("5000")

while True:

    print("\n1. View Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Enter choice: ")

    with open(filename, "r") as file:
        name = file.readline().strip()
        balance = float(file.readline())

    if choice == "1":

        print("Account Holder:", name)
        print("Balance:", balance)

    elif choice == "2":

        try:
            amount = float(input("Enter deposit amount: "))

            if amount <= 0:
                raise ValueError("Amount must be positive")

            balance += amount

            print("Deposit successful")

        except ValueError as e:
            print("Invalid amount:", e)
            continue

    elif choice == "3":

        try:
            amount = float(input("Enter withdrawal amount: "))

            if amount <= 0:
                raise ValueError("Amount must be positive")

            if amount > balance:
                print("Insufficient balance")
                continue

            balance -= amount

            print("Withdrawal successful")

        except ValueError as e:
            print("Invalid amount:", e)
            continue

    elif choice == "4":
        print("Thank you for banking")
        break

    else:
        print("Invalid choice")
        continue

    with open(filename, "w") as file:
        file.write(name + "\n")
        file.write(str(balance))

#32. Movie Collection Manager

#Store movie names and release years in a file. Allow users to add movies, view all movies and search for a particular movie.
while True:

    print("\n1. Add Movie")
    print("2. View Movies")
    print("3. Search Movie")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        name = input("Enter movie name: ")

        try:
            year = int(input("Enter release year: "))

            with open("movies.txt", "a") as file:
                file.write(name + "," + str(year) + "\n")

            print("Movie added successfully")

        except ValueError:
            print("Enter a valid year")

    elif choice == "2":

        try:
            with open("movies.txt", "r") as file:
                print("\nMovie Collection:")
                print(file.read())

        except FileNotFoundError:
            print("No movies found")

    elif choice == "3":

        search = input("Enter movie name to search: ").lower()

        found = False

        try:
            with open("movies.txt", "r") as file:

                for line in file:
                    name, year = line.strip().split(",")

                    if name.lower() == search:
                        print("Movie:", name)
                        print("Release year:", year)
                        found = True

            if not found:
                print("Movie not found")

        except FileNotFoundError:
            print("Movie collection does not exist")

    elif choice == "4":
        break

    else:
        print("Invalid choice")

#33. Exam Result Management

#Accept student names and marks for three subjects. Calculate total and average marks and save the results in a file. Handle invalid marks.
try:
    name = input("Enter student name: ")

    marks = []

    for i in range(3):

        mark = float(input("Enter subject marks: "))

        if mark < 0 or mark > 100:
            raise ValueError("Marks must be between 0 and 100")

        marks.append(mark)

    total = sum(marks)

    average = total / 3

    with open("exam_results.txt", "a") as file:

        file.write(
            name + " Total: " + str(total) +
            " Average: " + str(round(average, 2)) + "\n"
        )

    print("Total marks:", total)
    print("Average marks:", round(average, 2))
    print("Results saved successfully")

except ValueError as e:
    print("Invalid input:", e)

#34. Password Storage Application

#Accept usernames and passwords from users and store them in a file. Validate password length and handle invalid entries using exception handling.
try:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if len(username) == 0:
        raise ValueError("Username cannot be empty")

    if len(password) < 8:
        raise ValueError("Password must contain at least 8 characters")

    with open("users.txt", "a") as file:

        file.write(username + "," + password + "\n")

    print("User registered successfully")

except ValueError as e:
    print("Error:", e)

#35. Simple Billing System
#Accept product names, quantities and prices. Calculate the final bill and save the bill details in a text file. Handle invalid quantities and prices.
total_bill = 0

try:
    n = int(input("Enter number of products: "))

    if n <= 0:
        raise ValueError("Enter at least one product")

    with open("bill.txt", "w") as file:

        file.write("----- SHOPPING BILL -----\n")

        for i in range(n):

            name = input("Enter product name: ")

            quantity = int(input("Enter quantity: "))

            price = float(input("Enter price: "))

            if quantity <= 0 or price < 0:
                raise ValueError("Invalid quantity or price")

            amount = quantity * price

            total_bill += amount

            file.write(
                name + " | " +
                str(quantity) + " | " +
                str(price) + " | " +
                str(amount) + "\n"
            )

        file.write("-------------------------\n")
        file.write("Total Bill: " + str(total_bill))

    print("Total Bill:", total_bill)
    print("Bill saved successfully")

except ValueError as e:
    print("Invalid input:", e)