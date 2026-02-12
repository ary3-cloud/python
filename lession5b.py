# functions with parameters
def greet(name):
    print('Hi',name)
    print('Good Morning',name)
    print('Good Bye',name ,'lets meet tommorrow')
greet('John')
greet('Mary')
greet('Gigi')
greet('Grace')

def add(num1,num2):
    sum=num1+num2
    print('the sum is',sum)   
add(80,40)
add(70,40)
add(10,20)


def subtruct(num1,num2):
    subtruct=num1-num2
    print('the subtruction is',subtruct)
subtruct(100,75)


def multiplication(num1,num2):
    product=num1*num2
    print('the product is',product)
multiplication(5,75)


def division(num1,num2):
    division=num1/num2
    print('the division is',division)
division(100,5)


def modulus(num1,num2):
    modulus=num1%num2
    print('the modulus is',modulus)
modulus(5,75)


def intrest(principle,time,rate):
    simpleintrest=principle*time*rate/100
    print('the simpleintrest is',simpleintrest)
intrest(25000,2,4)


def floordivision(num1,num2):
    division=num1//num2
    print('the floordivision is',division)
floordivision(80,8)


def area(num1,num2):
    product=num1*num2
    print('the area of a square is',product)
area(25,25)

def triangle(base,height):
    multiplication=base*height*1/2
    print('the area of a triangle is',multiplication)
triangle(15,10)

def bodymassindex(weight,height):
    bmi=weight/(height*height)
    print('the bmi is',bmi)
bodymassindex(20,50)