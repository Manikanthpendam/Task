'''1. Print the numbers from 1 to 20 using a for loop.'''
for i in range(1,21):
    print(i)

'''2. Print the numbers from 20 down to 1 using a for loop.'''
count = 20
for i in range(20):
    print(count)
    count -= 1

'''3. Print all even numbers between 1 and 50 using a for loop.'''
for i in range (1,50):
    if i%2 == 0:
        print(i)

'''4. Print all odd numbers between 1 and 30 using a for loop.'''
for i in range(1,30):
    if i %2 != 0:
            print(i)

'''5. Given a list of names, use a for loop to print each name on a separate line.
   Example list: ["Asha", "Ravi", "Meena", "Kiran"]'''
list = ["Asha","Ravi","Meena","Kiran"]
for i in list:
    print(i)

'''6. Print the numbers from 5 to 15 using range().'''
for i in range(5,15):
    print(i)

'''7. Print the multiples of 3 from 3 to 30 using range() with a step.'''
for i in range(3,30,3):
    print(i)

'''8. Ask the user for a number and print its multiplication table from 1 to 10.'''
num = int(input("Enter a number: "))
for i in range(1,11):
    print(num , "x", i,"=", num*i)

'''9. Find the sum of numbers from 1 to 100 using a for loop.'''
sum = 0
for i in range(1,101):
    sum += i

print("The sum of numbers from 1 to 100 is:", sum)

'''10. Count how many vowels are present in a word entered by the user.'''
text = input("Enter text:")
for i in text:
    if i in "aeiouAEIOU":
        count += 1
print("The number of vowels in the text is:", count)

'''11. Print the numbers from 1 to 10 using a while loop.'''
i = 1
while i <= 10:
    print(i)
    i += 1

'''12. Print a countdown from 10 to 1 using a while loop, then print "Time's up!".'''
i = 10
while i >= 1:
    print(i)
    i -= 1
print("Time's up!")

'''13. Ask the user to enter numbers repeatedly. Stop when the user enters 0.'''
num = int(input("Enter a number: "))
while num != 0:
    num = int(input("Enter a number: "))

'''14. Keep asking the user to enter a password until they enter "python123".
    Then display "Login successful!".'''
while True:
    password = input("Enter password: ")
    if password == "python123":
        print("Login successful!")
        break

'''15. Print numbers from 1 to 10, but stop the loop when the number reaches 7.
    Use break.'''
for i in range(1,10):
    if i == 7:
        break
    print(i)

'''16. Print numbers from 1 to 10, but skip 5.
    Use continue.'''
for i in range(1,11):
    if i == 5:
        continue
    print(i)

'''17. Write a for loop that uses pass as a placeholder, then print
    "Program completed" after the loop.'''
for i in range(1,11):
    pass
print("Program completed")

'''18. Use nested loops to display 3 rows, with 4 numbers in each row.
    Display the row number and the number within that row.'''
for i in range(1,4):
    for j in range(1,5):
        print(f"Row {i}, Number {j}")

'''19. Use nested loops to print this pattern:
    *
    * *
    * * *'''
for i in range(1,4):
    for j in range(1,i+1):
        print("*", end=" ")
    print()

'''20. Use nested loops to print this pattern:
    1
    1 2
    1 2 3
    1 2 3 4'''
for i in range(1,5):
    for j in range(1,i+1):
        print(j, end=" ")
    print()