'''1. Write a function that takes a name and age, then displays a sentence about the person.'''
def display_info(name, age):
    print("Name:", name)
    print("Age:", age)
x = display_info("Manikanth", 22)
print(x)

'''2. Write a function that takes a number and returns its last digit.'''
def number(a):
    return a%10
x = number(229)
print(x)

'''3. Write a function that takes a number and returns the sum of its digits.'''
def sum_of_digits(a):
    return sum(int(digit) for digit in str(a))
x = sum_of_digits(1234)
print(x)

'''4. Write a function that takes a number and returns the number with its digits reversed.'''
def num(a):
    return int(str(a)[::-1])
x = num(1234)
print(x)

'''5. Write a function that checks whether a number is a palindrome.'''
def is_palindrome(a):
    return str(a) == str(a)[::-1]
x = is_palindrome(32323)
print(x)

'''6. Write a function that takes a string and returns it in reverse order.'''
def reverse(s):
    return s[::-1]
x = reverse("Manikanth")
print(x)

'''7. Write a function that counts the vowels in a string.'''
def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count
x = count_vowels("Welcome to India")
print(x)

'''8. Write a function that checks whether a string contains only digits.'''
def check_digits(text):
    if text.isdigit():
        return "Only digits"
    else:
        return "Contains no digits"

result = check_digits("123456")
print(result)

'''9. Write a function that takes a sentence and returns the number of words in it.'''
def count_words(sentence):
    words = sentence.split()
    return len(words)
x = count_words("I am from Hyderabad")
print(x)

'''10. Write a function that takes a list and returns its smallest value.'''
def smallest_value(list):
    return min(list)
x = smallest_value([5, 2, 8, 1, 9])
print(x)

'''11. Write a function that takes a list and returns the sum of its positive numbers.'''
def sum_positive_numbers(list):
    return sum(x for x in list if x > 0)
s = sum_positive_numbers([5, 2, 9, 4, 1])
print(s)

'''12. Write a function that counts how many times a given value appears in a list.'''
def count_occurrences(list, value):
    return list.count(value)
x = count_occurrences([1, 2, 3, 4, 2, 5, 2], 2)
print(x)

'''13. Write a function that returns a new list containing only the even numbers from a given list.'''
def filter_even_numbers(list):
    return [x for x in list if x % 2 == 0]
s = filter_even_numbers([1, 2, 3, 4, 5, 6])
print(s)

'''14. Write a function that takes a list of names and returns the longest name.'''
def longest_name(names):
    return max(names, key=len)
x = longest_name(["Manikanth", "Charan", "Abhishek"])
print(x)

'''15. Write a function that converts a temperature from Celsius to Fahrenheit.'''
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32
x = celsius_to_fahrenheit(40)
print(x)

'''16. Write a function that calculates the area of a circle using its radius.'''
def circle_area(radius):
    area = 3.14 * radius *radius
    return area
x = circle_area(3)
print(x)

'''17. Write a function that calculates the final price after applying a discount percentage.'''
def final_price(price,discount):
    discount_amount = (price * discount)/100
    final_price = price - discount_amount
    return final_price
x = final_price(2499,15)
print(x)

'''18. Write a function that takes a number and returns its multiplication table up to 10.'''
def multiplication():
    s = int(input("Enter number:"))
    for i in range(1,11):
        a = s*i
        print(s, "x", i, "=",a)
multiplication()

'''19. Write a function that checks whether a number is prime.'''
def number():
    s = int(input("Enter number:"))
    if s <= 1:
        print(s,"is not a prime number")
    else:
        for value in range(2,s):
            if s % value == 0:
                print(s,"is not a prime number")
                break
        else:
            print(s,"is a prime number")
number()

'''20. Create a library fine calculator using functions:
    - One function calculates the fine based on days late.
    - One function displays the fine details.
    - Call both functions for a sample book return.'''
def calculate_fine(days_late, fine_per_day):
    return days_late * fine_per_day

def display_fine(book_name, days_late, fine):
    print("Book Name:", book_name)
    print("Days Late:", days_late)
    print("Total Fine:", fine)

days = int(input("Enter days late: "))
amount = int(input("Enter fine per day: "))

result = calculate_fine(days, amount)

display_fine("Python", days, result)
