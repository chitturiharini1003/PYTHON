s={10,20,30}
l=[40,50,60,10]
s.update(l,range(5))
print(s)
#copy function : returns copy of the set
#it is cloned object s and s1 contents will be same
#pop() it is used to remove and returns some random elements from the set
s={10,20,30,40}
print(s)
print(s.pop())
print(s)
#remove(X) it removes specified element from the set
#if the specified element not present in the set then we wont get any error
s={10,20,30}
s.discard(10)
print(s)
s.discard(50)
print(s)
#clear() to remove all elements from the set
#mathematical operation from the set:
#union():
#x.union(y) ==> we can  use this function to return all elements present in both sets
#syntax: x.union(y) or x|y
x={10,20,30,40}
y={30,40,50,60}
print(x.intersection(y))
print(x&y)
#difference
#x.difference(y)
#returns the element present in x but not in y
x={10,20,30,40}
y={30,40,50,60}
print(x.difference(y))
print(x-y)
print(y-x)
#symmetric difference():
#x.symmetric_difference(y) or x^y
#returns element present in either x or y but not in both
x={10,20,30,40}
y={30,40,50,60}
print(x.symmetric_difference(y))
#diet datastructure
d={} #d=dict()
d[100]="Harini"
d[200]="Sri"
d[300]="Anusha"
print(d)
d={100:'Harini',200:'Sri',300:'Anusha'}
print(d[200])
print(d[300])
d=dict()
d[1]="harini"
d[2]="sindhu"
d[3]="divya"
d[4]="manisha"
print(d)
d[4]="Monisha"
print(d)

d={100:"anu",200:"banna",300:"pandu"}
print(d)
d.clear()
print(d)

#del d to delete total dictionary.now we cant access d
#d={100:"anu",200:"banna",300:"pandu"}
#print(d)
#del d
#print(d)

def display():
    print("HELLO")
display()

