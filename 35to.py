#Delete a files
"""
import os
import shutil

path = "rrr"

try:
    os.remove(path)       #delete a file
    os.rmdir(path)        #delete an empty directory
    shutil.rmtree(path)   #delete a directory containing files
except FileNotFoundError:
    print('That  file wes not fount')
except PermissionError:
    print('you do not have permission to delete that')
except OSError:
    print('The directory is not empty')
else:
    print(path+' was deleted')
"""
#module = a file containing python code. May contain functions ,classes, etc.
#used with modular programming,which is to separate a program into parts
"""
import modules
modules.a()
modules.b()

import modules as dd
dd.a()
dd.b()

from modules import a,b
a()
b()

from modules import *
a()
b()
"""

#import random
"""
import random
while True:
   choices = ["rock","paper","scissors"]
   computer = random.choice(choices)
   player = None
   while player not in choices:
     player = input("rock,paper, or scissors?: ").lower()
   if player == computer:
      print("computer: ",computer)
      print("player: ",player)
      print('Tie!')
   elif player == "rock":
       if computer == "paper":
           print("computer: ", computer)
           print("player: ", player)
           print('You lose!')
       if computer == "scissors":
           print("computer: ", computer)
           print("player: ", player)
           print('You win!')
   elif player == "scissors":
       if computer == "paper":
           print("computer: ", computer)
           print("player: ", player)
           print('You lose!')
       if computer == "paper":
           print("computer: ", computer)
           print("player: ", player)
           print('You win!')
   elif player == "paper":
       if computer == "scissors":
           print("computer: ", computer)
           print("player: ", player)
           print('You lose!')
       if computer == "rock":
           print("computer: ", computer)
           print("player: ", player)
           print('You win!')
   play_again = input("play again? (yes/no): ").lower()
   if play_again != "yes":
       break
print("Bye!")
"""

# Quiz
"""
questions = (
             "Who created Python?: ",
             "What year Python created?: ",
             "Python is tributed to which comedy group?: ",
             "Is the Earth round?: "
             )
options = [["A. Guido van Rissum", "B. Elon Mask", "C. Bill Gates", "D. Mark Zukerburg"],
           ["A. 1989", "B. 1991", "C. 2000", "D. 2016"],
           ["A. Lonely Islaned", "B. Smosh", "C. Monty Python", "D. SNL"],
           ["A. True", "B. False", "C. Sometimes", "D. What's Earth?"]]
answers = ("A", "B", "C", "A")

guesses = []
score = 0
question_num = 0

for question in questions:
    print("----------------------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Enter(A,B,C, or D): ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("CORRECT!")
    else:
        print("INCORRECT!")
        print(f"{answers[question_num]} is the correct answer")
    question_num += 1

print("----------------------------------")
print("             RESULTS             ")
print("----------------------------------")

print("answers: ", end="")
for answer in answers:
    print(answer, end=" ")
print()

print("guesses: ", end="")
for guess in guesses:
    print(guess, end=" ")
print()

score = float(score / len(questions) * 100)
print(f"Your score is: {score}% ")
"""

#Python Object oriented programming(POOP)
"""
from car import Car

car_1 = Car('Chevy','corvette',2021,'blue')
car_2 = Car('Ford','Mustang',2022,'Red')

print(car_1.make)
print(car_1.model)
print(car_1.year)
print(car_1.color)

car_1.drive()
car_1.stop()
print('-----------------------------')

print(car_2.make)
print(car_2.model)
print(car_2.year)
print(car_2.color)

car_2.drive()
car_2.stop()
"""

#class variable
"""
from car import Car

car_1 = Car('Chevy','corvette',2021,'blue')
car_2 = Car('Ford','Mustang',2022,'Red')

print(car_1.wheels)
print(car_2.wheels)

Car.wheels = 2

print(car_1.wheels)
print(car_2.wheels)
"""

