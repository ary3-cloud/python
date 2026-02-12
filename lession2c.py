# dictionry colllection of key value pairs

person={
    'firstname':'John',
    'lastname':'Doe',
    'age':'20',
    'salary':5000,
    "favourite_colors":['blue','green','yellow']

}

print(person)

# accessing an item in the dictionry
print(person['age'])
print(person['salary'])
print(person['firstname'])
print(person['lastname'])
print(person['favourite_colors'])

# updating items on the dictionry
person['age']=30
print(person)

person['salary']=20000
print(person)

person['firstname']='Maria'
print(person)

# adding an item on the dictionry
person['passport']='ahkj543'
print(person)

person['ID number']=234567
print(person)

# deliting an item from the dictionry
del person['lastname']
print(person)

del person['age']
print(person)

del person['firstname']
print(person)

# adding
person['name']='John Doe'
print(person)

person['hobbies']=['cooking','reading','swimming']
print(person)

