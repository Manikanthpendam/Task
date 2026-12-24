'''1. Movie Details
Create a Movie class with title, director, and release year. Create two movie objects and display their details.'''
class Movie:
    def __init__(self, title, director, year):
        self.title = title
        self.director = director
        self.year = year

    def display(self):
        print("Movie Title:", self.title)
        print("Director:", self.director)
        print("Release Year:", self.year)

m1 = Movie("RRR", "SS Rajamouli", 2022)
m2 = Movie("Pushpa", "Sukumar", 2021)
m1.display()

print()
m2.display()

#2. Laptop Information
#Create a Laptop class with brand, RAM, and storage. Add a method to display the specifications.
class Laptop:
    def __init__(self, brand, ram, storage):
        self.brand = brand
        self.ram = ram
        self.storage = storage

    def display(self):
        print("Brand:", self.brand)
        print("RAM:", self.ram)
        print("Storage:", self.storage)

l1 = Laptop("Dell", "8GB", "512GB")
l2 = Laptop("HP", "16GB", "1TB")

l1.display()
print()
l2.display()

#3. Restaurant Menu Item
#Create a MenuItem class with item name and price. Create multiple items and display their details.
class MenuItem:
    def __init__(self, itemname, price):
        self.itemname = itemname
        self.price = price
    def display(self):
        print("Item:",self.itemname)
        print("Price:",self.price)

r1 = MenuItem("Chicken biryani",300)
r2 = MenuItem("Roti",100)

r1.display()
print()
r2.display()

#4. Bookstore Inventory
#Create a BookItem class with title and quantity. Add a method to display the available stock.
class BookItem:
    def __init__(self, title, quantity):
        self.title = title
        self.quantity = quantity
    def display(self):
        print("Title:",self.title)
        print("Quantity:",self.quantity)

b1 = BookItem("Python",1)
b2 = BookItem("Science",2)

b1.display()
print()
b2.display()

#CONSTRUCTOR AND METHODS

#5. Electricity Bill
#Create an ElectricityBill class with customer name and units consumed. Use __init__() to initialize the values. Add a method to calculate the bill using a rate per unit.
class ElectricityBill:
    def __init__(self, customer_name, units_consumed):
        self.customer_name = customer_name
        self.units_consumed = units_consumed
    def calculate_bill(self):
        rate = 10
        bill = self.units_consumed * rate
        print("Customer name:",self.customer_name)
        print("Units consumed:",self.units_consumed)
        print("Total bill:",bill)

e1 = ElectricityBill("Mani",1000)
e2 = ElectricityBill("Ravi",500)

e1.calculate_bill()
print()
e2.calculate_bill()

#6. Travel Ticket
#Create a Ticket class with passenger name, destination, and fare. Add a method to display the ticket information.
class Ticket:
    def __init__(self, passenger_name, destination, fare):
        self.passenger_name = passenger_name
        self.destination = destination
        self.fare = fare

    def display(self):
        print("Passenger name:",self.passenger_name)
        print("Destination:",self.destination)
        print("Fare:",self.fare)

t1 = Ticket("Mani","Tirupati",800)
t2 = Ticket("Sai","Arunachalam",1000)

t1.display()
print()
t2.display()

#7. Exam Result
#Create an ExamResult class with student name and marks in three subjects. Add methods to calculate total marks and average marks.
class ExamResult:
    def __init__(self, student_name, s1, s2, s3):
        self.student_name = student_name
        self.s1 = s1
        self.s2 = s2
        self.s3 = s3
    def calculate_total(self):
        total = self.s1 + self.s2 + self.s3
        print("Student name:",self.student_name)
        print("Marks:",self.s1, self.s2, self.s3)
        print("Total marks:",total)
    def calculate_average(self):
        average = (self.s1 + self.s2 + self.s3)/3
        print("Average marks:",average)

e1 = ExamResult("Mani", 80, 65, 88)
e2 = ExamResult("Sai", 74, 69, 83)

e1.calculate_total()
e1.calculate_average()
print()
e2.calculate_total()
e2.calculate_average()

#8. Shopping Cart Item
#Create a CartItem class with product name, unit price, and quantity. Add a method to calculate the total cost.
class CartItem:
    def __init__(self, product_name, unit_price, quantity):
        self.product_name = product_name
        self.unit_price = unit_price
        self.quantity = quantity
    def total_cost(self):
        total_cost = self.unit_price * self.quantity
        print("Product name:",self.product_name)
        print("Price:",self.unit_price)
        print("Quantity:",self.quantity)
        print("Total cost:",total_cost)

c1 = CartItem("Mobile", 15000, 1)
c2 = CartItem("Apple", 30, 10)

c1.total_cost()
print()
c2.total_cost()