#inheritance
"""
class Animal:
    alive = True
    def eat(self):
        print('This animal is eating')
    def sleep(self):
        print('This animal is sleeping')

class Rabbit(Animal):
    def run(self):
        print('This rabbit is running')
class Fish(Animal):
    def swim(self):
        print('This fish is swimming')
class Hawk(Animal):
    def fly(self):
        print('This Hawk is flying')
rabbit = Rabbit()
fish = Fish()
hawk = Hawk()

#print(rabbit.alive)
#fish.eat()
#hawk.sleep()

rabbit.run()
fish.swim()
hawk.fly()
"""

#multi-level inheritance = when a derived(child) class inherits another derived(child) class
"""
class Organism:
    alive = True
class Animal(Organism):
     def eat(self):
         print("This animal is eating")

class Dog(Animal):
    def bark(self):
        print('This dog is barking')
dog = Dog()
print(dog.alive)
dog.eat()
dog.bark()
"""

#multiple inheritance = when a child class is derived from more than one parent class
"""
class Prey:
    def flee(self):
        print('This animal flees')

class Predator:
     def hunt(self):
         print('This animal is hunting')
class Rabbit(Prey):
    pass
class Hawk(Predator):
    pass
class Fish(Prey,Predator):
    pass
rabbit = Rabbit()
hawk = Hawk()
fish = Fish()

rabbit.flee()
hawk.hunt()
fish.hunt()
fish.flee()

"""

#method overriding
"""
class Animal:
    def eat(self):
        print('This animal is eating')
class Rabbit(Animal):
    def eat(self):
        print('This rabbit is eating')


rabbit = Rabbit()
rabbit.eat()
"""

#mathod chaining = calling multiple methods sequentially
       #           each call performs an action on the same object and returns self
"""
class Car:
    def turn_on(self):
        print('You start the engine')
        return self

    def drive(self):
        print('You step on car')
        return self

    def brake(self):
        print('You start the brakes')
        return self

    def turn_off(self):
        print('You stop the car')
        return self

car = Car()

car.turn_on().drive().brake().turn_off()
"""

#super() = Function used to give access to the methods of a parent class.
 #          Returns a temporary object of a parent class when used
"""
class Ractangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

class Square(Ractangle):

    def __init__(self, length, width):
        super().__init__(length,width)

    def area(self):
        return self.length*self.width

class Cube(Ractangle):

    def __init__(self, length, width, height):
        super().__init__(length,width)
        self.height = height

    def volume(self):
        return self.length*self.width*self.height


square = Square(3, 3)
cube = Cube(3, 3, 3)

print(square.area())
print(cube.volume())
"""

# Prevents a user from creating an object of that class
# + compels a user to override abstract methods in a child class

# abstract class = a class which contains one or more abstract methods.
# abstract method = a method that has a declaration but does not have an implementation.
"""
from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def go(self):
        pass
    @abstractmethod
    def stop(self):
        pass
class Car(Vehicle):
    def go(self):
        print('You drive the car')
    def stop(self):
        print('This car is stopped')
class Motorcycle(Vehicle):
    def go(self):
        print('You drive the motorcycle')
    def stop(self):
        print('This motorcycle is stopped')

#vehicle = Vehicle()
car = Car()
motorcycle = Motorcycle()

#vehicle.go()
car.go()
motorcycle.go()

car.stop()
motorcycle.stop()
"""

# objects as arguments
"""
class Car:
    color = None
class Motorcycle:
    color = None
def change_color(car,color):
    car.color = color

car_1 = Car()
car_2 = Car()
car_3 = Car()

bike_1 = Motorcycle()

change_color(car_1,'red')
change_color(car_2,'white')
change_color(car_3,'blue')
change_color(bike_1,'black')

print(car_1.color)
print(car_2.color)
print(car_3.color)
print(bike_1.color)
"""

