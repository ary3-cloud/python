# list they are mutable
# represented using square brackets[]

cars=["honda","subaru","surf","BMW","Toyota","Nissan","V8"]
print(cars)

# accessing a single item on the list using there index
print(cars[1])
print(cars[5])
print(cars[3])

# slicing
print(cars[1:4])
print(cars[3:6])
print(cars[1:5])
print(cars[2:])

# adding items
cars.append('RangeRover')
print(cars)

cars.append('ferrari')
print(cars)

# inserting items at a specific index
cars.insert(2,"Lamborgini")
print(cars)

cars.insert(4,"Audi")
print(cars)