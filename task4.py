'''1. Display the type of each value: -12, 0, 12.0, and the text "-12".'''
a = -12
b = 0
c = 12.0
d = "-12"
print(a,type(a))
print(b,type(b))
print(c,type(c))
print(d,type(d))

'''2. A download took 4.75 seconds. Store the time as a number,
   then store "4.75 seconds" as text. Display the type of each.'''
number = 4.75
text = "4.75 seconds"
print(number,type(number))
print(text,type(text))

'''3. Create a complex number with real part 4 and imaginary part -3.
   Display the two parts separately.'''
number = 4-3j
print(number.real)
print(number.imag)


'''4. Store False in a variable and display its type. Assign the text
   "False" to the same variable and display its type again.'''
a = False
b= "False"
print(a,type(a))
print(b,type(b))

'''5. A shop has 8 notebooks in stock, and a customer wants 10.
   Display whether the stock is enough to fill the order.'''
books_in_stock = 8
customer_wants = 10
if books_in_stock >= customer_wants:
    print("Stock is enough to fill the order.")
else:
    print("Stock is not enough to fill the order.")


'''6. Two boxes each weigh 5 kg. Display whether their weights are
   equal and whether their weights are different.'''
box1_weight = 5
box2_weight = 5
print("Weights are equal:", box1_weight == box2_weight)
print("Weights are different:", box1_weight != box2_weight)


'''7. A file is 12 MB. The upload limit is 12 MB. Display whether the
   file size is within the limit, including the limit itself.'''
file_size = 12
upload_limit = 12
print("File size is within the limit:", file_size <= upload_limit)


'''8. Two tasks took 6 seconds and 9 seconds. Display whether the first
   task took less time and whether the second task took more time.'''
task1_time = 6
task2_time = 9
print("First task took less time:", task1_time < task2_time)
print("Second task took more time:", task2_time > task1_time)

'''9. Store the months May, January, March, and July in that order.
   Display the list and then display the item at index 2.'''
months = ["May", "January", "March", "July"]
print(months)
print(months[2])


'''10. Store 45, 60, 75, 90, and 100 in a list. Use a negative index
    to display the second-last value.'''
num = [45,60,75,90,100]
print(num[-2])

'''11. Store 12, 24, 36, 48, and 60 in a list. Use a slice to display
    the values from the second through the fourth item.'''
num = [12,24,36,48,60]
print(num[2:5])

'''12. Store five city names in a list. Display the number of items
    and a slice containing every city except the first one.'''
cities = ["Hyderabad","Delhi","Kolkata","Banglore","Chennai"]
print(len(cities))
print(cities[1:])

'''13. Use the file name "report.pdf". Display the part before the dot
    and the three letters after the dot using slices.'''
file_name = "report.pdf"
print(file_name[0:7])
print(file_name[7:])

'''14. Store "weekly" and "report" as separate strings. Join them with
    a hyphen between them and display the result.'''
a = "weekly"
b = "report"
result = a + "-" + b
print(result)

'''15. Use the text "The room is blue". Replace "blue" with "green".
    Save the result separately and display both strings.'''
text = "The room is blue"
new_text = text.replace("blue", "green")
print(text)
print(new_text)

'''16. Start with the text "cat dog cat". Replace every "cat" with
    "bird" and display the result.'''
text = "cat dog cat"
new_text = text.replace("cat", "bird")
print(new_text)

'''17. Use the text "internship". Display its second-last character
    and its total number of characters.'''
text = "internship"
print(text[-2])
print(len(text))


'''18. Create a list containing "notes.txt" and "report.pdf". Add
    "photo.png" at the end and display the resulting list.'''
text = ["notes.pdf","report.pdf"]
text.append("photo.png")
print(text)

'''19. A queue contains Neha, Kiran, and Asha, in that order.
    Insert Dev before Kiran and display the resulting queue.'''
names = ["Neha", "Kiran", "Asha"]
names.insert(1, "Dev")
print(names)

'''20. One list contains Monday and Tuesday. A second list contains
    Wednesday and Thursday. Add the days from the second list to
    the end of the first as separate items in one operation.'''
first_list = ["Monday", "Tuesday"]
second_list = ["Wednesday", "Thursday"]
first_list.extend(second_list)
print(first_list)

'''21. A list contains tea, coffee, tea, and juice. Find the first
    index of tea and count how many times tea appears.'''
list = ["tea", "coffee", "tea", "juice"]
first_index = list.index("tea")
count = list.count("tea")
print("First index of tea:", first_index)
print("Count of tea:", count)

'''22. A list contains the marks 72, 58, and 86. Correct 58 to 68 by
    its position and display the list.'''
marks = [72, 58, 86]
marks[1] = 68
print(marks)

'''23. Store 42, 17, 35, and 60 in a list. Sort it from lowest to
    highest and display it. Reverse that sorted list and display it.'''
numbers = [42, 17, 35, 60]
numbers.sort()
print(numbers)
numbers.reverse()
print(numbers)

'''24. A shopping list contains milk, bread, milk, and eggs. Remove
    only the first milk by value and display what remains.'''
list = ["milk", "bread", "milk", "eggs"]
list.remove("milk")
print(list)

'''25. Store Delhi, Pune, and Kochi in a list. Remove the first city
    and display both the removed city and the remaining list.'''
list = ["Delhi", "Pune", "Kochi"]
removed_city = list.pop(0)
print("Removed city:", removed_city)
print("Remaining list:", list)

'''26. Store red, blue, green, and yellow in a list. Delete the two
    middle colours using one del statement and display the list.'''
list = ["red", "blue", "green", "yellow"]
del list[1:3]
print(list)

'''27. Store three file names in a list. Use clear() to empty it,
    then display the empty list and its length.'''
list = ["file1.txt", "file2.txt", "file3.txt"]
list.clear()
print(list)
print(len(list))

'''28. Store the screen dimensions 1280 and 720 in a tuple. Display
    its type, the height using a negative index, and its length.'''
dimensions = (1280,720)
print(type(dimensions))
print("Height:", dimensions[-1])
print("Length:", len(dimensions))

'''29. Store 12, 15, 12, and 18 in a tuple. Display a slice containing
    the middle two values. Find the first index of 12 and count
    how many times it appears.'''
num = (12, 15, 12, 18)
print(num[1:3])
print("First index of 12:", num.index(12))
print("Count of 12:", num.count(12))

'''30. Create a one-item tuple containing "Monday". Display the tuple
    and its type.'''
item = ("Monday",)
print(item)
print(type(item))

'''31. Store the coordinates 5, 8, and 12 in a tuple. Make a new
    tuple with the middle value changed to 10. Keep the other
    entries in the same order and display both tuples.'''
num = (5, 8, 12)
new_num = (num[0], 10, num[2])
print("Original tuple:", num)
print("Modified tuple:", new_num)
