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
