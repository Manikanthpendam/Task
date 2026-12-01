'''1. Store Raju's name, age 24, and marks 85 in a dictionary. Display
   his marks using the key "marks".'''
a = {"name": "Raju", "age": 24, "marks": 85}
print(a["marks"])

'''2. Create a dictionary with Anita's name and marks 90. Use get()
   to read her section. Display "Section not assigned" if the key
   is missing.'''
b = {"name": "Anita", "marks": 90}
print(b.get("section", "Section not assigned"))

'''3. Create a dictionary with Meena's name, age 21, and marks 88.
   Display the keys, values, and key–value pairs separately using
   keys(), values(), and items().'''
c = {"name": "Meena", "age": 21, "marks": 88}
print(c.keys())
print(c.values())
print(c.items())

'''4. Create a dictionary with Arun's name and marks 78. Add a city
   field with the value "Hyderabad" using key assignment. Display
   the dictionary.'''
d = {"name": "Arun", "marks": 78}
d["city"] = "Hyderabad"
print(d)

'''5. Create a dictionary with Raju's name. Use setdefault() to add
   section A. Call it again for the same key with default section B.
   Display the dictionary after each call.'''
a = {"name": "Raju"}
a.setdefault("Section", "A")
print(a)
a.setdefault("Section", "B")
print(a)

'''6. Create a dictionary with Anita's name and marks 82. Change her
   marks to 92 using key assignment. Display the record before
   and after the correction.'''
a = {"name": "Anita", "marks": 82}
print("Before",a)
a["marks"] = 92
print("After",a)

'''7. Create a dictionary with Meena's name and marks 88. Use one call
   to update() to change her marks to 95 and add section B. Display
   the result.'''
a = {"name": "Meena", "marks": 88}
a.update({"marks": 95,"section": "B"})
print(a)

'''8. Delete the section entry using del. Display the remaining record.'''
a = {"name": "Raju", "marks": 85, "section": "A", "city": "Hyderabad"}
del a["section"]
print(a)

'''9. Remove the marks entry using pop(). Display the returned value
   and the remaining record.'''
a = {"name": "Raju", "marks": 85, "section": "A", "city": "Hyderabad"}
rem_val = a.pop("marks")
print("Removed value:", rem_val)
print("Remaining record:", a)

'''10. Use popitem() once. Display the returned pair and the remaining
    record.'''
a = {"name": "Raju", "marks": 85, "section": "A", "city": "Hyderabad"}
rem_pair = a.popitem()
print("Removed pair:", rem_pair)
print("Remaining record:", a)

'''11. Empty the dictionary using clear(). Display the dictionary
    and its length.'''
a = {"name": "Raju", "marks": 85, "section": "A", "city": "Hyderabad"}
a.clear()
print("Dictionary after clear:", a)
print("Length of dictionary:", len(a))

'''12. Store Raju, Anita, Raju, Arun, and Anita in a list. Convert it
    to a set. Display the number of registrations in the list and
    the number of unique names in the set.'''
names = ["Raju", "Anita", "Raju", "Arun", "Anita"]
unique_names = set(names)
print("Number of registrations in the list:", len(names))
print("Number of unique names in the set:", len(unique_names))

'''13. Create an empty set. Use add() to add Kiran twice. Display how
    many values the set contains.'''
a = set()
a.add("Kiran")
a.add("Kiran")
print("Number of values in the set:", len(a))

'''14. Create a set with Raju, Anita, and Arun. Display whether Anita
    is present and whether Meena is present.'''
names = {"Raju", "Anita", "Arun"}
print("Anita is present:", "Anita" in names)
print("Meena is present:", "Meena" in names)

'''15. Start with a set containing Raju and Anita. Use update() to add
    Meena, John, and Raju in one call. Display the resulting set
    and its length.'''
names = {"Raju", "Anita"}
names.update({"Meena", "John", "Raju"})
print("Result:", names)
print("Length of the set:", len(names))

'''16. A set contains Raju, Anita, and Arun. Correct Arun to Varun.
    Display whether Arun and Varun are present after the correction.'''
names = {"Raju","Anita","Arun"}
names.remove("Arun")
names.add("Varun")
print("Arun is present:", "Arun" in names)
print("Varun is present:", "Varun" in names)

'''17. Create a set containing pen, pencil, and eraser. Use remove()
    to delete pencil. Display the remaining values.'''
a = {"Pen","Pencil","Eraser"}
a.remove("Pencil")
print("Remaining values:", a)

'''18. Create a set containing Delhi, Pune, and Kochi. Use discard()
    with Mumbai. Display the set's length before and after the call.'''
cities = {"Delhi", "Pune", "Kochi"}
print("Length before discard:", len(cities))
cities.discard("Mumbai")
print("Length after discard:", len(cities))

'''19. Create a set containing notes.txt, report.pdf, and photo.png.
    Use pop() to take out any one file name. Display the returned
    file name and the files still waiting.'''
a = {"notes.txt", "report.pdf", "photo.png"}
removed_file = a.pop()
print("Removed file:", removed_file)
print("Files still waiting:", a)

'''20. Create a set containing red, green, and blue. Use clear()
    and display the set's length.'''
colors = {"Red","Green","Blue"}
colors.clear()
print("length is:",len(colors))
