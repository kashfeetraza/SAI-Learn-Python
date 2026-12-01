name = "Ali"
age = 22
salary = 50000

print(name)
print(age)
print(salary)


x = 10
y = x

print(id(x))
print(id(y))
print(x is y)


name = "Ali"
Name = "Ahmed"
NAME = "Usman"

print(name)
print(Name)
print(NAME)


x = 10
print(type(x))

x = "Python"
print(type(x))

x = 3.14
print(type(x))


# Local variable

def show():
    x = 10
    print(x)

show()

# Golobal variable
x = 100

def show():
    print(x)

show()
print(x)