#ENCAPSULATION


#9. Digital Wallet
#Create a DigitalWallet class with a private balance. Add methods to add money, spend money, and display the balance. Reject invalid amounts and spending beyond the available balance.
class DigitalWallet:
    def __init__(self):
        self.__balance = 0

    def add_money(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Money added:", amount)
        else:
            print("Invalid amount")

    def spend_money(self, amount):
        if amount <= 0:
            print("Invalid amount")
        elif amount <= self.__balance:
            self.__balance -= amount
            print("Money spent:", amount)
        else:
            print("Insufficient balance")

    def display_balance(self):
        print("Available balance:", self.__balance)


w1 = DigitalWallet()

w1.add_money(1000)
w1.spend_money(300)
w1.display_balance()

#10. Student Attendance
#Create an Attendance class with a private number of attended classes. Add methods to mark attendance and display the attendance count. Do not allow the count to be reduced.
class Attendance:
    def __init__(self):
        self.__count = 0

    def mark_attendance(self):
        self.__count += 1
        print("Attendance marked")

    def display(self):
        print("Total attended classes:", self.__count)

a1 = Attendance()

a1.mark_attendance()
a1.mark_attendance()
a1.mark_attendance()

a1.display()
        
#11. Employee Leave Balance
#Create an EmployeeLeave class with a private leave balance. Add methods to request leave and display the remaining balance. Reject requests that exceed the available leave.
class EmployeeLeave:
    def __init__(self, leave_balance):
        self.__leave_balance = leave_balance

    def request_leave(self, days):
        if days <= 0:
            print("Invalid leave request")
        elif days <= self.__leave_balance:
            self.__leave_balance -= days
            print("Leave approved")
        else:
            print("Insufficient leave balance")

    def display_balance(self):
        print("Remaining leave:", self.__leave_balance)

e1 = EmployeeLeave(10)

e1.request_leave(5)
e1.display_balance()

print()

e1.request_leave(8)
e1.display_balance()


#INHERITANCE

#12. Appliance Types
#Create an Appliance parent class with brand and power rating. Create WashingMachine and Microwave child classes with their own additional attributes.
class Appliance:
    def __init__(self, brand, power_rating):
        self.brand = brand
        self.power_rating = power_rating


class WashingMachine(Appliance):
    def __init__(self, brand, power_rating, capacity):
        super().__init__(brand, power_rating)
        self.capacity = capacity


class Microwave(Appliance):
    def __init__(self, brand, power_rating, type):
        super().__init__(brand, power_rating)
        self.type = type


wm = WashingMachine("LG", 1500, 7)

mw = Microwave("Samsung", 1200, "Convection")

print(wm.brand)
print(wm.power_rating)
print(wm.capacity)

print(mw.brand)
print(mw.power_rating)
print(mw.type)

#13. Library Members
#Create a LibraryMember parent class with member name and membership ID. Create RegularMember and PremiumMember child classes with different borrowing limits.
# Create and write data into the file
f = open("marks.txt", "w")

f.write("Mani 85\n")
f.write("Rahul 45\n")
f.write("Priya 90\n")
f.write("Arun 55\n")

f.close()


# Read data from the file
f = open("marks.txt", "r")

for line in f:
    name, marks = line.split()

    if int(marks) > 60:
        print(name)

f.close()

#14. Course Types
#Create a Course parent class with course name and duration. Create OnlineCourse and ClassroomCourse child classes with their own additional details. Use super() to initialize common attributes.
class Course:
    def __init__(self, course_name, duration):
        self.course_name = course_name
        self.duration = duration


class OnlineCourse(Course):
    def __init__(self, course_name, duration, platform):
        super().__init__(course_name, duration)
        self.platform = platform


class ClassroomCourse(Course):
    def __init__(self, course_name, duration, location):
        super().__init__(course_name, duration)
        self.location = location


online = OnlineCourse("Python", "3 months", "Udemy")

classroom = ClassroomCourse("Data Science", "6 months", "Hyderabad")


print(online.course_name)
print(online.duration)
print(online.platform)

print(classroom.course_name)
print(classroom.duration)
print(classroom.location)


#POLYMORPHISM AND ABSTRACTION

#15. Notification System
#Create EmailNotification, SMSNotification, and AppNotification classes. Each class should have a send() method that displays a different message. Call the method for each object in a loop.
class EmailNotification:
    def send(self):
        print("Sending Email Notification")


class SMSNotification:
    def send(self):
        print("Sending SMS Notification")


class AppNotification:
    def send(self):
        print("Sending App Notification")


e = EmailNotification()
s = SMSNotification()
a = AppNotification()

notifications = [e, s, a]

for n in notifications:
    n.send()