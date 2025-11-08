"""
# set = collection which is unordered , unindexed. No duplicate values
utensuls = {'fork','spcon','knife'}
dishes={'bowl','plate','cup'}
utensuls.add('napkin')
utensuls.remove('fork')
dishes.update(utensuls)
dinner_table = utensuls.union(dishes)
print(utensils.difference(dishes))
print(dishes.difference(utensuls))
print(utensils.intersection(dishes))

for x in utensils:
    print(x)
"""

#dictionary= A changeable,unordered collection of unique key:value pairs
#           fast because they use hashing, allow us to access a value quickly
"""
capitals={'USA':'Washington DC',
          'India':'New Dehli',
          'China':'Beiljing',
          'Russia':'Moscow'}
capitals.update({"Garmany":'Berlin'})
capitals.update({'USA':'Las Vegas'})
capitals.pop('China')
capitals.clear()

#print(capitals['Germany'])
print(capitals.get('Germany'))
print(capitals.keys())
print(capitals.values())
print(capitals.items())

for key,value in capitals.items():
    print(key,value)
"""
#index operator [] = gives access to  a sequence's element (str,list,tuples)
"""
name = 'Rakibul Islam'
if (name[0].islower()):
    name= name.capitalize()
print(name)
first_name=name[:3].upper()
last_name=name[4:1].lower()
last_character =name [-1]
print(first_name)
print(last_name)
print(last_character)
"""

#function=a block of code which is executed only when it is called.
"""
def hello(fist_name,last_name,age):
    print('hello '+fist_name + last_name)
    print('you are ' + str(age)+ ' years old')
    print('Have a nice day!')
hello('Rakibul',' Islam','18')
"""
#return statement= Functions serd Python values/objects back to the caller .
   #               These values/objects are know as the function's are known
#                  as the function's return value.
"""
def multiply(number1,number2):
    return number1 * number2
print(multiply(6,8))
"""

#kyword arguments =  arguments preceded by an identifier when we pass them to a function
     #              the irder of the arguments doesn't matter, unlike positional arguments
        #           python knows the names of the arguments that our function recives
"""
def hello(first,middle,last):
    print('Hello '+first+' '+middle+' '+last)
   
hello(last='Rakibul',middle='Islam',first='Rokib')
hello('Rakibul','Islam','Rokib')
"""

#nested functions calls = function calls inside sther function calls
                       # innermost function calls are resolved first returhed
                       # value is used as argument for next outer function
"""
#num=input('Enter a whole positive number: ')
#num=float(num)
#num=abs(num)
#num=round(num)
#print(num)

print(round(abs(float(input('Enter a whole positive number: ')))))
"""

#scope= The region that a variable is recognized
#       A variable is only available from inside the region it is created.
#       A global and locally scoped versions of a variable can be created.
"""
name = 'Rakib' #global scope (available inside & outside functions)
def display_name():
    name='Rakibul' #local scope (available only inside this function)
    print(name)

display_name()
print(name)
"""
#*args = parameter that will pack all arguments into a tuple
    #   usefull so that a function can accept a varying amount of arguments of arguments
"""
def add(*args):
    sum=0
    for i in args:
        sum += i
    return sum
print(add(1,3,5,86,4))

def add(*stuff):
    sum=0
    stuff= list(stuff)
    stuff[3]=0
    for i in stuff:
        sum += i
    return sum
print(add(1,3,5,86,4))
"""
#**kwargs = parameter that will pack all arguments into a dictionary
#           useful so that a function can accept a varying amount of keyword arguments
"""
def hello(**names):
    print('Hello',end=' ')
    for key,value in names.items():
        print(value,end=' ')
hello(tittle='MD.',first='Rakibul',middle='Islam',last='Rokib')
"""

#str.format()= optional method that gives users more control when displaying output .
"""
animal='cow'
item='moon'
print('The '+animal+' '+ 'jumped over the '+item )
print('The {} jumped over the {}'.format(animal,item)) #positional argumant
print('The {animal} jumped over the {item}'.format(animal='cow',item='moon')) #keyword argument

text = 'The {} jumped over the {}'
print(text.format(animal,item))
"""
"""
name='Rakib'
print('Hello, my name is {}'.format(name))
print('Hello, my name is {:10}.Nice to meet you'.format(name))
print('Hello, my name is {:<10}.Nice to meet you'.format(name))
print('Hello, my name is {:>10}.Nice to meet you'.format(name))
print('Hello, my name is {:^10}.Nice to meet you'.format(name))
"""
"""
number1=3.14159
number2=1000
print('The number pi is {:.3f}'.format(number1))
print('The number is {:,}'.format(number2))
print('The number is {:b}'.format(number2))
print('The number is {:o}'.format(number2))
print('The number is {:X}'.format(number2))
print('The number is {:E}'.format(number2))
"""
#Random number
"""
import random
x = random.randint(3,6)
y= random.random()

myList=['rock','paper','scissors']
z=random.choice(myList)

cards=[1,2,3,4,5,6,7,8,9,'J','Q','K','A']
random.shuffle(cards)

print(x)
print(y)
print(z)
print(cards)
"""
# exception = events detected during execution that interrupt the flow of a program
"""
try:
    numerator = float(input('Enter a number to divide: '))
    denominator= float(input('Enter a number to divide by: '))
    result=numerator/denominator
    print(result)
except ZeroDivisionError as e:
    print(e)
    print("you can't divide by zero! idiot!")
except ValueError as e:
    print(e)
    print('Enter only number plz')
except Exception as e:
    print(e)
    print('something went wrong:(')
finally:
    print('This code is by Rakibul Islam')
"""
#file ditaction
"""
import os
path=''
if os.path.exists(path):
    print('That location exist!')
    if os.path.isfile(path):
        print('That is a file')
    elif os.path.isdir(path):
        print('That is a directory!')
else:
    print("That location doesn't exists!")
"""
#Text file open
"""
try:
    with open('text.txt') as file:
        print(file.read())
except FileNotFoundError:
    print('That file was not found')
    """
#Reading fils
"""
text = 'yooooo\nThis is some text\nHave a good one:\n'
with open('test.txt','w') as file:
    file.write(text)
"""
#copy some files
#copyfils()= copies contents of a file
#copy() = copyfiles() + permissopn mode + destination can be directory
#copy2() = copy() + copies metadata (file's creation and modification times)
"""
import shutil

shutil.copyfile('test.txt','copy.txt') #src.dst
shutil.copy('test.txt','copy.txt') #src.dst
shutil.copy2('test.txt','copy.txt') #src.dst
"""
#move files
"""
import os
source='test.txt'
destination='C:\\Users\DELL\\Documents\\OneNote Notebooks\\test.txt'
try:
    if os.path.exists(destination):
        print('There is already a file there')
    else:
        os.replace(source,destination)
        print(source+'wes moved')
except FileNotFoundError:
    print(source +' wes not found')
"""

