class student:
    "This is student class"
print(student.__doc__)
help(student)

class Student:
    '''class Demo on Student Class'''
    def __init__(self):
       self.name="ANUSHA"
       self.age=34
       self.marks=80

    def talk(self):
        print("Hello I am : ",self.name)
        print("My age is : ",self.age)
        print("My marks are :",self.marks)
s=Student()
s.talk()

class student:
    '''class Demo on student Class'''
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks

    def talk(self):
        print("Hello I am :",self.name)
        print("My Age is:",self.age)
        print("My Marks are:",self.marks)

s=student('Honey',34,80)

class student:
    '''class Demo on student Class'''
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def talk(self):
        print("Hello I am :", self.name)
        print("My Age is:", self.age)
        print("My Marks are:", self.marks)


# Taking values from keyboard
name = input("Enter name: ")
age = int(input("Enter age: "))
marks = float(input("Enter marks: "))

s = student(name, age, marks)
s.talk()

class Test:

    def __init__ (self):
        print("Constructor execution....")

    def m1(self):
        print("Method execution...")

t1=Test()
t2=Test()
t3=Test()
t1.m1()

class student:
    '''This is student class with required data'''
    def __init__(self,x,y,z):
        self.name=x
        self.rno=y
        self.marks=z
    def display(self):
        print("Student name:{}\nrollno:{}\nmarks:{}".format(self.name,self.rno,self.marks))

s1=student("anuuuuu",101,80)
s1.display()
s2=student("sri",102,90)
s2.display()