# Duck typing = concept where the class of object is less important than the methods/attributes
#               class type is not checked if minimum methods/attributes are present
#              "If it walks like a duck,and it quacks like a duck,than it must be a duck."
"""
class Duck:
    def walk(self):
        print("This duck is walking")
    def talk(self):
        print("This duck is qwuacking")

class Chicken:
    def walk(self):
        print("This chicken is walking")
    def talk(self):
        print("This chicken is clucking")

class Person():
    def catch(self, duck):
        duck.walk()
        duck.talk()
        print("You caught the critter!")

duck = Duck()
chicken = Chicken()
person = Person()

person.catch(duck)
"""

# walrus operator :=
# new to Python 3.8
# assignment expression aka walrus operator
# assigns values to variables as part of a larger expression
"""
#happy = True
#print(happy)

print(happy := True)
print(happy)

#foods = list()
#while True:
#    food = input("What food do you like?: ").lower()
#    if food == "quit":
#        break
#    foods.append(food)

foods = list()
while food := input("What food do you like?: ").lower() != "quit":
     foods.append(food)
"""

# functions of variables
"""
def hello():
    print("Hello")
hello()
hi = hello
hi()
print(hello)
print(hi)


say = print
say("Whoa! I can't believe this works! :0")
"""

# Higher Order Function = a function either:
#                         1.accepts a function as an argument
#                         or
#                         2.returns a function
#                         ( In python, functions are also treated as objects)
"""
def loud(text):
    return text.upper()
def quiet(text):
    return text.lower()

def hello(func):
    text = func("Hello")
    print(text)
hello(loud)
hello(quiet)
"""
"""
def divisor(x):
    def dividend(y):
        return y / x
    return dividend
divide = divisor(2)
print(divide(10))
"""

# lambda function = function written in 1 line using lambda keyword accepts any number of arguments,
#                   but only has one expression. (think of it as a shortcut)
#                   (useful if needed for a short period of time, throw-away)
#lambda parameters:expression

#def double(x):
#    return x * 2
#print(double(5))
"""
double = lambda x:x * 2
print(double(5))
add = lambda x,y,z: x + y + z
print(add(3,4,5))
multiply = lambda x, y: x * y
print(multiply(5,6))
full_name = lambda first_name, last_name: first_name +" "+ last_name
print(full_name('Rakibul', 'Islam'))
age_check = lambda age:True if age >= 18 else False
print(age_check(11))
"""

# sort() method = used with lists
# sort() function = used with iterables
"""
students = ["Squidward","Sandy","Patrick","Spongebob","Mr.Rakib"]
students.sort(reverse=True)
students = ("Squidward","Sandy","Patrick","Spongebob","Mr.Rakib")

sorted_students = sorted(students,reverse=True)

for i in students:
    print(i)
for i in sorted_students:
    print(i)
"""
"""
students = [("Squidward","F", 60),
            ("Sandy","A", 33),
            ("Patrick","D", 36),
            ("Mr.Krabs","c", 78)]

age = lambda ages:ages[2]
students.sort(key=age,reverse=True)


for i in students:
    print(i)
"""
"""
students = (("Squidward", "F", 60),
                ("Sandy", "A", 33),
                ("Patrick", "D", 36),
                ("Mr.Krabs", "c", 78))

age = lambda ages: ages[1]
sorted_students = sorted(students, key=age, reverse=True)

for i in sorted_students:
    print(i)
"""

# map() = applies a function to each item in an iterable (list,tuple,etc)
# map(function,iterable)
"""
store = [("shirt",20.00),
         ("pants",25.00),
         ("jacket",50.00),
         ("socks",10.00)]
to_euros = lambda data: (data[0],data[1]*0.82)
to_taka = lambda data: (data[0],data[1]*110)
store_euros = list(map(to_euros,store))
store_taka = list(map(to_taka,store))
for d in store:
    print(d)
for e in store_euros:
    print(e)
for t in store_taka:
    print(t)
"""

