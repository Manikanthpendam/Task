'''Display the Python type of each value: 25, 25.0, the text "25",
   and the Boolean value True.'''
print(25, type(25))
print(25.0, type(25.0))
print("25", type("25"))
print(True, type(True))

'''Create a complex number with real part 10 and imaginary part 5.
   Display its type, its real part, and its imaginary part.'''
a = 10 + 5j
print(a, type(a))
print("Real part:", a.real, type(a.real))
print("Imaginary part:", a.imag, type(a.imag))

'''Display the types of the Boolean value False and the text "False".'''
print(False, type(False))
print("False", type("False"))

'''Give a variable the number 10 and display its type. Give the same
   variable the text "Ten" and display its type again.'''
b = 10
print(b, type(b))
b = "Ten"
print(b, type(b))


'''Two students scored 75 and 60. Display whether the scores are equal.'''
s1 = 75
s2 = 60
print("are the scores equal?", s1 == s2)

'''Two files are 8 MB and 5 MB. Display whether their sizes are different.'''
file1 = 8
file2 = 5
print("Are the file sizes different?", file1 != file2)

'''Ravi is 20 and Anita is 22. Display whether Ravi is younger than Anita
   and whether Anita is older than Ravi.'''
ravi = 20
anita = 22
print("Is ravi younger than anita?",ravi < anita)
print("Is anita older than ravi?",anita > ravi)

'''A student scored 40 and the pass mark is 40. Display whether the
   score is greater than or equal to the pass mark.'''
score = 40
pass_mark = 40
print("Is the score greater than or equal to the pass mark?", score >= pass_mark)

'''A bag weighs 15 kg and the limit is 15 kg. Display whether the bag's
   weight is less than or equal to the limit.'''
bag_weigth = 15
limit = 15
print("IS bag weigth less than or equal to limit?",bag_weigth <= limit)

'''Store the names in a list and display them in the given order.'''
names = ["Raju","Ram","Krishna","Arun","John"]
print(names)

'''Display the third name using a positive index.'''
names = ["Raju","Ram","Krishna","Arun","John"]
print(names[2])

'''Display the second-last name using a negative index.'''
names = ["Raju","Ram","Krishna","Arun","John"]
print(names[-2])

'''Use one slice to display the first three names, then another
    slice to display the last two names.'''
names = ["Raju","Ram","Krishna","Arun","John"]
print(names[0:3])
print(names[3:5])

'''Display the total number of names. Then display the first name
    using indexing and a one-item list containing it using slicing.
    Show the type of both results.'''
names = ["Raju","Ram","Krishna","Arun","John"]
print("Total names",names,type(names))
print("First name ",names[0],type(names[0]))
print("first name ",names[0:1],type(names[0:1]))

'''From the word "Python", display the first character, the last
    character, and the number of characters.'''
word = "Python"
print("first character is",word[0])
print("last character is",word[-1])
print("number of characters is",len(word))

'''Take a slice of "Python" that gives "yth" and display it.'''
word = "Python"
print(word[1:4])

'''Store "Raju" and "Kumar" separately. Join them with one space
    and display the full name'''
a = "Raju"
b = "Kumar"
print(a+" "+b)

'''Start with "Raju Kumer". Use replace() to correct the surname to
    "Kumar". Save the result separately and display both strings'''
name = "Raju Kumer"
new_name =name.replace("Kumer","Kumar")
print(name)
print(new_name)


'''In the text "red red blue", replace every "red" with
    "green". Display the new text.'''
text = "red red blue"
new_text = text.replace("red","green")
print(new_text)

'''Create a list containing Raju and Ram. Add Arun at the end
    and display the list.'''
names = ["Raju","Ram"]
names.append("Arun")
print(names)

'''Create a list containing Raju, Ram, and Arun. Insert Anita
    immediately before Ram and display the list.'''
names = ["Raju","Ram","Arun"]
names.insert(1,"anita")
print(names)

'''Start with a list containing Raju and Ram. Add Anita and Arun
    as separate items using one call to extend(). Display the list.'''
names = ["Raju","Ram"]
names.extend(["Anita","Arun"])
print(names)

'''Create a list containing Ram, Anita, Ram, and Arun. Find the
    index of the first Ram and count how many times Ram appears.'''
names = ["Ram","Anita","Ram","Arun"]
print("Index of first Ram",names.index("Ram"))
print("Count of Ram",names.count("Ram"))

'''Store 70, 85, 90, and 75 in a list. Display the second mark,
    a slice containing the first two marks, and the list's length.'''
marks = [70,85,90,75]
print(marks[1])
print(marks[0:2])
print(len(marks))

'''Create a list containing Raju, Ram, and Anita. Replace Ram
    with Ramesh using its position. Display the list and its length.'''
names = ["Raju","Ram","Anita"]
names[1] = "Ramesh"
print(names,len(names))

'''Put 80, 65, 90, and 75 in a list. Sort the marks from lowest
    to highest and display the list.'''
marks = [80,65,90,75]
marks.sort()
print(marks)

'''Create a list containing 80, 65, and 90 in that order. Reverse
    its current order and display the list.'''
marks = [80,65,90]

marks.reverse()
print(marks)

'''Create a list containing Ram, Anita, Ram, and Arun. Remove the
    first Ram by value and display the remaining names.'''
names = ["Ram","Anita","Ram","Arun"]
names.remove("Ram")
print(names)

'''Create a list containing Raju, Ram, and Anita. Use pop() to
    remove the item at index 1. Display the removed item and the list.'''
names = ["Raju","Ram","Anita"]
names.pop(1)
print(names)

'''Create a list containing Raju, Ram, and Anita. Use pop() with
    no index. Display the removed item and the remaining list.'''
names = ["Raju","Ram","Anita"]
names.pop()
print(names)

'''Create a list containing Raju, Ram, Anita, and Arun. Use one
    del statement with a slice to delete the first two names.
    Display the remaining list.'''
names = ["Raju","Ram","Anita","Arun"]
del names[0:2]
print(names)

'''Create a list with three names. Empty it using clear(), then
    display the list and its length.'''
names = ["Raju","Ram","Anita"]
names.clear()
print(names,len(names))


'''Store 1920 and 1080 in a tuple. Display the type, the first
    value, the last value, and the length.'''
num = (1920,1080)
print(num,type(num))
print("first value",num[0])
print("last value",num[-1])
print("length",len(num))


'''Create a tuple containing 80, 90, 80, and 75. Use a slice to
    display the last two scores as a tuple.'''
num = (80,90,80,75)
print(num[2:4])


'''Use a tuple containing 80, 90, 80, and 75. Count how often
    80 appears and find the index of its first occurrence.'''
num = (80,90,80,75)
print(num.count(80))
print(num.index(80))


'''Create a tuple containing only the score 80. Display the
    tuple and its type.'''
num = (80)
print(num,type(num))


'''Start with a tuple containing 70, 85, and 90. Create a new
    tuple with the first score corrected to 75 and the other
    scores in the same order. Display both tuples.'''
num = (70,85,90)
new_num = (75,) + num[1:3]
print(num)
print(new_num)

'''Create a tuple containing 80, 65, 90, and 75. Sort the scores'''