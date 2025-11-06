class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display(self):
        print('HI',self.name)
        print('Your Marks are:',self.marks)
    def grade(self):
        if self.marks>=60:
            print("YOU GOT FIRST GRADE")
        elif self.marks>=50:
             print("YOU GOT SECOND GRADE")
        elif self.marks>=35:
             print("YOU GOT THIRD GRADE")
        else:
            print("YOU ARE FAILED !!")
            
n=int(input('Enter no.of students:'))
for i in range(n):
    name=input('Enter Name:')
    marks=int(input('Enter Marks:'))
    s=student(name,marks)
    s.display()
    s.grade()
    print()

class Test:
    count=0
    def __init__(self):
        Test.count=Test.count+1
    @classmethod
    def noOfobjects(cls):
        print('The number of objects created for test class:',cls.count)
t1=Test()
t2=Test()
Test.noOfobjects()
t3=Test()
t4=Test()
t5=Test()
Test.noOfobjects()

class ADITYA:
    @staticmethod
    def add(x,y):
        print("The Sum Valule is:",(x+y))

    @staticmethod
    def sub(x,y):
        print("The Substraction value is:",(x-y))

    @staticmethod
    def avg(x,y):
        print("The Average value is:",(x+y)/2)

ADITYA.add(200,100)
ADITYA.sub(250,150)
ADITYA.avg(200,100)

class Animal:
    def sound(self):
        print("Animal Sound")

class Dog(Animal):
    def bark(self):
        print("Bark")

d=Dog()
d.sound()
d.bark()

class A:
    def methodA(self):
        print("Method A")
class B:
    def methodB(self):
        print("Method B")
class C(A,B):
    pass

c=C()
c.methodA()
c.methodB()

class A:
    def methodA(self):
        print("A")
class B:
    def methodB(self):
        print("B")
class C(A,B):
    def methodC(self):
        print("C")
c=C()
c.methodA()
c.methodB()
c.methodC()

class A:
    def methodA(self):
        print("A")
class B(A):
    def methodB(self):
        print("B")
class C:
    def methodC(self):
        print("C")
class D(B,C):
    pass
d=D()
d.methodA()
d.methodB()
d.methodC()
    
    
              
              
    







































                