# filter() = creates a collection of elements from an iterable for which a function returns
# filter(function, iterable)
"""
friends = [("Rachel",19),
           ("Monica",18),
           ("Joey",16),
           ("Chandler",21),
           ("Ross",20)]
age = lambda data:data[1] >= 18
drinking_buddies = list(filter(age,friends))
for i in drinking_buddies:
    print(i)
"""

# reduce() = apply a function to an iterable and reduce it to a single cumulative value.
        # performs function on first two elements and repeats process until 1 value remanin
# reduce(function, iterable)
"""
import functools
letters = ["H","E","L","L","O"]
word = functools.reduce(lambda x,y,:x + y,letters)
print(word)
"""

#list comprehension = a way to create a new list with less syntex can certain lambda functions,
#                     easier to read list = [expression for item in iterable]
"""
squares = []                   #create an empty list
for i in range(1,11):           #create a for loop
    squares.append(i * i)       #define what each loop iteration should do
print(squares)

squares = [ i * i for i in range(1,11)]     #list = [expression for item in iterable]
print(squares)
"""
"""
students = [100,90,80,70,60,50,40,30,0]
failed_students = list(filter(lambda x: x< 40, students))
passed_students = list(filter(lambda x: x>= 40, students))
ap_students = list(filter(lambda x: x>= 80, students))
print(failed_students)
print(passed_students)
print(ap_students)

students = [100,90,80,70,60,50,40,30,0]
passed_students = [ i if i>= 40 else "Failed" for i in students]
ap_students = [i for i in students if i>= 80]
print(passed_students)
print(ap_students)
"""

# dictionary comprehension = create dictionaries using an expression can replace for loops
#                            and certain lambda functions
# dictionary = {key: expression for (key,value) in iterable}
# dictionary = {key: expression for (key,value) in iterable if conditional}
# dictionary = {key: (if/else) for (key,value) in iterable}
# dictionary = {key: function(value) for (key,value) in iterable}
"""
# dictionary = {key: expression for (key,value) in iterable}

cities_in_F = {'New York': 32,'Boston': 75,'Los Angeles':100,'Chicago':50}
cities_in_C = {key: ((value-32)*(5/9)) for (key,value) in cities_in_F.items()}
print(cities_in_C)
"""
"""
# dictionary = {key: expression for (key,value) in iterable if conditional}

weather = {'New York': "snowing", 'Boston': "sunny", 'Los Angeles': "sunny", 'Chicago': "cloudy"}
sunny_weather = {key: value for (key,value) in weather.items() if value == "sunny"}
print(sunny_weather)
"""
"""
# dictionary = {key: (if/else) for (key,value) in iterable}

cities = {'New York':32, 'Boston': 75, 'Los Angeles': 100, 'Chicago':50}
desc_cities = {key: ("WARM" if value >= 40 else "COLD") for (key,value) in cities.items()}
print(desc_cities)
"""
"""
# dictionary = {key: function(value) for (key,value) in iterable}
def check_temp(value):
    if value >= 70:
        return "HOT"
    elif 69 >= value >= 40:
        return "WARM"
    else:
        return "COLD"
cities = {'New York':32, 'Boston': 75, 'Los Angeles': 100, 'Chicago':50}
desc_cities = {key: check_temp(value) for (key,value) in cities.items()}
print(desc_cities)
"""

# zip(*iterables) = aggregate elements from two or more iterables (list, tuples, sets, etc.)
#                   creates a zip object with paired elements stored in tuples for each element
"""
username = ["Dude", "Bro", "Mister"]
passwords = ("p@ssword", "abc123", "guest")
login_date = ["1/1/2021","1/2/2021","1/3/2021"]

users = zip(username, passwords,login_date)
userss = list(zip(username, passwords))
usersss = dict(zip(username, passwords))

print(type(users))
for i in users:
    print(i)
print(type(userss))
for i in userss:
    print(i)
print(type(usersss))
for key,value in usersss.items():
    print( key +" : "+ value )
"""

# if __name__ == '__main__'

# y tho?
# 1.Module can be run as a standalone program
# 2.Module can be imported and used by other modules

