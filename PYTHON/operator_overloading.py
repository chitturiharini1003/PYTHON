#OPERATOR OVERLOADING
class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __add__(self,other):#Overloading+
        return Point(self.x+other.x,self.y+other.y)
    def __str__(self): #To Print the object nicely
        return f"({self.x},{self.y})"
p1 = Point(1,2)
p2 = Point(3,4)
print(p1+p2) #output:(4,6)
p3 = Point(0,0)
p3 = p1+p2

class student:
    def __init__(self, name, roll):
        self.name=name
        self.roll=roll
    def __eq__(self,other):
        return self.roll==other.roll
s1=student("Anil",101)
s2=student("Ravi",101)
print(s1==s2)#output:TRUE

#example-default
class Demo:
    def greet(self,name=None):
        if name:
            print(f"Hello,{name}!")
        else:
            print("Hello!")
obj=Demo()
obj.greet()
obj.greet("Anuuuu")
#example-variable length
class Calculator:
    def add(self,*args):
        return sum(args)
c=Calculator()
print(c.add(2))
print(c.add(2,3))
print(c.add(1,2,3))

#CONSTRUCTOR OVERLODING

class student:
    def __init__(self,name=None,age=None):
        if name and age:
            print(f"Name:{name},Age={age}")
        elif name:
            print(f"Name:{name}")
        else:
            print("No details")
s1=student()
s2=student('Ravi')
s3=student('Anil',20)

try:
    num=int(input("Enter a number:"))
    print(f"You entered: {num}")

except ValueError:
    print("That's not a valid number! Please enter an integer.")
    print("Program continues after the try-expect block.")
try:
    x=10/0

except ZeroDivisionError:
    print("Cannot be divided")

try:
    num=int(input("Enter a nmber:"))
    print(10/num)
except ZeroDivisionError:
    print("Invalid input!")

else:
    print("No exception occured!")
finally:
    print("Execution complete.")
    









