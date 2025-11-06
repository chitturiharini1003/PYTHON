class student:
    def __init__(self,name,rollno):
        #instance variables created inside constructor using self
        self.name=name
        self.rollno=rollno
        print("inside constructor")
        print("Name:",self.name)
        print("Rollno:",self.rollno)
    def update_marks(self,marks):
        #2.instance variable created/modified inside instance method using self
        self.marks=marks
        print("\ninside instance method:")
        print(f"{self.name}'s Marks updated to:",self.marks)
#creating object of student
s1=student("Anil",101)

#3.Accessing and modifying instance variables from outside the cass using object reference
print("\nOutside of class:")
print("Name(before):",s1.name)

#Modifying instance variable
s1.name="Anil Kumar"
print("Name(after):",s1.name)

#calling instance method to add/update marks
s1.update_marks(85)

#Accessing newly added instance variable(marks) from outside
print("Marks(outside):",s1.marks)

class Employee:
    def __init__(self,name,emp_id):
        self.name = name
        self.emp_id = emp_id
        self.salary = 50000 #extra variable to show deletion
        print("Constructor initialized:")
        print(self.__dict__)
    def remove_salary(self):
        #1.Deleting Instance variable within the class
        del self.salary
        print("\nAfter deleting 'salary' within class:")
        print(self.__dict__)

#Create object
e1=Employee("Anil Kumar",1001)

#2.Deleting instance variable from outside of the class
del e1.emp_id
print("\nAfter deleting 'emp_id' from outside of the class:")
print(e1.__dict__)

#call method to delete 'salary' from within the class
e1.remove_salary()

class Test:
    x=10
    def __init__(self):
        self.y=20

t1=Test()
t2=Test()
print('t1:',t1.x,t1.y)
print('t2:',t2.x,t2.y)
Test.x=888
t1.y=999
print('t1:',t1.x,t1.y)
print('t2:',t2.x,t2.y)



 