# python interpreter sets "special variables", one of which is __name__
# then Python will execute the code found within __main__
"""
if __name__ == '__main__':
    print("running this module directly")
else:
    print("running other module indirectly")

def main():
    print("Hello!")
if __name__ == '__main__':
    main()
"""

# import time
# epoch = a date and time from which a computer measures system time
"""
import time
print(time.ctime(0)) # convert a time expressed in seconds since epoch to a readable string
                     # epoch = when your computer thinks time began(reference point)

a = print(time.time())       # return current seconds since epoch
print("courant time is: "+time.ctime(a))

time_object = time.localtime() #local time
print(time_object)

local_time = time.strftime("%B %d %Y %H:%M:%S",time_object)
print(local_time)

gmtime_object = time.gmtime() # UTC time
print(gmtime_object)

gm_time = time.strftime("%B %d %Y %H:%M:%S",gmtime_object)
print(gm_time)

time_string = "03 September, 2023"
time_object = time.strptime(time_string,"%d %B, %Y")
print(time_object)

# (year, month, day, hours, minutes, secs, day of the week, day of the year, dst)
time_tuple = (2023, 9, 3, 11, 43, 50, 2, 246, 0)
time_string = time.asctime(time_tuple)
print(time_string)

# (year, month, day, hours, minutes, secs, day of the week, day of the year, dst)
time_tuple = (2023, 9, 3, 11, 43, 50, 2, 246, 0)
time_string = time.mktime(time_tuple)
print(time_string)
"""

# thread = a flow of execution. Like a separate order of instruction.
#          However, each thread takes a turn running to achieve concurrency.
#          GIL = (global interpreter lock),
#          allows only one thread to hold the control of the Python interpreter at any one time.

# cpu bound = program/task spends most of it's time waiting for internal events(CPU intensive)
#             use multiprocessing

# to bound = program/task spends most of it's time waiting for external events(user input,web scraping)
#            use multithreading
"""
import threading
import time
def eat_breakfast():
    time.sleep(3)
    print('You eat breakfast')
def drink_coffee():
    time.sleep(4)
    print('You drank coffee')
def study():
    time.sleep(5)
    print('You finish studying')

x = threading.Thread(target=eat_breakfast, args=())
x.start()

y = threading.Thread(target=drink_coffee, args=())
y.start()

z = threading.Thread(target=study, args=())
z.start()

x.join()
y.join()
z.join()

eat_breakfast()
drink_coffee()
study()

print(threading.active_count())
print(threading.enumerate())
print(time.perf_counter())
"""
# daemon thread = a thread that runs in the background, not important for program to run
#                 your program will not wait for daemon threads to complete before exiting
#                 non_daemon threads cannot normally ve killed, stay alive until task is complete

# ex. background tasks, garbage collection, waiting for input, long running process
"""
import threading
import time
def timer():
    print()
    print()
    count = 0
    while True:
        time.sleep(1)
        count += 1
        print("logged in for: ", count, "seconds")

x = threading.Thread(target=timer, daemon=True)
x.start()
answer = input("Do you wish to exit?")
"""
# Python multiprocessing
#-------------------------
# multiprocessing = running tasks in parallel on different cpu cores, bypasses GIL use for thread
#                   multiprocessing = better for cpu bound tasks (heavy cpu usage)
#                   multithreading = better for io bound tasks (waiting around )
"""
from multiprocessing import Process, cpu_count
import time

def counter(num):
    count = 0
    while count < num:
        count += 1
def main():

    #print(cpu_count())

    a = Process(target=counter, args=(8000,))
    b = Process(target=counter, args=(8000,))
    c = Process(target=counter, args=(8000,))
    d = Process(target=counter, args=(8000,))




    a.start()
    b.start()
    c.start()
    d.start()




    a.join()
    b.join()
    c.join()
    d.join()




    print("finished in: ",time.perf_counter(), "seconds"  )

if __name__ == '__main__':
    main()
"""


